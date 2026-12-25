package empires.lostworld.qa;

import com.google.gson.GsonBuilder;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.mojang.blaze3d.platform.NativeImage;
import empires.lostworld.character.CharacterDefinition;
import empires.lostworld.character.CharacterRegistry;
import empires.lostworld.entity.QingNpcEntity;
import empires.lostworld.render.QingNpcRenderer;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;
import java.util.Objects;
import java.util.UUID;
import java.util.function.BooleanSupplier;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderEvents;
import net.minecraft.client.Minecraft;
import net.minecraft.client.Screenshot;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.client.renderer.texture.AbstractTexture;
import net.minecraft.client.renderer.texture.MissingTextureAtlasSprite;
import net.minecraft.core.registries.Registries;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.Difficulty;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.GameRules;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.LevelSettings;
import net.minecraft.world.level.WorldDataConfiguration;
import net.minecraft.world.level.levelgen.WorldOptions;
import net.minecraft.world.level.levelgen.presets.WorldPresets;
import net.minecraft.world.phys.Vec3;
import software.bernie.geckolib.cache.GeckoLibCache;

/** Drives a real client through a scripted check: opens a world, places characters, moves the camera, saves screenshots and a JSON record, then quits. */
public class QaClient implements ClientModInitializer {
    static final String WORLD = "empires_qa";
    static final double Y = -60;
    /** Outside the spawn chunks, which Minecraft never unloads. */
    static final double FAR = 1000;
    final Minecraft mc = Minecraft.getInstance();
    private final String phase = System.getProperty("empires.qa.phase", "slice");
    final Path out = Path.of(System.getProperty("empires.qa.out", "."), phase);
    final JsonObject report = new JsonObject();
    private final Deque<Step> steps = new ArrayDeque<>();
    final List<QingNpcEntity> placed = new ArrayList<>();
    private int wait;
    private int ticks;
    private boolean started;
    private float lockYaw;
    private float lockPitch;
    private boolean locked;

    private record Step(BooleanSupplier ready, Runnable run, int waitAfter, int timeout) {}

    @Override
    public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(c -> tick());
        WorldRenderEvents.END.register(c -> frame());
    }

    void step(int waitAfter, Runnable run) {
        steps.add(new Step(() -> true, run, waitAfter, 0));
    }

    void until(int timeout, BooleanSupplier ready) {
        steps.add(new Step(ready, () -> {}, 0, timeout));
    }

    private void tick() {
        try {
            if (!started) {
                if (!(mc.screen instanceof TitleScreen) || mc.getOverlay() != null) return;
                started = true;
                Files.createDirectories(out);
                plan();
            }
            if (locked && mc.player != null) {                          // the desktop mouse must not turn the camera
                mc.mouseHandler.releaseMouse();
                mc.player.setYRot(lockYaw); mc.player.setXRot(lockPitch); mc.player.yRotO = lockYaw; mc.player.xRotO = lockPitch;
            }
            if (wait > 0) { wait--; return; }
            Step s = steps.peek();
            if (s == null) return;
            if (!s.ready.getAsBoolean()) {
                if (++ticks > s.timeout) throw new IllegalStateException("Step timed out, steps left " + steps.size());
                return;
            }
            ticks = 0;
            steps.poll();
            s.run.run();
            wait = s.waitAfter;
        } catch (Throwable e) {
            e.printStackTrace();
            report.addProperty("error", e.toString());
            finish();
        }
    }

    private void finish() {
        steps.clear();
        report.addProperty("phase", phase);
        report.addProperty("minecraft", net.minecraft.SharedConstants.getCurrentVersion().getName());
        report.addProperty("renderer", org.lwjgl.opengl.GL11.glGetString(org.lwjgl.opengl.GL11.GL_RENDERER));
        try {
            Files.writeString(out.resolve("report.json"), new GsonBuilder().setPrettyPrinting().create().toJson(report));
        } catch (IOException e) {
            e.printStackTrace();
        }
        System.out.println("QA_FINISHED " + phase + " " + (report.has("error") ? "ERROR" : "OK"));
        mc.stop();
    }

    // ------------------------------------------------------------ world and camera
    void createWorld() {
        step(0, () -> mc.createWorldOpenFlows().createFreshLevel(WORLD,
                new LevelSettings(WORLD, GameType.CREATIVE, false, Difficulty.PEACEFUL, true, new GameRules(), WorldDataConfiguration.DEFAULT),
                new WorldOptions(1, false, false),
                r -> r.registryOrThrow(Registries.WORLD_PRESET).getHolderOrThrow(WorldPresets.FLAT).value().createWorldDimensions(), mc.screen));
    }

    void enter() {
        until(2400, () -> mc.level != null && mc.player != null && mc.screen == null && mc.getSingleplayerServer() != null);
        step(40, () -> {
            for (String c : List.of("time set noon", "weather clear", "gamerule doDaylightCycle false", "gamerule doWeatherCycle false", "gamerule doMobSpawning false", "gamerule sendCommandFeedback false", "gamerule spawnChunkRadius 0")) command(c);
            command("gamemode spectator @a");
            mc.options.hideGui = true;
            mc.options.fov().set(30);
        });
    }

    ServerLevel level() {
        return Objects.requireNonNull(mc.getSingleplayerServer()).overworld();
    }

    void command(String c) {
        var server = Objects.requireNonNull(mc.getSingleplayerServer());
        server.executeBlocking(() -> server.getCommands().performPrefixedCommand(server.createCommandSourceStack(), c));
    }

    void place(String id, double x, double z, float yaw, boolean still) {
        var server = Objects.requireNonNull(mc.getSingleplayerServer());
        server.executeBlocking(() -> {
            CharacterDefinition c = CharacterRegistry.get(id).orElseThrow();
            QingNpcEntity npc = QingNpcEntity.spawn(level(), c, new Vec3(x, Y, z), yaw).orElseThrow();
            npc.setNoAi(still);
            placed.add(npc);
        });
    }

    /** Removes the characters without a death animation, so nothing covers the next picture. */
    private void clear() {
        Objects.requireNonNull(mc.getSingleplayerServer()).executeBlocking(() -> placed.forEach(Entity::discard));
        placed.clear();
    }

    void aim(float yaw, float pitch) {
        lockYaw = yaw; lockPitch = pitch; locked = true;
    }

    void camera(Vec3 from, Vec3 at) {
        Vec3 d = at.subtract(from);
        float yaw = (float) Math.toDegrees(Math.atan2(-d.x, d.z));
        float pitch = (float) -Math.toDegrees(Math.atan2(d.y, Math.hypot(d.x, d.z)));
        aim(yaw, pitch);
        double eye = mc.player.getEyeHeight();
        var server = Objects.requireNonNull(mc.getSingleplayerServer());
        server.executeBlocking(() -> {
            ServerPlayer p = server.getPlayerList().getPlayers().getFirst();
            p.teleportTo(level(), from.x, from.y - eye, from.z, yaw, pitch);
        });
    }

    /** Orbit view: angle 0 looks at the character's face, 90 at its left side, 180 at its back. */
    private void orbit(double x, double z, double angle, double distance, double camHeight, double lookHeight) {
        double a = Math.toRadians(angle);
        camera(new Vec3(x + Math.sin(a) * distance, Y + camHeight, z + Math.cos(a) * distance), new Vec3(x, Y + lookHeight, z));
    }

    void shot(String name) {
        try (NativeImage image = Screenshot.takeScreenshot(mc.getMainRenderTarget())) {
            image.writeToFile(out.resolve(name + ".png"));
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
    }

    private void view(String name, int settle, Runnable camera) {
        step(settle, camera);
        step(0, () -> shot(name));
    }

    QingNpcEntity clientSide(QingNpcEntity npc) {
        return mc.level.getEntity(npc.getId()) instanceof QingNpcEntity e ? e : null;
    }

    /** What the rendering client really has for this character. */
    private JsonObject inspect(QingNpcEntity npc) {
        JsonObject o = new JsonObject();
        QingNpcEntity c = clientSide(npc);
        CharacterDefinition d = npc.getCharacter().orElseThrow();
        o.addProperty("synced_id", c == null ? "missing" : c.getCharacterId());
        o.addProperty("model_loaded", GeckoLibCache.getBakedModels().containsKey(d.model()));
        var animations = GeckoLibCache.getBakedAnimations().get(d.animation());
        boolean all = animations != null && animations.getAnimation("idle") != null && animations.getAnimation("walk") != null;
        for (String a : d.actions()) all &= animations != null && animations.getAnimation(a) != null;
        o.addProperty("animations_loaded", all);
        AbstractTexture texture = mc.getTextureManager().getTexture(d.texture());
        o.addProperty("texture_loaded", texture != MissingTextureAtlasSprite.getTexture());
        boolean ok = c != null && c.getCharacterId().equals(d.id()) && o.get("model_loaded").getAsBoolean() && all && o.get("texture_loaded").getAsBoolean();
        o.addProperty("result", ok ? "LOADED" : "FAIL");
        return o;
    }

    List<String> ids() {
        String s = System.getProperty("empires.qa.ids", "");
        return s.isBlank() ? CharacterRegistry.all().stream().map(CharacterDefinition::id).toList() : Arrays.asList(s.split(","));
    }

    // ------------------------------------------------------------ phases
    private void plan() {
        switch (phase) {
            case "slice", "actions" -> slice();
            case "all" -> all();
            case "persist1" -> persistWrite();
            case "persist2" -> persistRead();
            case "perf" -> perf();
            case "lod" -> lod();
            case "animations" -> animations();
            case "host" -> new QaMultiplayer(this).host();
            case "guest" -> new QaMultiplayer(this).guest();
            case "construct" -> new QaConstruction(this).build();
            case "palace" -> new QaPalace(this).play();
            case "mainworld" -> new QaMainWorld(this).create();
            case "terrain" -> new QaTerrain(this).play();
            case "production" -> new QaProduction(this).build();
            case "rollback" -> new QaProduction(this).rollback();
            case "locked" -> new QaProduction(this).locked();
            case "site" -> new QaSite(this).survey();
            case "crash1" -> new QaConstruction(this).crash();
            case "crash2" -> new QaConstruction(this).recover();
            default -> throw new IllegalStateException("Unknown phase " + phase);
        }
        step(0, this::finish);
    }

    private void slice() {
        createWorld();
        enter();
        List<String> ids = ids();
        for (int i = 0; i < ids.size(); i++) { int n = i; step(5, () -> place(ids.get(n), n * 6, 0, 0, true)); }
        for (int i = 0; i < ids.size(); i++) {
            int n = i;
            double x = n * 6;
            for (int[] v : new int[][] {{0}, {90}, {180}, {270}, {35}}) view(ids.get(n) + "_" + v[0], 12, () -> orbit(x, 0, v[0], 5.2, v[0] == 35 ? 2.2 : 1.1, 1.1));
            view(ids.get(n) + "_head", 12, () -> orbit(x, 0, 30, 2.2, 2.0, 1.75));
            step(0, () -> report.add(ids.get(n), inspect(placed.get(n))));
            CharacterDefinition c = CharacterRegistry.get(ids.get(n)).orElseThrow();
            step(12, () -> orbit(x, 0, 35, 6, 2.2, 1.0));
            for (String action : c.actions()) {
                step(12, () -> { if (!placed.get(n).playAction(action)) throw new IllegalStateException("refused " + action); });
                step(8, () -> shot(c.id() + "_act_" + action + "_1"));
                step(24, () -> shot(c.id() + "_act_" + action + "_2"));
                step(50, () -> shot(c.id() + "_act_" + action + "_3"));
                step(20, () -> shot(c.id() + "_act_" + action + "_4"));
            }
            step(0, () -> shot(c.id() + "_after_actions"));
        }
        // walking with the real AI and navigation, seen from the side
        step(5, () -> { clear(); });
        for (int i = 0; i < ids.size(); i++) { int n = i; step(0, () -> place(ids.get(n), -4, 20 + n * 3, -90, false)); }
        step(20, () -> camera(new Vec3(-1, Y + 2.6, 36), new Vec3(-1, Y + 0.6, 23)));
        double[] from = new double[ids.size()];
        step(8, () -> { for (int n = 0; n < placed.size(); n++) from[n] = placed.get(n).getX(); walk(); });
        for (int k = 0; k < 8; k++) { int f = k; step(4, () -> { shot("walk_" + f); walk(); }); }
        step(0, () -> { for (int n = 0; n < placed.size(); n++) report.getAsJsonObject(ids.get(n)).addProperty("walked_blocks", Math.abs(placed.get(n).getX() - from[n])); });
    }

    private void walk() {
        Objects.requireNonNull(mc.getSingleplayerServer()).executeBlocking(() -> placed.forEach(p -> p.getNavigation().moveTo(8, Y, p.getZ(), 0.68)));
    }

    private void all() {
        createWorld();
        enter();
        step(20, () -> orbit(0, 0, 30, 5.6, 1.9, 1.1));
        for (String id : ids()) {
            step(7, () -> { clear(); place(id, 0, 0, 0, true); });
            until(100, () -> clientSide(placed.getFirst()) != null);
            step(7, () -> orbit(0, 0, 30, 5.6, 1.9, 1.1));
            step(0, () -> { shot(id + "_front"); report.add(id, inspect(placed.getFirst())); });
            step(7, () -> orbit(0, 0, 210, 5.6, 1.9, 1.1));
            step(0, () -> shot(id + "_back"));
        }
    }

    private void persistWrite() {
        createWorld();
        enter();
        step(40, () -> camera(new Vec3(FAR + 11, Y + 14, FAR + 34), new Vec3(FAR + 11, Y, FAR + 8)));
        List<String> ids = ids();
        for (int i = 0; i < ids.size(); i++) { int n = i; step(1, () -> place(ids.get(n), FAR + (n % 12) * 2, FAR + (n / 12) * 2, 0, true)); }
        step(20, () -> { for (QingNpcEntity p : placed) report.addProperty(p.getUUID().toString(), p.getCharacterId()); });
        // leave until the chunks are really unloaded, then come back
        step(20, () -> camera(new Vec3(3000, Y + 5, 3000), new Vec3(3010, Y, 3010)));
        until(1200, () -> placed.stream().allMatch(p -> level().getEntity(p.getUUID()) == null));
        step(20, () -> camera(new Vec3(FAR + 11, Y + 14, FAR + 34), new Vec3(FAR + 11, Y, FAR + 8)));
        until(1200, () -> placed.stream().allMatch(p -> level().getEntity(p.getUUID()) != null));
        // the server has them again; now the client must receive every one of them, or this times out
        until(200, () -> placed.stream().allMatch(p -> level().getEntity(p.getUUID()) instanceof QingNpcEntity n && clientSide(n) != null));
        step(0, () -> report.addProperty("client_received_all_after_reload", true));
        step(20, () -> { verify(); shot("after_chunk_reload"); });
        step(0, () -> mc.level.disconnect());
        step(0, () -> { mc.disconnect(); mc.setScreen(new TitleScreen()); });
        until(1200, () -> mc.getSingleplayerServer() == null);
    }

    private void verify() {
        int good = 0;
        for (var e : report.entrySet()) {
            if (e.getKey().length() != 36) continue;
            Entity server = level().getEntity(UUID.fromString(e.getKey()));
            String id = e.getValue().getAsString();
            if (!(server instanceof QingNpcEntity n) || !n.getCharacterId().equals(id)) throw new IllegalStateException("identity lost: " + id);
            QingNpcEntity client = clientSide(n);
            if (client == null || !client.getCharacterId().equals(id)) throw new IllegalStateException("client " + (client == null ? "has not received " : "shows " + client.getCharacterId() + " instead of ") + id);
            good++;
        }
        report.addProperty("verified", good);
    }

    private void persistRead() {
        step(0, () -> {
            try {
                JsonObject before = JsonParser.parseString(Files.readString(out.resolveSibling("persist1").resolve("report.json"))).getAsJsonObject();
                before.entrySet().stream().filter(e -> e.getKey().length() == 36).forEach(e -> report.add(e.getKey(), e.getValue()));
            } catch (IOException e) {
                throw new IllegalStateException(e);
            }
            mc.createWorldOpenFlows().openWorld(WORLD, () -> { throw new IllegalStateException("world did not open"); });
        });
        enter();
        step(60, () -> camera(new Vec3(FAR + 11, Y + 14, FAR + 34), new Vec3(FAR + 11, Y, FAR + 8)));
        step(20, () -> { verify(); shot("after_game_restart"); });
    }

    // ------------------------------------------------------------ frame timing
    final List<Long> frames = new ArrayList<>();
    private long lastFrame;
    boolean timing;

    private void frame() {
        long now = System.nanoTime();
        if (timing && lastFrame != 0) frames.add(now - lastFrame);
        lastFrame = now;
    }

    /** Measures GeckoLib's own drawing and the mod's drawing in turn on the same NPCs: A B A B. */
    private void measure(String name, int seconds) {
        List<List<Long>> kept = List.of(new ArrayList<>(), new ArrayList<>());
        for (int k = 0; k < 4; k++) {
            int mode = k % 2;
            step(15, () -> QingNpcRenderer.classic = mode == 0);
            step(seconds * 20, () -> { frames.clear(); timing = true; });
            step(0, () -> { timing = false; kept.get(mode).addAll(frames); });
        }
        step(0, () -> {
            JsonObject o = new JsonObject();
            for (int mode = 0; mode < 2; mode++) {
                List<Long> f = kept.get(mode).stream().sorted().toList();
                double mean = f.stream().mapToLong(x -> x).average().orElseThrow() / 1e6;
                JsonObject m = new JsonObject();
                m.addProperty("fps", Math.round(10000 / mean) / 10.0);
                m.addProperty("frame_ms_mean", Math.round(mean * 100) / 100.0);
                m.addProperty("frame_ms_p95", Math.round(f.get((int) (f.size() * 0.95)) / 1e4) / 100.0);
                m.addProperty("frames", f.size());
                o.add(mode == 0 ? "geckolib" : "optimised", m);
            }
            o.addProperty("entities", mc.levelRenderer.getEntityStatistics());
            o.addProperty("server_tick_ms", mc.getSingleplayerServer().getAverageTickTimeNanos() / 1e6);
            System.gc();
            Runtime rt = Runtime.getRuntime();
            o.addProperty("heap_used_mb", (rt.totalMemory() - rt.freeMemory()) >> 20);
            report.add(name, o);
            shot(name);
        });
    }

    private void perf() {
        createWorld();
        enter();
        step(0, () -> {
            mc.options.enableVsync().set(false); mc.options.framerateLimit().set(260); mc.options.fov().set(70);
            report.addProperty("window", mc.getWindow().getWidth() + "x" + mc.getWindow().getHeight());
        });
        step(100, () -> camera(new Vec3(9, Y + 9, 30), new Vec3(9, Y, 8)));
        List<String> ids = ids();
        for (int count : new int[] {0, 10, 25, 50, 100}) {
            step(40, () -> { while (placed.size() < count) { int n = placed.size(); place(ids.get(n % ids.size()), (n % 10) * 2, (n / 10) * 2, 0, false); } });
            measure("npcs_" + count, 4);
        }
        // the two ends of the detail range, standing still
        step(40, () -> { clear(); for (int n = 0; n < 25; n++) place(ids.get(n * 4), (n % 9) * 1.2, -(n / 9) * 1.6, 0, true); });
        step(20, () -> camera(new Vec3(4.8, Y + 2.4, 6), new Vec3(4.8, Y + 1, -1)));
        measure("near_25", 4);
        step(40, () -> { clear(); for (int n = 0; n < 100; n++) place(ids.get(n), (n % 20) * 1.5, -(n / 20) * 2, 0, true); });
        step(20, () -> camera(new Vec3(14, Y + 6, 42), new Vec3(14, Y, -4)));
        measure("far_100", 4);
    }

    // ------------------------------------------------------------ detail levels, side by side with GeckoLib's own picture
    private void lod() {
        createWorld();
        enter();
        step(0, () -> mc.options.fov().set(70));
        for (String id : ids()) {
            step(20, () -> { clear(); command("tick unfreeze"); place(id, 0, 0, 0, true); });
            until(100, () -> clientSide(placed.getFirst()) != null);
            step(10, () -> orbit(0, 0, 30, 5, 1.9, 1.1));
            step(10, () -> command("tick freeze"));
            for (int distance : new int[] {5, 20, 40}) for (boolean old : new boolean[] {true, false}) {
                step(8, () -> { QingNpcRenderer.classic = old; orbit(0, 0, 30, distance, 1.9 + distance * 0.1, 1.1); });
                step(0, () -> shot(id + "_" + distance + (old ? "_geckolib" : "_mod")));
            }
        }
        step(0, () -> command("tick unfreeze"));
    }

    // ------------------------------------------------------------ every action of every character, in groups
    private static final int COLUMNS = 7, GROUP = 14;

    private void animations() {
        createWorld();
        enter();
        step(20, () -> camera(new Vec3(6.6, Y + 5.2, 17), new Vec3(6.6, Y + 0.7, -1.6)));
        List<CharacterDefinition> all = ids().stream().map(i -> CharacterRegistry.get(i).orElseThrow()).toList();
        for (CharacterDefinition c : all) report.add(c.id(), new JsonObject());
        List<String> names = new ArrayList<>(List.of("walk"));
        all.stream().flatMap(c -> c.actions().stream()).distinct().sorted().forEach(names::add);
        for (String name : names) {
            List<CharacterDefinition> owners = all.stream().filter(c -> name.equals("walk") || c.actions().contains(name)).toList();
            for (int from = 0; from < owners.size(); from += GROUP) group(name, from / GROUP, owners.subList(from, Math.min(owners.size(), from + GROUP)));
        }
    }

    private void group(String name, int number, List<CharacterDefinition> group) {
        boolean walk = name.equals("walk");
        step(4, () -> { clear(); for (int n = 0; n < group.size(); n++) place(group.get(n).id(), n % COLUMNS * 2.2 - (walk ? 1.5 : 0), -(n / COLUMNS) * 3.4, walk ? -90 : 15, !walk); });
        until(200, () -> placed.stream().allMatch(p -> clientSide(p) != null));
        String file = name + "_" + number;
        if (walk) {
            List<Double> start = new ArrayList<>();
            step(0, () -> placed.forEach(p -> start.add(p.getX())));
            for (int k = 0; k < 9; k++) {
                int f = k;
                step(5, () -> { stride(); if (f == 5 || f == 7) shot(file + "_" + (f == 5 ? 1 : 2)); });
            }
            step(0, () -> { for (int n = 0; n < group.size(); n++) report.getAsJsonObject(group.get(n).id()).addProperty("walk", Math.round((placed.get(n).getX() - start.get(n)) * 100) / 100.0); });
        } else {
            step(14, () -> placed.forEach(p -> { if (!p.playAction(name)) throw new IllegalStateException("refused " + name + " " + p.getCharacterId()); }));
            step(0, () -> {
                for (QingNpcEntity p : placed) {
                    var action = clientSide(p).getAnimatableInstanceCache().getManagerForId(p.getId()).getAnimationControllers().get(QingNpcEntity.ACTION);
                    var current = action.getCurrentAnimation();
                    report.getAsJsonObject(p.getCharacterId()).addProperty(name, action.isPlayingTriggeredAnimation() && current != null && current.animation().name().equals(name));
                }
                shot(file + "_1");
            });
            step(name.equals("kowtow") ? 24 : 10, () -> {});
            step(0, () -> shot(file + "_2"));
        }
    }

    private void stride() {
        Objects.requireNonNull(mc.getSingleplayerServer()).executeBlocking(() -> placed.forEach(p -> p.getNavigation().moveTo(p.getX() + 6, Y, p.getZ(), 0.68)));
    }
}
