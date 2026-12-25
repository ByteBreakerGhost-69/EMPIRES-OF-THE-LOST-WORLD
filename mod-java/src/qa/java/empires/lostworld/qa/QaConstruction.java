package empires.lostworld.qa;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import empires.lostworld.construction.Blueprint;
import empires.lostworld.construction.ConstructionManager;
import empires.lostworld.construction.Project;
import empires.lostworld.construction.Site;
import empires.lostworld.construction.Snapshot;
import empires.lostworld.construction.Survey;
import empires.lostworld.registry.GlazedRoofBlocks;
import empires.lostworld.palace.PalaceBlocks;
import java.io.IOException;
import java.lang.management.ManagementFactory;
import java.lang.reflect.Field;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.client.renderer.block.model.BakedQuad;
import net.minecraft.client.renderer.texture.MissingTextureAtlasSprite;
import net.minecraft.client.resources.model.BakedModel;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.Registries;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.util.RandomSource;
import net.minecraft.world.Difficulty;
import net.minecraft.world.level.GameRules;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.LevelSettings;
import net.minecraft.world.level.WorldDataConfiguration;
import net.minecraft.world.level.biome.Biomes;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.Rotation;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.FlatLevelSource;
import net.minecraft.world.level.levelgen.WorldOptions;
import net.minecraft.world.level.levelgen.flat.FlatLayerInfo;
import net.minecraft.world.level.levelgen.flat.FlatLevelGeneratorSettings;
import net.minecraft.world.level.levelgen.presets.WorldPresets;
import net.minecraft.world.phys.Vec3;

/** The placement tool and the roof tiles in a real client: a separate flat world with its ground at Y 64, never a world of the player. */
final class QaConstruction {
    private static final String WORLD = "empires_construct_test";
    /** Where the building stands. A rehearsal takes its place and its world, a copy, from a file; the place is never written down in the mod. */
    private final Site SITE;
    final int x0, z0;
    final JsonObject order;
    private final String folder;
    private final QaClient qa;
    private final Minecraft mc = Minecraft.getInstance();
    String before;
    private long began;

    QaConstruction(QaClient qa) {
        this.qa = qa; String f = System.getProperty("empires.qa.site", "");
        try { order = f.isBlank() ? null : com.google.gson.JsonParser.parseString(Files.readString(java.nio.file.Path.of(f))).getAsJsonObject(); } catch (IOException e) { throw new IllegalStateException(e); }
        x0 = order == null ? 100 : order.get("x").getAsInt(); z0 = order == null ? 100 : order.get("z").getAsInt(); folder = order == null || order.get("world").getAsString().equals("flat") ? WORLD : order.get("world").getAsString(); SITE = new Site(x0, 64, z0, Rotation.NONE);
    }

    // ------------------------------------------------------------ helpers
    void create() {
        if (!folder.equals(WORLD)) { open(); qa.step(60, () -> { mc.options.fov().set(70); mc.options.enableVsync().set(false); mc.options.framerateLimit().set(260); look(39, 40, 150, 39, 10, 60); }); return; }
        qa.step(0, () -> mc.createWorldOpenFlows().createFreshLevel(WORLD, new LevelSettings(WORLD, GameType.CREATIVE, false, Difficulty.PEACEFUL, true, new GameRules(), WorldDataConfiguration.DEFAULT), new WorldOptions(1, false, false), r -> {
            FlatLevelGeneratorSettings f = new FlatLevelGeneratorSettings(java.util.Optional.empty(), r.registryOrThrow(Registries.BIOME).getHolderOrThrow(Biomes.PLAINS), List.of());
            f.getLayersInfo().addAll(List.of(new FlatLayerInfo(1, Blocks.BEDROCK), new FlatLayerInfo(118, Blocks.STONE), new FlatLayerInfo(9, Blocks.DIRT), new FlatLayerInfo(1, Blocks.GRASS_BLOCK))); f.updateLayers();
            return r.registryOrThrow(Registries.WORLD_PRESET).getHolderOrThrow(WorldPresets.FLAT).value().createWorldDimensions().replaceOverworldGenerator(r, new FlatLevelSource(f));
        }, mc.screen));
        qa.enter();
        qa.step(60, () -> { mc.options.fov().set(70); mc.options.enableVsync().set(false); mc.options.framerateLimit().set(260); look(39, 40, 150, 39, 10, 60); });
    }

    ConstructionManager manager() { return ConstructionManager.get(); }
    /** The project at the place of this run. Other buildings may stand in the same world; they are never picked. */
    Project project() { return manager().projects.values().stream().filter(p -> p.site.equals(SITE)).findFirst().orElseThrow(); }
    boolean begun() { return manager().projects.values().stream().anyMatch(p -> p.site.equals(SITE)); }
    List<Project> others() { return manager().projects.values().stream().filter(p -> !p.site.equals(SITE)).toList(); }
    void server(Runnable r) { Objects.requireNonNull(mc.getSingleplayerServer()).executeBlocking(r); }
    /** The command line of the player, exactly as an operator would type it. */
    void type(String c) { server(() -> { ServerPlayer p = mc.getSingleplayerServer().getPlayerList().getPlayers().getFirst(); mc.getSingleplayerServer().getCommands().performPrefixedCommand(p.createCommandSourceStack().withPermission(4), c); }); }
    String code() { try { Field f = ConstructionManager.class.getDeclaredField("surveys"); f.setAccessible(true); return ((Map<?, ?>) f.get(manager())).values().stream().map(v -> (Survey) v).filter(v -> v.site.equals(SITE)).reduce((a, b) -> b).orElseThrow().code; } catch (ReflectiveOperationException e) { throw new IllegalStateException(e); } }
    String digest() { Snapshot s = new Snapshot(SITE.box(blueprint())); s.readFrom(qa.level(), Long.MAX_VALUE); return s.digest(); }
    String name() { return order != null && order.has("blueprint") ? order.get("blueprint").getAsString() : "jingren_gong"; }
    Blueprint blueprint() { try { return manager().blueprint(name()); } catch (ConstructionManager.Refusal e) { throw new IllegalStateException(e.text.getString()); } }
    void need(boolean b, String what) { if (!b) throw new IllegalStateException(what); }

    /** Camera in blueprint coordinates; y counts from the court. */
    private void look(double x, double y, double z, double tx, double ty, double tz) { qa.camera(new Vec3(x0 + x, 65 + y, z0 + z), new Vec3(x0 + tx, 65 + ty, z0 + tz)); }
    /** Every chunk that the player can see from here has arrived. */
    boolean loaded() {
        int r = mc.options.renderDistance().get() - 2, cx = mc.player.chunkPosition().x, cz = mc.player.chunkPosition().z; for (int a = -r; a <= r; a++) for (int b = -r; b <= r; b++) if (a * a + b * b <= r * r && mc.level.getChunkSource().getChunk(cx + a, cz + b, net.minecraft.world.level.chunk.status.ChunkStatus.FULL, false) == null) return false; return true;
    }

    /** Light on this screen against the light of the server, in the air above the site and 16 blocks around it. */
    JsonObject light() {
        int cells = 0, sky = 0, block = 0, black = 0; Blueprint b = blueprint();
        for (BlockPos p : BlockPos.betweenClosed(x0 - 16, 65, z0 - 16, x0 + b.sizeX + 15, 88, z0 + b.sizeZ + 15)) { cells++; int s = mc.level.getBrightness(net.minecraft.world.level.LightLayer.SKY, p), t = qa.level().getBrightness(net.minecraft.world.level.LightLayer.SKY, p); if (s != t) sky++; if (s == 0 && t == 15) black++; if (mc.level.getBrightness(net.minecraft.world.level.LightLayer.BLOCK, p) != qa.level().getBrightness(net.minecraft.world.level.LightLayer.BLOCK, p)) block++; }
        JsonObject o = new JsonObject(); o.addProperty("cells", cells); o.addProperty("sky_light_different_on_the_screen", sky); o.addProperty("lamp_light_different_on_the_screen", block); o.addProperty("black_on_the_screen_under_open_sky", black); return o;
    }

    void picture(String name, double x, double y, double z, double tx, double ty, double tz) { qa.step(50, () -> look(x, y, z, tx, ty, tz)); qa.until(4800, this::loaded); qa.until(1200, () -> mc.levelRenderer.hasRenderedAllSections()); qa.step(10, () -> {}); qa.step(0, () -> qa.shot(name)); }

    void measure(String name, int seconds) {
        qa.until(1200, () -> mc.levelRenderer.hasRenderedAllSections());
        qa.step(20, () -> {}); qa.step(seconds * 20, () -> { qa.frames.clear(); qa.timing = true; });
        qa.step(0, () -> { qa.timing = false; qa.report.add(name, figures()); });
    }

    private JsonObject figures() {
        JsonObject o = new JsonObject(); List<Long> f = qa.frames.stream().sorted().toList(); double mean = f.stream().mapToLong(x -> x).average().orElse(0) / 1e6;
        o.addProperty("fps", Math.round(10000 / mean) / 10.0); o.addProperty("frame_ms_mean", Math.round(mean * 100) / 100.0); o.addProperty("frame_ms_p95", Math.round(f.get((int) (f.size() * .95)) / 1e4) / 100.0); o.addProperty("frame_ms_worst", Math.round(f.getLast() / 1e4) / 100.0); o.addProperty("frames", f.size());
        o.addProperty("server_tick_ms", Math.round(mc.getSingleplayerServer().getAverageTickTimeNanos() / 1e4) / 100.0); o.addProperty("entities", mc.levelRenderer.getEntityStatistics()); return o;
    }

    private void memory(String name) {
        qa.step(20, System::gc);
        qa.step(0, () -> { Runtime r = Runtime.getRuntime(); JsonObject o = new JsonObject(); o.addProperty("heap_used_mb", (r.totalMemory() - r.freeMemory()) >> 20); o.addProperty("heap_max_mb", r.maxMemory() >> 20); o.addProperty("outside_heap_mb", ManagementFactory.getMemoryMXBean().getNonHeapMemoryUsage().getUsed() >> 20); if (ManagementFactory.getOperatingSystemMXBean() instanceof com.sun.management.OperatingSystemMXBean os) { o.addProperty("process_committed_mb", os.getCommittedVirtualMemorySize() >> 20); o.addProperty("computer_free_mb", os.getFreeMemorySize() >> 20); } qa.report.add(name, o); });
    }

    /** Every state of the roof tiles and every state in the building must have a real model and real textures in this client. */
    private void models() {
        BakedModel missing = mc.getModelManager().getMissingModel(); Set<BlockState> all = new HashSet<>(); int tiles = 0; Set<String> bad = new TreeSet<>(), sprites = new TreeSet<>();
        for (Block b : GlazedRoofBlocks.all()) { all.addAll(b.getStateDefinition().getPossibleStates()); tiles += b.getStateDefinition().getPossibleStates().size(); }
        for (Blueprint.Unit u : blueprint().units) all.addAll(List.of(u.states()));
        for (Block b : PalaceBlocks.ALL.values()) all.addAll(b.getStateDefinition().getPossibleStates());
        for (BlockState s : all) {
            if (s.isAir() || s.is(Blocks.WATER)) continue; BakedModel m = mc.getBlockRenderer().getBlockModel(s); if (m == missing) { bad.add("no model: " + s); continue; }
            List<BakedQuad> q = new ArrayList<>(m.getQuads(s, null, RandomSource.create(1))); for (Direction d : Direction.values()) q.addAll(m.getQuads(s, d, RandomSource.create(1)));
            if (q.isEmpty() && !PalaceBlocks.is(s, "door") && s.getRenderShape() == net.minecraft.world.level.block.RenderShape.MODEL) bad.add("empty model: " + s);
            for (BakedQuad k : q) { if (k.getSprite().contents().name().equals(MissingTextureAtlasSprite.getLocation())) bad.add("no texture: " + s); if (k.getSprite().contents().name().getNamespace().equals("empires")) sprites.add(k.getSprite().contents().name().getPath()); }
            if (m.getParticleIcon().contents().name().equals(MissingTextureAtlasSprite.getLocation())) bad.add("no particle texture: " + s);
        }
        List<Block> own = new ArrayList<>(GlazedRoofBlocks.all()); own.addAll(PalaceBlocks.ALL.values());
        for (Block b : own) if (mc.getItemRenderer().getItemModelShaper().getItemModel(b.asItem()) == missing) bad.add("no item model: " + b);
        for (Block b : own) if (b.getName().getString().startsWith("block.")) bad.add("no name: " + b);
        JsonObject o = new JsonObject(); o.addProperty("states_checked", all.size()); o.addProperty("roof_tile_states", tiles); o.addProperty("palace_blocks", PalaceBlocks.ALL.size()); JsonArray p = new JsonArray(); bad.forEach(p::add); o.add("problems", p); JsonArray sp = new JsonArray(); sprites.forEach(sp::add); o.add("own_textures_used", sp); qa.report.add("models", o); need(bad.isEmpty(), "models: " + bad);
    }

    void survey() {
        qa.step(0, () -> { before = digest(); type("empires construct testworld " + mc.getSingleplayerServer().getWorldData().getLevelName()); type("empires construct preview " + name() + " " + x0 + " 64 " + z0); });
        qa.until(1200, () -> !manager().busy());
    }

    void begin() { qa.step(0, () -> { String c = code(); began = System.nanoTime(); type("empires construct start " + c); need(manager().busy(), "did not start"); }); }

    // ------------------------------------------------------------ phases
    void build() {
        create(); qa.step(0, this::models); qa.step(40, () -> look(20, 3, 89, 44, 6, 52)); measure("fps_empty_site", 5); memory("memory_empty_site");
        survey();
        qa.step(60, () -> look(98, 38, 128, 39, 4, 48)); qa.until(1200, () -> mc.levelRenderer.hasRenderedAllSections());
        qa.step(0, () -> {
            BlockPos ridge = new BlockPos(x0 + 39, 84, z0 + 48); JsonObject o = new JsonObject(); boolean client = !mc.level.getBlockState(ridge).isAir(), server = qa.level().getBlockState(ridge).isAir(); o.addProperty("client_sees_building", client); o.addProperty("server_world_unchanged", server && digest().equals(before)); qa.report.add("preview", o); need(client && server, "preview"); qa.shot("01_preview_only_client");
        });
        qa.step(20, () -> type("empires construct hide")); qa.step(0, () -> { boolean gone = mc.level.getBlockState(new BlockPos(x0 + 39, 84, z0 + 48)).isAir(); qa.report.getAsJsonObject("preview").addProperty("hidden_again", gone); need(gone, "preview stayed"); });
        begin(); qa.step(0, () -> { qa.frames.clear(); qa.timing = true; });
        qa.until(200, () -> begun()); qa.until(6000, () -> project().percent() >= 55); qa.step(0, () -> qa.shot("02_while_building"));
        qa.until(12000, () -> !manager().busy());
        qa.step(0, () -> { qa.timing = false; need(project().state == Project.State.COMPLETE, project().state + " " + project().note); JsonObject o = figures(); o.addProperty("seconds", Math.round((System.nanoTime() - began) / 1e8) / 10.0); o.add("tool", project().report()); qa.report.add("placement", o); need(project().worldDigest().equals(blueprint().sha256), "not as in the blueprint"); });
        qa.step(40, () -> mc.options.fov().set(60));
        picture("10_compound_southeast", 100, 42, 122, 39, 2, 50); picture("11_compound_southwest", -24, 34, 120, 40, 2, 48); picture("12_top", 39, 95, 47.6, 39, 0, 47.5);
        double[][] v = {{39.5, 2.4, 106, 39.5, 5, 92}, {23, 3, 88, 44, 8, 56}, {39.5, 4, 78, 39.5, 8.5, 56}, {72, 20, 66, 56, 12, 54}, {68, 24, 52, 54, 16, 49}, {33, 2.4, 63, 39.5, 8.5, 57}, {29.5, 2.2, 82, 26, 6, 77},
            {39.5, 4.4, 55, 39.5, 4.6, 44}, {29.5, 4.6, 54.5, 40, 3, 44}, {26, 4.8, 42, 21.5, 2.6, 54}, {52.8, 4.8, 53, 58, 2.6, 43}, {33.5, 4.8, 19.5, 21, 2.8, 12}, {45, 4.8, 19.8, 56, 2.8, 12}, {39.5, 4.4, 20.4, 39.5, 3.4, 12},
            {13, 3.8, 82, 6.5, 1.8, 67}, {65.5, 3.8, 65, 73, 2, 77}, {13, 3.8, 22.8, 5.5, 1.6, 35}, {65.5, 3.8, 22.8, 73.5, 1.6, 34}, {9.2, 3.4, 61, 5.8, 1.8, 54}, {69.6, 3.4, 53.5, 73.5, 2, 60}, {17.2, 3.6, 15, 6, 1.4, 11.5}, {61.6, 3.6, 15.4, 73, 2, 11}, {9.4, 3.4, 87.5, 5.4, 1.5, 86.8}, {69.4, 3.4, 87.5, 73.4, 1.4, 86.8},
            {44, 6, 36, 20, 3, 30}, {21.5, 4.4, 29.6, 21.5, 1.6, 34}, {25.6, 4.4, 18.6, 21, 2.6, 12.6}, {48.5, 4.6, 54.5, 38, 3, 45}};
        String[] n = {"20_gate", "21_front_court", "22_main_hall_front", "23_main_hall_corner", "24_roof", "25_name_board_and_eaves", "26_blossom_tree", "30_throne", "31_throne_room", "32_study", "33_tea_and_music", "34_bedroom", "35_dressing_and_sewing", "36_sitting_room", "40_dining", "41_painting", "42_maids", "43_textiles", "44_kitchen", "45_medicine", "46_bath", "47_wardrobe", "48_night_watch", "49_store", "50_rear_court", "51_well", "34_canopy_bed", "31_antiques_and_screen"};
        for (int i = 0; i < n.length; i++) picture(n[i], v[i][0], v[i][1], v[i][2], v[i][3], v[i][4], v[i][5]);
        if (order != null) { roofs(); showcase(); }
        measureViews("0_npc"); qa.step(60, () -> type("empires construct npc place " + project().id)); qa.step(0, () -> need(project().characters().size() == 8, "characters " + project().characters().size()));
        picture("52_characters_hall", 39.5, 4.4, 55, 37.5, 3, 46); picture("53_character_kitchen", 9.2, 3.4, 61, 6.5, 1.5, 55); measureViews("8_npc");
        qa.step(60, () -> server(() -> { try { for (int i = 0; i < 17; i++) manager().spawn(project(), blueprint().anchors.get(i)); } catch (ConstructionManager.Refusal e) { throw new IllegalStateException(e); } })); measureViews("25_npc");
        memory("memory_with_building"); qa.step(20, () -> qa.command("time set midnight")); picture("60_night", 100, 42, 122, 39, 2, 50); picture("61_night_court", 23, 3, 88, 44, 8, 56); qa.step(0, () -> qa.command("time set noon"));
        // leave the world, open it again: the building must be there, and the tool must know it
        qa.step(10, () -> type("empires construct npc remove " + project().id)); leave();
        open(); qa.step(40, () -> look(39, 30, 130, 39, 2, 50)); qa.step(0, () -> { Project p = project(); JsonObject o = new JsonObject(); o.addProperty("state", p.state.name()); o.addProperty("same_as_blueprint", p.worldDigest().equals(blueprint().sha256)); qa.report.add("after_reopening", o); need(p.state == Project.State.COMPLETE && p.worldDigest().equals(blueprint().sha256), "changed after reopening"); });
        qa.step(0, () -> { began = System.nanoTime(); type("empires construct rollback " + project().id + " " + manager().rollbackCode(project())); }); qa.until(12000, () -> !manager().busy());
        qa.step(0, () -> { JsonObject o = project().report(); o.addProperty("seconds", Math.round((System.nanoTime() - began) / 1e8) / 10.0); o.addProperty("site_exactly_as_before", digest().equals(before)); qa.report.add("rollback", o); need(project().state == Project.State.ROLLED_BACK && digest().equals(before), "rollback left a difference"); });
        picture("70_after_rollback", 100, 42, 122, 39, 2, 50); if (order != null) { qa.step(100, () -> {}); qa.step(0, () -> qa.shot("71_after_rollback_five_seconds_later")); }
    }

    private void measureViews(String name) { qa.step(40, () -> look(100, 42, 122, 39, 2, 50)); measure("fps_air_" + name, 5); qa.step(40, () -> look(20, 3, 89, 44, 6, 52)); measure("fps_court_" + name, 5); if (name.equals("25_npc")) qa.step(0, () -> qa.shot("54_fps_court_view")); qa.step(40, () -> look(39.5, 4.2, 54.5, 39.5, 4.5, 44)); measure("fps_hall_" + name, 5); }

    private void leave() { qa.step(0, () -> mc.level.disconnect()); qa.step(0, () -> { mc.disconnect(); mc.setScreen(new TitleScreen()); }); qa.until(2400, () -> mc.getSingleplayerServer() == null); }

    /** Each of the eight roof tiles where it really lies, close enough to judge it. */
    private void roofs() {
        for (Block b : GlazedRoofBlocks.all()) {
            String n = net.minecraft.core.registries.BuiltInRegistries.BLOCK.getKey(b).getPath(); int[] count = {0, 0};
            qa.step(40, () -> {
                Vec3 best = null, at = null; BlockPos.MutableBlockPos q = new BlockPos.MutableBlockPos();
                for (Blueprint.Unit u : blueprint().units) for (int i = 0; i < u.cells().length; i++) {
                    if (!u.states()[i].is(b)) continue; BlockPos p = SITE.at(blueprint(), u.cells()[i], q).immutable(); count[0]++; if (mc.level.getBlockState(p) == u.states()[i]) count[1]++; if (best != null) continue; Vec3 c = Vec3.atCenterOf(p);
                    for (double[] d : new double[][] {{2.6, 2, 2.6}, {-2.6, 2, 2.6}, {2.6, 2, -2.6}, {-2.6, 2, -2.6}, {3.2, 1.2, 0}, {0, 1.2, 3.2}, {-3.2, 1.2, 0}, {0, 1.2, -3.2}}) { Vec3 e = c.add(d[0], d[1], d[2]); var h = mc.level.clip(new net.minecraft.world.level.ClipContext(e, c, net.minecraft.world.level.ClipContext.Block.OUTLINE, net.minecraft.world.level.ClipContext.Fluid.NONE, mc.player)); if (mc.level.getBlockState(BlockPos.containing(e)).isAir() && h.getBlockPos().equals(p)) { best = e; at = c; break; } }
                }
                need(best != null, "no view of " + n); qa.camera(best, at); JsonObject o = qa.report.has("roof_tiles") ? qa.report.getAsJsonObject("roof_tiles") : new JsonObject(); o.addProperty(n, count[0] + " in the blueprint, " + count[1] + " right on the screen"); qa.report.add("roof_tiles", o); need(count[0] == count[1] && count[0] > 0, n + " differs on the screen");
            });
            qa.until(1200, () -> mc.levelRenderer.hasRenderedAllSections()); qa.step(10, () -> {}); qa.step(0, () -> qa.shot("13_" + n));
        }
    }

    /** Every custom block once, sixteen in a picture, on the open ground to the south. They exist only on this screen. */
    private void showcase() {
        List<BlockState> all = new ArrayList<>(); GlazedRoofBlocks.all().forEach(b -> all.add(b.defaultBlockState())); JsonArray names = new JsonArray(); var facing = net.minecraft.world.level.block.state.properties.BlockStateProperties.HORIZONTAL_FACING;
        for (Block b : PalaceBlocks.ALL.values()) { BlockState s = b.defaultBlockState().setValue(facing, Direction.SOUTH); if (PalaceBlocks.info(b).is("door") && !PalaceBlocks.info(b).name().contains("leaf")) s = s.setValue(empires.lostworld.palace.PalaceBlock.OPEN, false); all.add(s); }
        for (int g = 0; g * 16 < all.size(); g++) {
            List<BlockState> part = all.subList(g * 16, Math.min(all.size(), g * 16 + 16)); int n = g; JsonArray row = new JsonArray(); part.forEach(s -> row.add(net.minecraft.core.registries.BuiltInRegistries.BLOCK.getKey(s.getBlock()).getPath())); names.add(row);
            qa.step(30, () -> { for (int i = 0; i < 16; i++) { BlockPos p = new BlockPos(x0 + 28 + i % 8 * 3, 65, z0 + 130 + i / 8 * 4); BlockState s = i < part.size() ? part.get(i) : Blocks.AIR.defaultBlockState(); mc.level.setBlock(p, s, 19); mc.level.setBlock(p.south(), s.getBlock() instanceof net.minecraft.world.level.block.BedBlock ? s.setValue(facing, Direction.NORTH) : Blocks.AIR.defaultBlockState(), 19); if (s.getBlock() instanceof net.minecraft.world.level.block.BedBlock) mc.level.setBlock(p, s.setValue(facing, Direction.NORTH).setValue(net.minecraft.world.level.block.BedBlock.PART, net.minecraft.world.level.block.state.properties.BedPart.HEAD), 19); } look(39, 6.2, 142.5, 39, 0.6, 132); });
            qa.until(1200, () -> mc.levelRenderer.hasRenderedAllSections()); qa.step(10, () -> {}); qa.step(0, () -> qa.shot("14_blocks_" + (n + 1)));
        }
        qa.step(20, () -> { for (BlockPos p : BlockPos.betweenClosed(x0 + 27, 65, z0 + 129, x0 + 52, 65, z0 + 136)) mc.level.setBlock(p.immutable(), Blocks.AIR.defaultBlockState(), 19); JsonArray copy = names; qa.report.add("custom_blocks_shown", copy); });
    }

    private void open() { qa.step(0, () -> mc.createWorldOpenFlows().openWorld(folder, () -> { throw new IllegalStateException("world did not open"); })); qa.enter(); }

    /** Stops the whole process in the middle of the work, without saving, as a power cut would. */
    void crash() {
        create(); survey(); qa.step(0, () -> { try { Files.writeString(qa.out.resolve("before.txt"), before); } catch (IOException e) { throw new IllegalStateException(e); } }); begin(); qa.until(200, () -> begun());
        if (order != null) {                                                                   // first an orderly stop: pause, close the world, open it again, go on
            int[] n = {0}; qa.until(6000, () -> project().percent() >= 25); qa.step(5, () -> type("empires construct pause " + project().id)); qa.step(0, () -> { need(project().state == Project.State.PAUSED && !manager().busy(), "not paused: " + project().state); n[0] = project().done.size(); qa.shot("79_paused"); }); leave(); open();
            qa.step(40, () -> look(100, 42, 122, 39, 2, 50)); qa.step(0, () -> { Project p = project(); need(p.state == Project.State.PAUSED && p.done.size() == n[0], "progress lost: " + p.state + " " + p.done.size() + " of " + n[0]); System.out.println("QA_PAUSED " + p.percent() + " percent, " + n[0] + " units kept after closing and opening the world"); type("empires construct resume " + p.id); });
        }
        qa.until(6000, () -> project().percent() >= 60 && project().state == Project.State.BUILDING);
        qa.step(0, () -> { System.out.println("QA_CRASH at " + project().percent() + " percent, " + project().done.size() + " units"); System.out.flush(); Runtime.getRuntime().halt(137); });
    }

    void recover() {
        open(); qa.step(60, () -> look(100, 42, 122, 39, 2, 50));
        qa.step(0, () -> { Project p = project(); JsonObject o = new JsonObject(); o.addProperty("state", p.state.name()); o.addProperty("note", p.note); o.addProperty("units_in_journal", p.done.size()); o.addProperty("units", p.blueprint.units.size()); qa.report.add("found_after_crash", o); need(p.state == Project.State.PAUSED && p.note.contains("interrupted"), p.state + " " + p.note); qa.shot("80_after_crash"); type("empires construct resume " + p.id); });
        qa.until(12000, () -> !manager().busy());
        qa.step(60, () -> { Project p = project(); JsonObject o = p.report(); o.addProperty("same_as_blueprint", p.worldDigest().equals(blueprint().sha256)); qa.report.add("resumed", o); need(p.state == Project.State.COMPLETE, p.state + " " + p.note); }); qa.step(0, () -> qa.shot("81_completed_after_crash"));
        qa.step(0, () -> type("empires construct rollback " + project().id + " " + manager().rollbackCode(project()))); qa.until(12000, () -> !manager().busy());
        qa.step(0, () -> { try { boolean same = digest().equals(Files.readString(qa.out.resolveSibling("crash1").resolve("before.txt"))); qa.report.addProperty("site_exactly_as_before_the_crash", same); need(same, "rollback after the crash left a difference"); } catch (IOException e) { throw new IllegalStateException(e); } });
    }
}
