package empires.lostworld.qa;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import empires.lostworld.construction.Blueprint;
import empires.lostworld.construction.ConstructionManager;
import empires.lostworld.construction.Survey;
import java.io.IOException;
import java.lang.reflect.Field;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.Map;
import java.util.Objects;
import java.util.TreeMap;
import java.util.TreeSet;
import net.minecraft.client.Minecraft;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.BlockTags;
import net.minecraft.tags.FluidTags;
import net.minecraft.world.Difficulty;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.GameRules;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.LevelSettings;
import net.minecraft.world.level.WorldDataConfiguration;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.LiquidBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.chunk.LevelChunk;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.level.levelgen.WorldOptions;
import net.minecraft.world.level.levelgen.presets.WorldPresets;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

/**
 * Looks at a building site and changes nothing: measures the ground, asks the tool for its survey and takes pictures with the preview and with markers that exist only on this screen.
 * The world is a copy of an existing one, or a new one ("flat", "normal"). The blocks of the server are counted before and after.
 */
final class QaSite {
    private static final int W = 79, D = 95, COURT = 64, AROUND = 32;
    private final QaClient qa;
    private final QaConstruction site;
    private final Minecraft mc = Minecraft.getInstance();
    private final JsonObject order;
    private final int x0, z0;
    private final String world;
    private long before;
    private int projects;

    QaSite(QaClient qa) {
        this.qa = qa; site = new QaConstruction(qa);
        try { order = JsonParser.parseString(Files.readString(Path.of(System.getProperty("empires.qa.site")))).getAsJsonObject(); } catch (IOException e) { throw new IllegalStateException(e); }
        x0 = order.get("x").getAsInt(); z0 = order.get("z").getAsInt(); world = order.get("world").getAsString();
    }

    private void look(double x, double y, double z, double tx, double ty, double tz) { qa.camera(new Vec3(x0 + x, y, z0 + z), new Vec3(x0 + tx, ty, z0 + tz)); }
    private void picture(String name, double... c) { qa.step(50, () -> look(c[0], c[1], c[2], c[3], c[4], c[5])); qa.until(4800, () -> loaded(x0 + c[0], z0 + c[2])); qa.until(2400, () -> mc.levelRenderer.hasRenderedAllSections()); qa.step(10, () -> {}); qa.step(0, () -> qa.shot(name)); }

    private void open() {
        if (world.equals("flat")) { site.create(); return; }
        if (world.equals("normal")) qa.step(0, () -> mc.createWorldOpenFlows().createFreshLevel("empires_site_normal", new LevelSettings("empires_site_normal", GameType.CREATIVE, false, Difficulty.PEACEFUL, true, new GameRules(), WorldDataConfiguration.DEFAULT), new WorldOptions(order.has("seed") ? order.get("seed").getAsLong() : 1, true, false), r -> r.registryOrThrow(Registries.WORLD_PRESET).getHolderOrThrow(WorldPresets.NORMAL).value().createWorldDimensions(), mc.screen));
        else qa.step(0, () -> mc.createWorldOpenFlows().openWorld(world, () -> { throw new IllegalStateException("world did not open"); }));
        qa.enter(); qa.step(20, () -> { mc.options.enableVsync().set(false); mc.options.framerateLimit().set(260); });
    }

    void survey() {
        open();
        qa.step(20, () -> { mc.options.fov().set(70); look(39.5, 140, 47.5, 39.5, 64, 47.4); });
        qa.step(200, () -> site.server(() -> { for (int cx = x0 - 64 >> 4; cx <= x0 + W + 64 >> 4; cx++) for (int cz = z0 - 64 >> 4; cz <= z0 + D + 64 >> 4; cz++) qa.level().getChunk(cx, cz); }));
        area();
        qa.step(10, () -> qa.command("tick freeze"));                                      // no water flows and no grass grows while the blocks are compared
        qa.step(0, () -> site.server(() -> { qa.report.add("ground", ground(qa.level())); before = count(qa.level()); }));
        qa.step(0, () -> site.type("empires construct preview jingren_gong " + x0 + " " + COURT + " " + z0)); qa.until(2400, () -> !site.manager().busy()); qa.step(20, () -> {});
        qa.step(0, () -> {
            Survey v = found(); JsonObject o = new JsonObject(); o.addProperty("already_right", v.same); o.addProperty("free", v.free); o.addProperty("natural_ground", v.ground); o.addProperty("ground_to_cut", v.cut); o.addProperty("conflicts", v.conflicts); JsonArray a = new JsonArray(); v.examples.forEach(a::add); o.add("examples", a);
            o.addProperty("columns_too_low_or_wet", v.low); o.addProperty("columns_too_high", v.high); o.addProperty("columns_hollow", v.hollow); projects = site.manager().projects.size(); qa.report.add("tool_survey", o);
            String name = mc.getSingleplayerServer().getWorldData().getLevelName(); if (ConstructionManager.isProduction(name)) { site.type("empires construct testworld " + name); o.addProperty("declared_a_test_world", site.manager().isTestWorld() ? "ACCEPTED" : "refused, this is the production world"); site.need(!site.manager().isTestWorld(), "the production world became a test world"); } if (site.manager().isTestWorld()) { o.addProperty("start", "not tried, building is allowed in this world"); return; }
            site.type("empires construct start " + v.code); boolean refused = !site.manager().busy() && site.manager().projects.size() == projects; o.addProperty("start", refused ? "refused, this is not a test world" : "NOT REFUSED"); site.need(refused, "the tool did not refuse to build");
        });
        qa.until(4800, () -> loaded(x0 + 39, z0 + 47)); qa.step(20, this::markers);
        picture("01_from_above", 39.5, 176, 47.6, 39.5, 64, 47.5); picture("02_from_the_southeast", 128, 122, 158, 38, 64, 44); picture("03_from_the_northwest", -30, 118, -34, 40, 64, 46);
        picture("04_in_front_of_the_gate", -3, 66.6, 98, 60, 66.4, 97.6); picture("05_gate_from_the_south_lane", 39.5, 66.6, 99.6, 39.5, 69.5, 90); picture("06_north_lane_with_shared_cells", 58, 68, 5.6, 36, 65, 3.6); picture("07_east_lane", 82, 66.6, 98, 81.5, 66.5, 20); picture("08_west_street", -5, 66.6, 98, -5, 66.5, 10); picture("09_ground_level_from_the_east", 126, 70, 47, 60, 70, 47);
        overview();
        qa.step(20, () -> site.type("empires construct hide"));
        qa.step(0, () -> site.server(() -> { long after = count(qa.level()); JsonObject o = new JsonObject(); o.addProperty("blocks_on_the_server_unchanged", after == before); o.addProperty("projects_started", site.manager().projects.size() - projects); qa.report.add("nothing_built", o); site.need(after == before, "blocks changed on the server"); }));
    }

    // ------------------------------------------------------------ a large area, chunk by chunk
    private final JsonObject wide = new JsonObject(), kinds = new JsonObject();
    private int chunks, odd, low = 999, high = -999, fluids, alive;
    private final TreeSet<String> strange = new TreeSet<>(), built = new TreeSet<>(), climates = new TreeSet<>();

    /** Counts every block of every chunk of the area against the layers of the world, and looks for water, structures and creatures. Nothing is written. */
    private void area() {
        if (!order.has("area")) return; JsonArray a = order.getAsJsonArray("area"); int cx0 = a.get(0).getAsInt() >> 4, cz0 = a.get(1).getAsInt() >> 4, cx1 = a.get(2).getAsInt() - 1 >> 4, cz1 = a.get(3).getAsInt() - 1 >> 4;
        Map<String, Integer> want = new TreeMap<>(); order.getAsJsonObject("layers").entrySet().forEach(e -> want.put(e.getKey(), e.getValue().getAsInt() * 256)); Map<String, Long> total = new TreeMap<>();
        for (int row = cz0; row <= cz1; row++) { int cz = row; qa.step(1, () -> site.server(() -> { for (int cx = cx0; cx <= cx1; cx++) chunk(qa.level(), cx, cz, want, total); })); }
        qa.step(0, () -> {
            total.forEach(kinds::addProperty); wide.addProperty("chunks", chunks); wide.addProperty("columns", chunks * 256); wide.addProperty("lowest_surface", low); wide.addProperty("highest_surface", high); wide.addProperty("chunks_that_differ_from_the_layers", odd); wide.addProperty("fluid_blocks", fluids); wide.addProperty("creatures", alive); wide.add("blocks", kinds); wide.add("other_blocks", list(strange)); wide.add("structures", list(built)); wide.add("biomes", list(climates)); qa.report.add("area", wide);
        });
    }

    private void chunk(ServerLevel l, int cx, int cz, Map<String, Integer> want, Map<String, Long> total) {
        LevelChunk c = l.getChunk(cx, cz); Map<String, Integer> have = new TreeMap<>(); chunks++;
        for (var s : c.getSections()) if (!s.hasOnlyAir()) s.getStates().count((b, n) -> { if (b.isAir()) return; have.merge(BuiltInRegistries.BLOCK.getKey(b.getBlock()).toString(), n, Integer::sum); if (!b.getFluidState().isEmpty()) fluids += n; });
        have.forEach((k, n) -> { total.merge(k, (long) n, Long::sum); if (!want.containsKey(k)) strange.add(k); }); if (!have.equals(want)) odd++;
        for (int x = 0; x < 16; x++) for (int z = 0; z < 16; z++) { int y = c.getHeight(Heightmap.Types.WORLD_SURFACE, x, z); low = Math.min(low, y); high = Math.max(high, y); }
        var names = l.registryAccess().registryOrThrow(Registries.STRUCTURE); c.getAllStarts().forEach((s, i) -> { if (i.isValid()) built.add(String.valueOf(names.getKey(s))); }); l.getBiome(new BlockPos(cx * 16 + 8, COURT, cz * 16 + 8)).unwrapKey().ifPresent(k -> climates.add(k.location().toString()));
        alive += l.getEntities((Entity) null, new AABB(cx * 16, l.getMinBuildHeight(), cz * 16, cx * 16 + 16, l.getMaxBuildHeight(), cz * 16 + 16), e -> !(e instanceof Player)).size();
    }

    /** Pictures of further places, each with the lines of the plan near it: only on this screen. */
    private void overview() {
        if (!order.has("views")) return; qa.step(0, () -> mc.options.cloudStatus().set(net.minecraft.client.CloudStatus.OFF));
        for (JsonElement e : order.getAsJsonArray("views")) {
            JsonObject v = e.getAsJsonObject(); JsonArray p = v.getAsJsonArray("camera"); double[] q = new double[6]; for (int i = 0; i < 6; i++) q[i] = p.get(i).getAsDouble();
            qa.step(60, () -> qa.camera(new Vec3(q[0], q[1], q[2]), new Vec3(q[3], q[4], q[5]))); qa.until(4800, () -> loaded(q[0], q[2])); qa.step(30, () -> lines(q[0], q[2])); qa.until(2400, () -> mc.levelRenderer.hasRenderedAllSections()); qa.step(20, () -> {}); qa.step(0, () -> qa.shot(v.get("name").getAsString()));
        }
    }

    /** Every chunk that the player can see from here has arrived. */
    private boolean loaded(double x, double z) {
        int r = mc.options.renderDistance().get() - 2, cx = (int) Math.floor(x) >> 4, cz = (int) Math.floor(z) >> 4; for (int a = -r; a <= r; a++) for (int b = -r; b <= r; b++) if (a * a + b * b <= r * r && mc.level.getChunkSource().getChunk(cx + a, cz + b, net.minecraft.world.level.chunk.status.ChunkStatus.FULL, false) == null) return false; return true;
    }

    private void lines(double x, double z) {
        JsonObject m; try { m = JsonParser.parseString(Files.readString(Path.of(order.get("lines").getAsString()))).getAsJsonObject(); } catch (IOException e) { throw new IllegalStateException(e); }
        var l = Objects.requireNonNull(mc.level); Map<String, BlockState> colour = Map.of("wall", Blocks.RED_CONCRETE.defaultBlockState(), "moat", Blocks.LIGHT_BLUE_CONCRETE.defaultBlockState(), "roof", Blocks.ORANGE_CONCRETE.defaultBlockState(), "axis", Blocks.MAGENTA_CONCRETE.defaultBlockState(), "hill", Blocks.LIME_CONCRETE.defaultBlockState());
        colour.forEach((k, s) -> { for (JsonElement e : m.getAsJsonArray(k)) { int a = e.getAsJsonArray().get(0).getAsInt(), b = e.getAsJsonArray().get(1).getAsInt(); if (Math.abs(a - x) < 330 && Math.abs(b - z) < 330) l.setBlock(new BlockPos(a, COURT, b), s, 19); } });
    }

    private Survey found() { try { Field f = ConstructionManager.class.getDeclaredField("surveys"); f.setAccessible(true); return (Survey) ((Map<?, ?>) f.get(site.manager())).values().iterator().next(); } catch (ReflectiveOperationException e) { throw new IllegalStateException(e); } }

    /** Fingerprint of every block on the site and 32 blocks around it, on the server. */
    private long count(ServerLevel l) {
        long h = 1; BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos();
        for (int x = x0 - AROUND; x < x0 + W + AROUND; x++) for (int z = z0 - AROUND; z < z0 + D + AROUND; z++) { LevelChunk c = l.getChunk(x >> 4, z >> 4); for (int y = l.getMinBuildHeight(); y < 160; y++) h = h * 31 + net.minecraft.world.level.block.Block.getId(c.getBlockState(p.set(x, y, z))); }
        return h;
    }

    private static boolean plant(BlockState s) { return s.is(BlockTags.LOGS) || s.is(BlockTags.LEAVES) || s.is(BlockTags.FLOWERS) || s.is(BlockTags.SAPLINGS) || s.canBeReplaced() && s.getFluidState().isEmpty() || s.is(Blocks.SUGAR_CANE) || s.is(Blocks.CACTUS) || s.is(Blocks.PUMPKIN) || s.is(Blocks.MELON) || s.is(Blocks.BEE_NEST) || s.is(Blocks.BROWN_MUSHROOM) || s.is(Blocks.RED_MUSHROOM) || s.is(Blocks.LILY_PAD) || s.is(Blocks.KELP) || s.is(Blocks.KELP_PLANT) || s.is(Blocks.SEAGRASS) || s.is(Blocks.TALL_SEAGRASS) || s.is(BlockTags.CORALS); }
    private static boolean earth(BlockState s) { return s.is(BlockTags.DIRT) || s.is(BlockTags.BASE_STONE_OVERWORLD) || s.is(BlockTags.SAND) || s.is(Blocks.GRAVEL) || s.is(Blocks.CLAY) || s.is(Blocks.SANDSTONE) || s.is(Blocks.RED_SANDSTONE) || s.is(BlockTags.TERRACOTTA) || s.is(Blocks.SNOW_BLOCK) || s.is(Blocks.CALCITE) || s.is(Blocks.BEDROCK) || BuiltInRegistries.BLOCK.getKey(s.getBlock()).getPath().endsWith("_ore"); }

    /** Height of the ground, water, caves and everything that nature did not put there. */
    private JsonObject ground(ServerLevel l) {
        JsonObject o = new JsonObject(); int[] h = new int[W * D]; int i = 0, water = 0, trees = 0, caves = 0; long fill = 0, cut = 0; Map<String, Integer> top = new TreeMap<>(), odd = new TreeMap<>(); JsonArray where = new JsonArray(); BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos(); int lowAll = 999, highAll = -999;
        for (int x = x0 - AROUND; x < x0 + W + AROUND; x++) for (int z = z0 - AROUND; z < z0 + D + AROUND; z++) {
            boolean inside = x >= x0 && x < x0 + W && z >= z0 && z < z0 + D, wet = false; int y = l.getHeight(Heightmap.Types.WORLD_SURFACE, x, z) - 1; boolean tree = false;
            while (y > l.getMinBuildHeight() && !earth(l.getBlockState(p.set(x, y, z)))) { BlockState s = l.getBlockState(p); if (s.getFluidState().is(FluidTags.WATER)) wet = true; if (s.is(BlockTags.LOGS)) tree = true; if (!s.isAir() && !plant(s) && !(s.getBlock() instanceof LiquidBlock)) { odd.merge(BuiltInRegistries.BLOCK.getKey(s.getBlock()).toString(), 1, Integer::sum); if (where.size() < 12) where.add(p.toShortString() + " " + BuiltInRegistries.BLOCK.getKey(s.getBlock())); } y--; }
            lowAll = Math.min(lowAll, y); highAll = Math.max(highAll, y); if (!inside) continue;
            h[i++] = y; if (wet) water++; if (tree) trees++; fill += Math.max(0, COURT - y); cut += Math.max(0, y - COURT); top.merge(BuiltInRegistries.BLOCK.getKey(l.getBlockState(p.set(x, y, z)).getBlock()).toString(), 1, Integer::sum);
            for (int d = 57; d < Math.min(y, 64); d++) if (l.getBlockState(p.set(x, d, z)).isAir()) caves++;
        }
        Arrays.sort(h); o.addProperty("columns", h.length); o.addProperty("lowest", h[0]); o.addProperty("median", h[h.length / 2]); o.addProperty("highest", h[h.length - 1]); o.addProperty("columns_at_y64", Arrays.stream(h).filter(y -> y == COURT).count()); o.addProperty("relief_with_32_blocks_around", highAll - lowAll); o.addProperty("water_columns", water); o.addProperty("tree_columns", trees); o.addProperty("cave_cells_y57_to_63", caves); o.addProperty("fill_to_y64", fill); o.addProperty("cut_to_y64", cut);
        o.add("top_blocks", json(top)); o.add("placed_by_people_or_structures", json(odd)); o.add("examples", where);
        TreeSet<String> structures = new TreeSet<>(), biomes = new TreeSet<>(); var names = l.registryAccess().registryOrThrow(Registries.STRUCTURE);
        for (int cx = x0 - AROUND >> 4; cx <= x0 + W + AROUND >> 4; cx++) for (int cz = z0 - AROUND >> 4; cz <= z0 + D + AROUND >> 4; cz++) l.getChunk(cx, cz).getAllReferences().forEach((s, r) -> { if (!r.isEmpty()) structures.add(String.valueOf(names.getKey(s))); });
        for (int x = 0; x < W; x += 16) for (int z = 0; z < D; z += 16) l.getBiome(p.set(x0 + x, COURT, z0 + z)).unwrapKey().ifPresent(k -> biomes.add(k.location().toString()));
        o.add("structures", list(structures)); o.add("biomes", list(biomes)); Map<String, Integer> alive = new TreeMap<>(); for (Entity e : l.getEntities((Entity) null, new AABB(x0, 0, z0, x0 + W, 200, z0 + D), e -> !(e instanceof Player))) alive.merge(BuiltInRegistries.ENTITY_TYPE.getKey(e.getType()).toString(), 1, Integer::sum); o.add("entities", json(alive)); return o;
    }

    private static JsonObject json(Map<String, Integer> m) { JsonObject o = new JsonObject(); m.entrySet().stream().sorted((a, b) -> b.getValue() - a.getValue()).limit(12).forEach(e -> o.addProperty(e.getKey(), e.getValue())); return o; }
    private static JsonArray list(TreeSet<String> s) { JsonArray a = new JsonArray(); s.forEach(a::add); return a; }

    /** Neighbours of the plan, drawn on this screen only: the server never hears of them. */
    private void markers() {
        if (!order.has("overlay")) return; JsonObject m; try { m = JsonParser.parseString(Files.readString(Path.of(order.get("overlay").getAsString()))).getAsJsonObject(); } catch (IOException e) { throw new IllegalStateException(e); }
        paint(m, "neighbour", 0, 0, Blocks.GRAY_CONCRETE.defaultBlockState()); paint(m, "rim", 0, 0, Blocks.GRAY_CONCRETE.defaultBlockState()); paint(m, "rim", 1, 3, Blocks.LIGHT_GRAY_STAINED_GLASS.defaultBlockState()); paint(m, "edge", 0, 0, Blocks.YELLOW_CONCRETE.defaultBlockState()); paint(m, "axis", 0, 0, Blocks.MAGENTA_CONCRETE.defaultBlockState()); paint(m, "shared", 0, 0, Blocks.RED_CONCRETE.defaultBlockState()); paint(m, "shared", 1, 3, Blocks.RED_STAINED_GLASS.defaultBlockState());
    }

    private void paint(JsonObject m, String kind, int from, int to, BlockState s) {
        var l = Objects.requireNonNull(mc.level);
        for (JsonElement e : m.getAsJsonArray(kind)) { int x = x0 + e.getAsJsonArray().get(0).getAsInt(), z = z0 + e.getAsJsonArray().get(1).getAsInt(), y = world.equals("flat") ? COURT : Math.max(COURT, qa.level().getHeight(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, x, z) - 1); for (int d = from; d <= to; d++) l.setBlock(new BlockPos(x, y + d, z), s, 19); }
    }
}
