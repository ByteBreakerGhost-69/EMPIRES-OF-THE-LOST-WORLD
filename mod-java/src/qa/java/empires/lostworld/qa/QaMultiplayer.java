package empires.lostworld.qa;

import com.google.gson.GsonBuilder;
import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import empires.lostworld.entity.QingNpcEntity;
import java.io.IOException;
import java.net.InetAddress;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.ConnectScreen;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.client.multiplayer.ServerData;
import net.minecraft.client.multiplayer.resolver.ServerAddress;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

/**
 * Two real clients on one machine: the host's integrated server accepts a second player over TCP on the loopback address.
 * Host and guest take turns through marker files in a shared folder and each writes down what its own side sees.
 */
final class QaMultiplayer {
    private static final int PORT = 25599;
    private static final int WALKERS = 5;
    private static final Vec3 VIEW = new Vec3(QaClient.FAR + 11, QaClient.Y + 14, QaClient.FAR + 34);
    private static final float YAW = 180, PITCH = 28;
    private final QaClient qa;
    private final Minecraft mc = Minecraft.getInstance();
    private final Path shared = Path.of(System.getProperty("empires.qa.shared"));
    private final JsonArray track = new JsonArray();
    private final List<UUID> walkers = new ArrayList<>();
    private boolean recording;
    private QingNpcEntity star;
    private int triggeredTicks;
    private boolean watching;

    QaMultiplayer(QaClient qa) {
        this.qa = qa;
        ClientTickEvents.END_CLIENT_TICK.register(c -> tick());
    }

    private void mark(String name) {
        write(name, new JsonObject());
    }

    private void write(String name, JsonObject content) {
        try {
            Path temp = shared.resolve(name + ".tmp");
            Files.writeString(temp, new GsonBuilder().create().toJson(content));
            Files.move(temp, shared.resolve(name));
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
    }

    private JsonObject read(String name) {
        try {
            return JsonParser.parseString(Files.readString(shared.resolve(name))).getAsJsonObject();
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
    }

    private void await(String name) {
        qa.until(6000, () -> Files.exists(shared.resolve(name)));
    }

    /** Position and pose of the walking NPCs on this side, once per tick, keyed by the shared world time. */
    private void tick() {
        if (watching && star() instanceof QingNpcEntity s && s.getAnimatableInstanceCache().getManagerForId(s.getId()).getAnimationControllers().get(QingNpcEntity.ACTION).isPlayingTriggeredAnimation()) triggeredTicks++;
        if (!recording || mc.level == null) return;
        var server = mc.getSingleplayerServer();
        if (server == null) sample(mc.level);
        else server.executeBlocking(() -> sample(qa.level()));
    }

    private Entity star() {
        return mc.level == null ? null : byId(mc.level, UUID.fromString(read("ids").get("star").getAsString()));
    }

    private static Entity byId(Level level, UUID id) {
        if (level instanceof net.minecraft.server.level.ServerLevel s) return s.getEntity(id);
        for (Entity e : ((net.minecraft.client.multiplayer.ClientLevel) level).entitiesForRendering()) if (e.getUUID().equals(id)) return e;
        return null;
    }

    private void sample(Level level) {
        for (UUID id : walkers) {
            Entity e = byId(level, id);
            if (e == null) continue;
            JsonArray row = new JsonArray();
            row.add(level.getGameTime());
            row.add(id.toString());
            row.add(e.getX());
            row.add(e.getZ());
            track.add(row);
        }
    }

    // ------------------------------------------------------------ host
    void host() {
        qa.createWorld();
        qa.enter();
        qa.step(20, this::listen);
        qa.step(40, () -> qa.camera(VIEW, VIEW.add(0, -14 * Math.tan(Math.toRadians(PITCH)), 0)));
        List<String> ids = qa.ids();
        for (int i = 0; i < ids.size(); i++) { int n = i; qa.step(0, () -> qa.place(ids.get(n), QaClient.FAR + n % 12 * 2, QaClient.FAR + n / 12 * 2, 0, true)); }
        for (int i = 0; i < WALKERS; i++) { int n = i; qa.step(0, () -> qa.place(ids.get(n * 20), QaClient.FAR + 2, QaClient.FAR + 21 + n * 1.5, -90, false)); }
        qa.step(20, () -> {
            JsonObject o = new JsonObject();
            for (QingNpcEntity p : qa.placed) o.addProperty(p.getUUID().toString(), p.getCharacterId());
            for (QingNpcEntity p : qa.placed.subList(ids.size(), qa.placed.size())) walkers.add(p.getUUID());
            star = qa.placed.get(ids.size() - 10);
            o.addProperty("star", star.getUUID().toString());
            write("ids", o);
            qa.placed.forEach(p -> { if (walkers.contains(p.getUUID())) p.getNavigation().stop(); });
            mark("published");
        });
        qa.until(6000, () -> players() == 2);
        qa.step(40, () -> { qa.command("gamemode spectator @a"); everyoneTo(VIEW, YAW, PITCH); });
        qa.step(0, () -> mark("look"));
        await("guest_saw_all");
        // movement
        qa.step(0, () -> { recording = true; mark("walk"); });
        for (int k = 0; k < 16; k++) qa.step(5, () -> mc.getSingleplayerServer().executeBlocking(() -> {
            for (UUID id : walkers) if (byId(qa.level(), id) instanceof QingNpcEntity n) n.getNavigation().moveTo(n.getX() + 6, QaClient.Y, n.getZ(), 0.68);
        }));
        qa.step(20, () -> qa.shot("host_walk"));
        qa.step(0, () -> { recording = false; JsonObject o = new JsonObject(); o.add("rows", track); write("track_server", o); });
        await("track_client");
        // one action, seen on both sides
        qa.step(20, () -> mark("action"));
        qa.step(14, () -> { watching = true; if (!star.playAction(star.getCharacter().orElseThrow().greeting())) throw new IllegalStateException("refused"); });
        qa.step(60, () -> qa.shot("host_action"));
        qa.step(0, () -> { watching = false; qa.report.addProperty("host_action_ticks", triggeredTicks); });
        await("guest_action");
        // both players greet the same NPC in the same tick range
        qa.step(20, () -> { qa.command("gamemode creative @a"); beside(); mc.options.hideGui = false; });
        qa.step(10, () -> mark("greet"));
        qa.step(12, this::greet);
        qa.step(80, () -> { qa.report.addProperty("busy_after_two_greetings", star.isBusy()); qa.shot("host_greet"); });
        qa.step(0, () -> { qa.report.addProperty("free_afterwards", !star.isBusy()); qa.report.addProperty("star_id_unchanged", star.getCharacterId().equals(read("ids").get(star.getUUID().toString()).getAsString())); });
        await("guest_greet");
        // the guest leaves the area and comes back
        qa.step(0, () -> { mc.options.hideGui = true; guestTo(new Vec3(-2000, QaClient.Y + 5, -2000)); mark("away"); });
        await("guest_lost_them");
        qa.step(10, () -> { qa.command("gamemode spectator @a"); everyoneTo(VIEW, YAW, PITCH); });
        qa.step(0, () -> mark("back"));
        await("guest_returned");
        // the guest logs out and in again
        qa.until(2400, () -> players() == 1);
        qa.step(0, () -> mark("rejoin"));
        qa.until(6000, () -> players() == 2);
        qa.step(40, () -> { qa.command("gamemode spectator @a"); everyoneTo(VIEW, YAW, PITCH); });
        qa.step(0, () -> mark("look2"));
        await("guest_rejoined");
        // the server goes down and comes back with the same world
        qa.step(0, () -> mc.level.disconnect());
        qa.step(0, () -> { mc.disconnect(); mc.setScreen(new TitleScreen()); });
        qa.until(2400, () -> mc.getSingleplayerServer() == null);
        qa.step(20, () -> mc.createWorldOpenFlows().openWorld(QaClient.WORLD, () -> { throw new IllegalStateException("world did not open"); }));
        qa.enter();
        qa.step(20, this::listen);
        qa.step(0, () -> mark("restarted"));
        qa.until(6000, () -> players() == 2);
        qa.step(60, () -> { qa.command("gamemode spectator @a"); everyoneTo(VIEW, YAW, PITCH); });
        qa.step(0, () -> mark("look3"));
        await("guest_done");
    }

    /** Listens on this machine only, without asking the session server: both clients are offline test accounts. */
    private void listen() {
        var server = mc.getSingleplayerServer();
        server.setUsesAuthentication(false);
        try {
            server.getConnection().startTcpServerListener(InetAddress.getLoopbackAddress(), PORT);
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
    }

    private int players() {
        var server = mc.getSingleplayerServer();
        return server == null ? 0 : server.getPlayerList().getPlayerCount();
    }

    private void everyoneTo(Vec3 at, float yaw, float pitch) {
        qa.aim(yaw, pitch);
        var server = mc.getSingleplayerServer();
        server.executeBlocking(() -> server.getPlayerList().getPlayers().forEach(p -> p.teleportTo(qa.level(), at.x, at.y, at.z, yaw, pitch)));
    }

    private void guestTo(Vec3 at) {
        var server = mc.getSingleplayerServer();
        server.executeBlocking(() -> server.getPlayerList().getPlayers().get(1).teleportTo(qa.level(), at.x, at.y, at.z, 0, 0));
    }

    private void beside() {
        var server = mc.getSingleplayerServer();
        qa.aim(160, 15);
        server.executeBlocking(() -> {
            var players = server.getPlayerList().getPlayers();
            players.get(0).teleportTo(qa.level(), star.getX() + 0.7, QaClient.Y, star.getZ() + 2.2, 160, 15);
            players.get(1).teleportTo(qa.level(), star.getX() - 0.7, QaClient.Y, star.getZ() + 2.2, -160, 15);
        });
    }

    private void greet() {
        mc.gameMode.interact(mc.player, star(), InteractionHand.MAIN_HAND);
    }

    // ------------------------------------------------------------ guest
    void guest() {
        await("published");
        join();
        await("look");
        identities("first_join");
        qa.step(0, () -> { qa.shot("guest_all"); mark("guest_saw_all"); });
        qa.step(0, () -> read("ids").entrySet().stream().skip(qa.ids().size()).limit(WALKERS).forEach(e -> walkers.add(UUID.fromString(e.getKey()))));
        await("walk");
        qa.step(60, () -> recording = true);
        qa.step(0, () -> qa.shot("guest_walk"));
        await("track_server");
        qa.step(0, () -> { recording = false; JsonObject o = new JsonObject(); o.add("rows", track); write("track_client", o); });
        await("action");
        qa.step(34, () -> watching = true);
        qa.step(60, () -> qa.shot("guest_action"));
        qa.step(0, () -> { watching = false; qa.report.addProperty("guest_action_ticks", triggeredTicks); mark("guest_action"); });
        await("greet");
        qa.step(10, () -> { mc.options.hideGui = false; qa.aim(-160, 15); });
        qa.step(12, this::greet);
        qa.step(20, () -> qa.shot("guest_greet"));
        qa.step(0, () -> { mc.options.hideGui = true; mark("guest_greet"); });
        await("away");
        qa.until(2400, () -> count() == 0);
        qa.step(0, () -> { qa.report.addProperty("npcs_while_away", count()); mark("guest_lost_them"); });
        await("back");
        identities("after_chunk_unload");
        qa.step(0, () -> mark("guest_returned"));
        qa.step(0, () -> mc.level.disconnect());
        qa.step(20, () -> { mc.disconnect(); mc.setScreen(new TitleScreen()); });
        await("rejoin");
        join();
        await("look2");
        identities("after_rejoin");
        qa.step(0, () -> mark("guest_rejoined"));
        await("restarted");
        qa.until(2400, () -> mc.level == null);
        qa.step(20, () -> mc.setScreen(new TitleScreen()));
        join();
        await("look3");
        identities("after_server_restart");
        qa.step(0, () -> { qa.shot("guest_after_restart"); mark("guest_done"); });
    }

    private void join() {
        String address = "127.0.0.1:" + PORT;
        qa.step(20, () -> ConnectScreen.startConnecting(new TitleScreen(), mc, ServerAddress.parseString(address), new ServerData("qa", address, ServerData.Type.OTHER), false, null));
        qa.until(2400, () -> mc.level != null && mc.player != null && mc.screen == null);
        qa.step(20, () -> { mc.options.hideGui = true; mc.options.fov().set(30); qa.aim(YAW, PITCH); });
    }

    private int count() {
        int n = 0;
        for (Entity e : mc.level.entitiesForRendering()) if (e instanceof QingNpcEntity) n++;
        return n;
    }

    /** Every NPC the server listed must be here under the same character id. */
    private void identities(String name) {
        qa.until(1200, () -> count() >= read("ids").size() - 1);
        qa.step(20, () -> qa.aim(YAW, PITCH));
        qa.step(0, () -> {
            int good = 0, wrong = 0;
            for (var e : read("ids").entrySet()) {
                if (e.getKey().equals("star")) continue;
                if (byId(mc.level, UUID.fromString(e.getKey())) instanceof QingNpcEntity n && n.getCharacterId().equals(e.getValue().getAsString())) good++; else wrong++;
            }
            JsonObject o = new JsonObject();
            o.addProperty("same", good);
            o.addProperty("different_or_missing", wrong);
            qa.report.add(name, o);
            if (wrong > 0) throw new IllegalStateException(name + ": " + wrong + " NPCs differ");
        });
    }
}
