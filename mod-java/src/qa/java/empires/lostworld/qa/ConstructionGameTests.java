package empires.lostworld.qa;

import com.google.gson.GsonBuilder;
import com.google.gson.JsonObject;
import empires.lostworld.construction.Blueprint;
import empires.lostworld.construction.ConstructionManager;
import empires.lostworld.construction.Project;
import empires.lostworld.construction.Site;
import empires.lostworld.construction.Snapshot;
import empires.lostworld.construction.Survey;
import empires.lostworld.registry.GlazedRoofBlocks;
import empires.lostworld.palace.PalaceBlock;
import empires.lostworld.palace.PalaceBlocks;
import empires.lostworld.palace.PalaceUse;
import java.io.IOException;
import java.lang.reflect.Constructor;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import java.util.function.Predicate;
import net.fabricmc.fabric.api.gametest.v1.FabricGameTest;
import net.fabricmc.loader.api.FabricLoader;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.gametest.framework.GameTest;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.gametest.framework.GameTestSequence;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.BlockTags;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.Mirror;
import net.minecraft.world.level.block.Rotation;
import net.minecraft.world.level.block.StairBlock;
import net.minecraft.world.level.block.entity.ChestBlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.structure.BoundingBox;
import net.minecraft.world.phys.shapes.BooleanOp;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/** The placement tool on real server ticks, in the throw-away world of the game tests. Every test has its own piece of land and its own batch, because the tool does one job at a time. */
public class ConstructionGameTests implements FabricGameTest {
    private static final String NAME = "jingren_gong";
    /** Revision 2 of the blueprint, counted by its own tests. */
    private static final int BLOCKS = 40197, KINDS = 145;
    private static final Predicate<Blueprint.Unit> ALL = u -> true;
    private static final JsonObject FIGURES = new JsonObject();
    private static final List<String> SAID = new ArrayList<>();

    // ------------------------------------------------------------ helpers
    private static ConstructionManager manager() { ConstructionManager m = ConstructionManager.get(); m.budgetMillis = 400; return m; }
    private static void hear(Component c) { SAID.add(c.getString()); System.out.println("[construct] " + c.getString()); }
    private interface Try { void run() throws Exception; }
    private static void ok(Try t) { try { t.run(); } catch (ConstructionManager.Refusal e) { throw new IllegalStateException("refused: " + e.text.getString(), e); } catch (Exception e) { throw new IllegalStateException(e); } }
    private static String refused(Try t) { try { t.run(); return null; } catch (ConstructionManager.Refusal e) { return e.getMessage(); } catch (Exception e) { throw new IllegalStateException(e); } }
    private static Blueprint blueprint() { try { return manager().blueprint(NAME); } catch (ConstructionManager.Refusal e) { throw new IllegalStateException(e.text.getString(), e); } }
    private static void allow() { ok(() -> manager().allowTestWorld(level0().getServer().getWorldData().getLevelName())); }
    private static ServerLevel level0; private static ServerLevel level0() { return level0; }

    /** Flat ground whose top layer lies at y 64, as the blueprint expects. */
    private static Site land(GameTestHelper t, int n, Rotation r) {
        level0 = t.getLevel(); return land(new Site(2000 + n * 160, 64, 2000, r));
    }

    private static Site land(Site s) {
        BoundingBox b = s.box(blueprint()); BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos();
        for (int x = b.minX() - 2; x <= b.maxX() + 2; x++) for (int z = b.minZ() - 2; z <= b.maxZ() + 2; z++) for (int y = 55; y <= 64; y++) level0.setBlock(p.set(x, y, z), (y == 64 ? Blocks.GRASS_BLOCK : y > 60 ? Blocks.DIRT : Blocks.STONE).defaultBlockState(), 2 | 16);
        return s;
    }

    private static String digest(Site s) { Snapshot q = new Snapshot(s.box(blueprint())); q.readFrom(level0, Long.MAX_VALUE); return q.digest(); }
    private static Project project(Site s) { return manager().projects.values().stream().filter(p -> p.site.equals(s)).reduce((a, b) -> b).orElseThrow(); }
    private static void idle(GameTestHelper t) { t.assertFalse(manager().busy(), "still working"); }

    /** Survey, then start with the code of the survey. */
    private static GameTestSequence start(GameTestHelper t, GameTestSequence q, Site s, boolean replace, String what, Predicate<Blueprint.Unit> which) {
        Survey[] v = {null};
        return q.thenExecute(() -> ok(() -> manager().survey(level0, blueprint(), s, ConstructionGameTests::hear, r -> v[0] = r))).thenWaitUntil(() -> { idle(t); t.assertTrue(v[0] != null, "no survey"); })
                .thenExecute(() -> ok(() -> manager().start(level0, v[0].code, replace, what, which, ConstructionGameTests::hear))).thenWaitUntil(() -> idle(t));
    }

    private static GameTestSequence rollback(GameTestHelper t, GameTestSequence q, Site s, boolean force) { return q.thenExecute(() -> ok(() -> manager().rollback(project(s), manager().rollbackCode(project(s)), force, ConstructionGameTests::hear))).thenWaitUntil(() -> idle(t)); }
    private static void complete(GameTestHelper t, Site s) { Project p = project(s); t.assertTrue(p.state == Project.State.COMPLETE, "state " + p.state + ": " + p.note); t.assertTrue(p.worldDigest().equals(blueprint().sha256), "the world differs from the blueprint"); }
    private static void note(String key, Project p) {
        FIGURES.add(key, p.report()); String f = System.getProperty("empires.qa.construction"); if (f == null) return;
        try { Files.writeString(Path.of(f), new GsonBuilder().setPrettyPrinting().disableHtmlEscaping().create().toJson(FIGURES) + "\n"); } catch (IOException e) { throw new IllegalStateException(e); }
    }

    /** Throws the manager away without telling it, as a crash does, and lets a new one read the files. */
    private static void crash() {
        ok(() -> {
            Constructor<ConstructionManager> c = ConstructionManager.class.getDeclaredConstructor(net.minecraft.server.MinecraftServer.class); c.setAccessible(true); ConstructionManager m = c.newInstance(level0.getServer());
            Method open = ConstructionManager.class.getDeclaredMethod("open"); open.setAccessible(true); open.invoke(m); Field f = ConstructionManager.class.getDeclaredField("current"); f.setAccessible(true); f.set(null, m);
        });
    }

    // ------------------------------------------------------------ reading
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct00", timeoutTicks = 400)
    public void approvedBlueprintIsReadCompletely(GameTestHelper t) {
        Blueprint b = blueprint(); Set<String> who = new HashSet<>(), roofed = new HashSet<>(); b.anchors.forEach(a -> who.add(a.character()));
        for (Blueprint.Unit u : b.units) for (BlockState s : u.states()) if (s.is(GlazedRoofBlocks.all().get(3)) && !u.part().equals("well")) roofed.add(u.part());
        t.assertTrue(b.blocks == BLOCKS && b.structureFiles == 36, b.blocks + " blocks in " + b.structureFiles + " files");
        t.assertTrue(b.rooms.size() == 17 && b.anchors.size() == 17 && b.routes.size() == 10 && who.size() == 8, "rooms " + b.rooms.size() + ", places " + b.anchors.size() + ", routes " + b.routes.size() + ", characters " + who.size());
        t.assertTrue(roofed.size() == 13, "roofed buildings: " + roofed); t.assertTrue(b.materials.size() == KINDS && b.materials.values().stream().mapToInt(i -> i).sum() == BLOCKS, "materials " + b.materials.size());
        t.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "construct01", timeoutTicks = 1200)
    public void damagedBlueprintsAreRefused(GameTestHelper t) {
        ok(() -> {
            Path from = FabricLoader.getInstance().getModContainer("empires").orElseThrow().findPath("data/empires/construction/" + NAME).orElseThrow(), tmp = Files.createTempDirectory("blueprint");
            Files.createDirectories(tmp.resolve("nbt")); try (var w = Files.walk(from)) { for (Path p : w.filter(Files::isRegularFile).toList()) Files.write(tmp.resolve(from.relativize(p).toString()), Files.readAllBytes(p)); }
            Blueprint.load(NAME, tmp);
            Path v = tmp.resolve(NAME + ".voxels.json"), m = tmp.resolve("MATERIALS.csv"), n; try (var l = Files.list(tmp.resolve("nbt"))) { n = l.sorted().skip(7).findFirst().orElseThrow(); }
            byte[] v0 = Files.readAllBytes(v), m0 = Files.readAllBytes(m), n0 = Files.readAllBytes(n); String text = new String(v0, java.nio.charset.StandardCharsets.UTF_8);
            String[][] cases = {{"unknown block", text.replace("minecraft:spruce_planks\"", "minecraft:spruce_plank\"")}, {"unknown block", text.replaceFirst("facing=north,half=bottom,shape=straight", "facing=up,half=bottom,shape=straight")}, {"cells differ", text.replaceFirst("\"64\": \\[\\[3,0,", "\"64\": [[3,1,")}, {"data version", text.replace("\"data_version\": 3955", "\"data_version\": 3337")}, {"cannot read", text.substring(0, text.length() / 2)}};
            for (String[] c : cases) { t.assertFalse(c[1].equals(text), "the test did not change the file: " + c[0]); Files.writeString(v, c[1]); why(t, tmp, c[0]); }
            Files.write(v, v0); byte[] cut = java.util.Arrays.copyOf(n0, n0.length / 2); Files.write(n, cut); why(t, tmp, "cannot be read"); Files.delete(n); why(t, tmp, "cannot be read"); Files.write(n, n0);
            Files.writeString(m, new String(m0, java.nio.charset.StandardCharsets.UTF_8).replaceFirst("stone_bricks,vanilla,", "stone_bricks,vanilla,1")); why(t, tmp, "material list"); Files.write(m, m0); Blueprint.load(NAME, tmp);
        });
        t.succeed();
    }

    private static void why(GameTestHelper t, Path dir, String expected) { try { Blueprint.load(NAME, dir); t.fail("accepted although damaged: " + expected); } catch (Blueprint.Refused e) { t.assertTrue(e.getMessage().contains(expected) || e.problems.toString().contains(expected), "expected '" + expected + "', got " + e.getMessage()); } }

    // ------------------------------------------------------------ roof tiles
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct02")
    public void roofTilesTurnMirrorAndDrop(GameTestHelper t) {
        level0 = t.getLevel(); int states = 0; BlockPos at = t.absolutePos(new BlockPos(3, 3, 3));
        for (Block b : GlazedRoofBlocks.all()) for (BlockState s : b.getStateDefinition().getPossibleStates()) {
            states++; BlockState q = s; for (int i = 0; i < 4; i++) q = q.rotate(Rotation.CLOCKWISE_90); t.assertTrue(q == s, "four quarter turns change " + s);
            t.assertTrue(s.rotate(Rotation.CLOCKWISE_90).rotate(Rotation.CLOCKWISE_90) == s.rotate(Rotation.CLOCKWISE_180) && s.rotate(Rotation.CLOCKWISE_90).rotate(Rotation.COUNTERCLOCKWISE_90) == s, "turns do not add up on " + s);
            for (Mirror m : Mirror.values()) t.assertTrue(s.mirror(m).mirror(m) == s, "two mirrors change " + s);
            if (!(b instanceof StairBlock)) t.assertTrue(s.mirror(Mirror.LEFT_RIGHT).mirror(Mirror.FRONT_BACK) == s.rotate(Rotation.CLOCKWISE_180), "both mirrors are a half turn, not on " + s);
            t.assertFalse(Shapes.joinIsNotEmpty(turned(s), s.rotate(Rotation.CLOCKWISE_90).getShape(level0, at), BooleanOp.NOT_SAME), "the shape does not turn with " + s);
            t.assertFalse(s.isValidSpawn(level0, at, net.minecraft.world.entity.EntityType.ZOMBIE), "monsters can stand on " + s);
        }
        t.assertTrue(states == 192, "states " + states);
        for (Block b : GlazedRoofBlocks.all()) { t.assertTrue(b.defaultBlockState().is(BlockTags.MINEABLE_WITH_PICKAXE), "no tool for " + b); List<ItemStack> d = Block.getDrops(b.defaultBlockState(), level0, at, null, null, new ItemStack(Items.IRON_PICKAXE)); t.assertTrue(d.size() == 1 && d.getFirst().is(b.asItem()), "wrong drop from " + b); }
        t.succeed();
    }

    /** The shape of the block, turned by hand a quarter clockwise. */
    private static VoxelShape turned(BlockState s) { return s.getShape(level0, BlockPos.ZERO).toAabbs().stream().map(a -> Shapes.box(1 - a.maxZ, a.minY, a.minX, 1 - a.minZ, a.maxY, a.maxX)).reduce(Shapes.empty(), Shapes::or); }

    @GameTest(template = EMPTY_STRUCTURE, batch = "construct15")
    public void palaceBlocksTurnAndDrop(GameTestHelper t) {
        level0 = t.getLevel(); BlockPos at = t.absolutePos(new BlockPos(3, 3, 3)); t.assertTrue(PalaceBlocks.ALL.size() == 115, "blocks " + PalaceBlocks.ALL.size());
        for (Block b : PalaceBlocks.ALL.values()) {
            boolean full = PalaceBlocks.info(b).full();
            for (BlockState s : b.getStateDefinition().getPossibleStates()) {
                BlockState q = s.rotate(Rotation.CLOCKWISE_90); t.assertTrue(q != s && q.rotate(Rotation.COUNTERCLOCKWISE_90) == s && s.mirror(Mirror.LEFT_RIGHT).mirror(Mirror.LEFT_RIGHT) == s, "turns do not add up on " + s);
                t.assertFalse(Shapes.joinIsNotEmpty(turned(s), q.getShape(level0, at), BooleanOp.NOT_SAME), "the shape does not turn with " + s); t.assertTrue(full || !s.isValidSpawn(level0, at, net.minecraft.world.entity.EntityType.ZOMBIE), "monsters can stand on " + s);
            }
            List<ItemStack> d = Block.getDrops(PalaceBlocks.info(b).is("bed") ? b.defaultBlockState().setValue(net.minecraft.world.level.block.BedBlock.PART, net.minecraft.world.level.block.state.properties.BedPart.HEAD) : b.defaultBlockState(), level0, at, null); t.assertTrue(d.size() == 1 && d.getFirst().is(b.asItem()), "wrong drop from " + b);
        }
        t.succeed();
    }

    // ------------------------------------------------------------ safety
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct03", timeoutTicks = 4000)
    public void nothingIsBuiltWithoutPermission(GameTestHelper t) {
        Site s = land(t, 0, Rotation.NONE); String before = digest(s); Survey[] v = {null};
        ok(() -> { try { Files.deleteIfExists(level0.getServer().getWorldPath(net.minecraft.world.level.storage.LevelResource.ROOT).resolve("empires_construction/TEST_WORLD")); } catch (IOException e) { throw new IllegalStateException(e); } });
        t.startSequence().thenExecute(() -> ok(() -> manager().survey(level0, blueprint(), s, ConstructionGameTests::hear, r -> v[0] = r))).thenWaitUntil(() -> idle(t)).thenExecute(() -> {
            t.assertTrue(String.valueOf(refused(() -> manager().start(level0, v[0].code, false, "all", ALL, ConstructionGameTests::hear))).startsWith("not_test_world"), "built in a world that was never named");
            t.assertTrue(String.valueOf(refused(() -> manager().allowTestWorld("some other world"))).startsWith("wrong_world_name"), "wrong name accepted"); allow();
            t.assertTrue(String.valueOf(refused(() -> manager().start(level0, "12345678", false, "all", ALL, ConstructionGameTests::hear))).startsWith("unknown_code"), "invented code accepted");
            t.assertTrue(String.valueOf(refused(() -> manager().survey(level0, blueprint(), new Site(s.x(), 310, s.z(), Rotation.NONE), ConstructionGameTests::hear, r -> {}))).startsWith("outside_height"), "above the world accepted");
            level0.setBlock(new BlockPos(s.x() + 5, 65, s.z() + 5), Blocks.OAK_PLANKS.defaultBlockState(), 3);                     // the site changes after the survey
            ok(() -> manager().start(level0, v[0].code, false, "all", ALL, ConstructionGameTests::hear));
        }).thenWaitUntil(() -> idle(t)).thenExecute(() -> {
            t.assertTrue(manager().projects.values().stream().noneMatch(p -> p.site.equals(s)), "started on a changed site"); level0.removeBlock(new BlockPos(s.x() + 5, 65, s.z() + 5), false); t.assertTrue(digest(s).equals(before), "the site was touched");
        }).thenSucceed();
    }

    /** Things that stand in the way stop the start. With explicit consent they are replaced, and a rollback brings back even the contents of a chest. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct04", timeoutTicks = 8000)
    public void conflictsStopAndRollbackRestoresContents(GameTestHelper t) {
        Site s = land(t, 1, Rotation.NONE); allow(); BlockPos chest = new BlockPos(s.x() + 39, 65, s.z() + 48), sign = new BlockPos(s.x() + 30, 65, s.z() + 75);
        level0.setBlock(chest, Blocks.CHEST.defaultBlockState(), 3); ((ChestBlockEntity) level0.getBlockEntity(chest)).setItem(4, new ItemStack(Items.DIAMOND, 7)); level0.setBlock(chest.above(3), Blocks.BRICKS.defaultBlockState(), 3); level0.setBlock(sign, Blocks.OAK_SIGN.defaultBlockState(), 3);
        String before = digest(s); Survey[] v = {null};
        GameTestSequence q = t.startSequence().thenExecute(() -> ok(() -> manager().survey(level0, blueprint(), s, ConstructionGameTests::hear, r -> v[0] = r))).thenWaitUntil(() -> idle(t)).thenExecute(() -> {
            t.assertTrue(v[0].conflicts == 3, "conflicts " + v[0].conflicts + " " + v[0].examples); t.assertTrue(String.valueOf(refused(() -> manager().start(level0, v[0].code, false, "all", ALL, ConstructionGameTests::hear))).startsWith("conflicts"), "overwrote a chest without consent"); t.assertTrue(digest(s).equals(before), "touched");
        });
        q = start(t, q, s, true, "all", ALL).thenExecute(() -> { complete(t, s); t.assertTrue(level0.getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, net.minecraft.world.phys.AABB.of(s.box(blueprint()))).isEmpty(), "items were thrown on the ground"); });
        rollback(t, q, s, false).thenExecute(() -> { t.assertTrue(project(s).state == Project.State.ROLLED_BACK, project(s).note); t.assertTrue(((ChestBlockEntity) level0.getBlockEntity(chest)).getItem(4).getCount() == 7, "the chest is empty"); t.assertTrue(digest(s).equals(before), "the site is not as it was"); }).thenSucceed();
    }

    /** Ground that does not end at Y 64 is refused, also with consent to replace things; level ground is accepted. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct17", timeoutTicks = 6000)
    public void unsuitableGroundIsRefused(GameTestHelper t) {
        Site s = land(t, 13, Rotation.NONE); allow(); String before = digest(s); int x = s.x(), z = s.z(); BlockState air = Blocks.AIR.defaultBlockState(), dirt = Blocks.DIRT.defaultBlockState(), water = Blocks.WATER.defaultBlockState(); Survey[] v = {null};
        record Bad(String name, int[] box, BlockState with, int low, int high, int hollow) {}
        List<Bad> cases = List.of(new Bad("one missing block", new int[] {x + 40, 64, z + 40, x + 40, 64, z + 40}, air, 1, 0, 0), new Bad("a pit", new int[] {x + 10, 62, z + 10, x + 19, 64, z + 19}, air, 100, 0, 0), new Bad("a mound", new int[] {x + 50, 65, z + 60, x + 59, 66, z + 69}, dirt, 0, 100, 0),
                new Bad("a pond", new int[] {x + 20, 64, z + 70, x + 27, 64, z + 77}, water, 64, 0, 0), new Bad("a cave", new int[] {x + 30, 60, z + 30, x + 34, 62, z + 34}, air, 0, 0, 25), new Bad("a step along one side", new int[] {x + 70, 65, z, x + 78, 65, z + 94}, dirt, 0, 9 * 95, 0), new Bad("a ditch just outside", new int[] {x - 1, 64, z + 20, x - 1, 64, z + 29}, air, 10, 0, 0));
        GameTestSequence q = t.startSequence();
        for (Bad b : cases) {
            List<BlockPos> cells = new ArrayList<>(); BlockPos.betweenClosed(b.box[0], b.box[1], b.box[2], b.box[3], b.box[4], b.box[5]).forEach(p -> cells.add(p.immutable())); List<BlockState> was = new ArrayList<>();
            q = q.thenExecute(() -> { for (BlockPos p : cells) { was.add(level0.getBlockState(p)); level0.setBlock(p, b.with, 2 | 16); } v[0] = null; ok(() -> manager().survey(level0, blueprint(), s, ConstructionGameTests::hear, r -> v[0] = r)); }).thenWaitUntil(() -> { idle(t); t.assertTrue(v[0] != null, "no survey"); }).thenExecute(() -> {
                t.assertTrue(v[0].low == b.low && v[0].high == b.high && v[0].hollow == b.hollow, b.name + ": " + v[0].low + " low, " + v[0].high + " high, " + v[0].hollow + " hollow " + v[0].unevenAt);
                for (boolean replace : new boolean[] {false, true}) t.assertTrue(String.valueOf(refused(() -> manager().start(level0, v[0].code, replace, "all", ALL, ConstructionGameTests::hear))).startsWith("uneven"), "would build on " + b.name);
                for (int i = 0; i < cells.size(); i++) level0.setBlock(cells.get(i), was.get(i), 2 | 16);
            });
        }
        q.thenExecute(() -> { v[0] = null; ok(() -> manager().survey(level0, blueprint(), new Site(x, 63, z, Rotation.NONE), ConstructionGameTests::hear, r -> v[0] = r)); }).thenWaitUntil(() -> idle(t)).thenExecute(() -> { t.assertTrue(String.valueOf(refused(() -> manager().start(level0, v[0].code, true, "all", ALL, ConstructionGameTests::hear))).startsWith("court_height"), "would build with its court at Y 63"); v[0] = null; ok(() -> manager().survey(level0, blueprint(), s, ConstructionGameTests::hear, r -> v[0] = r)); })
                .thenWaitUntil(() -> idle(t)).thenExecute(() -> { t.assertTrue(v[0].even() && v[0].conflicts == 0, "level ground is refused: " + v[0].unevenAt); t.assertTrue(digest(s).equals(before) && manager().projects.values().stream().noneMatch(p -> p.site.equals(s)), "something was built"); }).thenSucceed();
    }

    /** The production world stays locked, however its name is written; other names are free. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct18")
    public void productionWorldIsLocked(GameTestHelper t) {
        for (String n : List.of("EMPIRES OF THE LOST WORLD", "empires of the lost world", "  Empires of the Lost World ")) t.assertTrue(ConstructionManager.isProduction(n), "not locked: " + n);
        for (String n : List.of("EMPIRES OF THE LOST WORLD - REHEARSAL COPY", "empires_construct_test", "world")) t.assertFalse(ConstructionManager.isProduction(n), "locked: " + n); t.succeed();
    }

    /** The permit of the owner fits one blueprint, at one place, in one folder. Whatever differs is named. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct19")
    public void permitCoversOneBuildingOnly(GameTestHelper t) {
        level0 = t.getLevel(); System.setProperty(empires.lostworld.construction.ProductionPermit.SESSION, "a run of the game"); Blueprint b = blueprint(); Site s = new Site(100, 64, 200, Rotation.NONE); String world = "EMPIRES OF THE LOST WORLD", folder = "f".repeat(64), d = "minecraft:overworld"; JsonObject good = new JsonObject();
        for (String[] q : new String[][] {{"schema", empires.lostworld.construction.ProductionPermit.SCHEMA}, {"world", world}, {"folder", folder}, {"blueprint", b.name}, {"blueprint_sha256", b.sha256}, {"dimension", d}, {"x", "100"}, {"court_y", "64"}, {"z", "200"}, {"rotation", "NONE"}, {"session", empires.lostworld.construction.ProductionPermit.session()}, {"approved_by", "owner"}, {"approved_on", "a day"}, {"owner_words", "yes"}, {"backup_sha256", "a"}}) good.addProperty(q[0], q[1]);
        t.assertTrue(empires.lostworld.construction.ProductionPermit.problems(good, world, folder, b, s, d).isEmpty(), "a good permit is refused"); int all = good.size();
        for (String k : List.copyOf(good.keySet())) for (String v : new String[] {null, ""}) { JsonObject bad = good.deepCopy(); bad.remove(k); if (v != null) bad.addProperty(k, v); t.assertTrue(empires.lostworld.construction.ProductionPermit.problems(bad, world, folder, b, s, d).equals(List.of(k)), "not noticed: " + k); }
        for (Site w : List.of(new Site(101, 64, 200, Rotation.NONE), new Site(100, 65, 200, Rotation.NONE), new Site(100, 64, 199, Rotation.NONE), new Site(100, 64, 200, Rotation.CLOCKWISE_90))) t.assertTrue(empires.lostworld.construction.ProductionPermit.problems(good, world, folder, b, w, d).size() == 1, "fits another place: " + w);
        t.assertTrue(empires.lostworld.construction.ProductionPermit.problems(new JsonObject(), world, folder, b, s, d).size() == all, "an empty permit"); t.assertTrue(empires.lostworld.construction.ProductionPermit.problems(good, world, folder, b, s, "minecraft:the_nether").equals(List.of("dimension")), "another dimension");
        System.setProperty(empires.lostworld.construction.ProductionPermit.SESSION, "the next run"); t.assertTrue(empires.lostworld.construction.ProductionPermit.problems(good, world, folder, b, s, d).equals(List.of("session")), "valid in the next run"); System.clearProperty(empires.lostworld.construction.ProductionPermit.SESSION); good.addProperty("session", ""); t.assertTrue(empires.lostworld.construction.ProductionPermit.problems(good, world, folder, b, s, d).equals(List.of("session")), "valid in a game that was started by hand"); t.succeed();
    }

    /** The world of these tests counts as the production world for a moment. */
    @SuppressWarnings("unchecked") private static void production(boolean on) { ok(() -> { Field f = ConstructionManager.class.getDeclaredField("PRODUCTION"); f.setAccessible(true); String n = level0.getServer().getWorldData().getLevelName().strip().toUpperCase(java.util.Locale.ROOT); if (on) ((Set<String>) f.get(null)).add(n); else ((Set<String>) f.get(null)).remove(n); }); }
    private static Path home() { return level0.getServer().getWorldPath(net.minecraft.world.level.storage.LevelResource.ROOT).resolve("empires_construction").normalize(); }

    private static String permit(Site s) {
        JsonObject o = new JsonObject(); ok(() -> { for (String[] q : new String[][] {{"schema", empires.lostworld.construction.ProductionPermit.SCHEMA}, {"purpose", "TEST"}, {"world", level0.getServer().getWorldData().getLevelName()}, {"folder", empires.lostworld.construction.ProductionPermit.folder(home().getParent())}, {"blueprint", NAME}, {"blueprint_sha256", blueprint().sha256}, {"dimension", level0.dimension().location().toString()}, {"x", "" + s.x()}, {"court_y", "64"}, {"z", "" + s.z()}, {"rotation", s.rotation().name()}, {"session", empires.lostworld.construction.ProductionPermit.session()}, {"approved_by", "a test"}, {"approved_on", "a day"}, {"owner_words", "yes"}, {"backup_sha256", "a"}}) o.addProperty(q[0], q[1]); }); return o.toString();
    }

    /** A permit opens the world for one piece of work in one run of the game. A crash, a restart and an old file leave it locked; only the way back stays open. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct20", timeoutTicks = 8000)
    public void permitDiesWithTheGame(GameTestHelper t) {
        Site s = land(t, 14, Rotation.NONE); allow(); String before = digest(s); Survey[] v = {null}; Path file = home().resolve(empires.lostworld.construction.ProductionPermit.FILE), used = home().resolve(empires.lostworld.construction.ProductionPermit.USED), stale = home().resolve(empires.lostworld.construction.ProductionPermit.STALE); String[] text = {null}; int[] done = {0};
        t.startSequence().thenExecute(() -> { production(true); System.setProperty(empires.lostworld.construction.ProductionPermit.SESSION, "first run"); ok(() -> manager().survey(level0, blueprint(), s, ConstructionGameTests::hear, r -> v[0] = r)); }).thenWaitUntil(() -> idle(t)).thenExecute(() -> {
            t.assertFalse(manager().isTestWorld(), "a production world counts as a test world"); t.assertTrue(String.valueOf(refused(() -> manager().start(level0, v[0].code, false, "all", ALL, ConstructionGameTests::hear))).startsWith("production_world"), "started without a permit");
            text[0] = permit(s); ok(() -> { Files.deleteIfExists(used); Files.deleteIfExists(stale); Files.writeString(file, text[0]); }); manager().budgetMillis = 5; ok(() -> { ConstructionManager m = ConstructionManager.get(); m.start(level0, v[0].code, false, "all", ALL, ConstructionGameTests::hear); m.budgetMillis = 5; });
            t.assertTrue(!Files.exists(file) && Files.exists(used), "the permit is still in the world while the work runs");
        }).thenWaitUntil(() -> { ConstructionManager.get().budgetMillis = 5; t.assertTrue(ConstructionManager.get().projects.values().stream().anyMatch(p -> p.site.equals(s) && p.done.size() > 60), "not begun"); }).thenExecute(() -> {
            ok(() -> ConstructionManager.get().pause(project(s))); ok(() -> ConstructionManager.get().run(project(s), "all", ALL, ConstructionGameTests::hear)); done[0] = project(s).done.size(); t.assertTrue(project(s).state == Project.State.BUILDING, "a pause within the same run cannot be ended");       // the same run of the game may go on
            ok(() -> Files.writeString(file, text[0])); System.setProperty(empires.lostworld.construction.ProductionPermit.SESSION, "second run"); crash();                                                                   // the process dies; somebody even left the permit in the folder
            Project p = project(s); t.assertTrue(p.state == Project.State.PAUSED && p.done.size() == done[0] && !ConstructionManager.get().busy(), "went on by itself: " + p.state); t.assertTrue(!Files.exists(file) && Files.exists(stale) && ConstructionManager.get().standing().equals("is_production_locked"), "the old permit still lies there");
            t.assertTrue(String.valueOf(refused(() -> manager().run(p, "all", ALL, ConstructionGameTests::hear))).startsWith("production_not_continued"), "continued after a restart"); ok(() -> Files.writeString(file, permit(s))); t.assertTrue(String.valueOf(refused(() -> manager().run(p, "all", ALL, ConstructionGameTests::hear))).startsWith("production_not_continued"), "continued with a new permit"); t.assertTrue(String.valueOf(refused(() -> manager().placeCharacters(p))).startsWith("production_not_continued"), "characters without a permit"); ok(() -> Files.delete(file));
            ok(() -> manager().rollback(p, manager().rollbackCode(p), false, ConstructionGameTests::hear));
        }).thenWaitUntil(() -> idle(t)).thenExecute(() -> {
            Project p = project(s); production(false); System.clearProperty(empires.lostworld.construction.ProductionPermit.SESSION); ok(() -> Files.deleteIfExists(stale)); t.assertTrue(p.state == Project.State.ROLLED_BACK && p.cellsCompared == p.blueprint.cells && p.cellsDifferent == 0 && digest(s).equals(before), "rollback: " + p.state + " " + p.note);
        }).thenSucceed();
    }

    /** Two buildings wall to wall. The second never covers the first, and neither its work, a crash nor its rollback changes the first. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct21", timeoutTicks = 12000)
    public void secondBuildingLeavesTheFirstAlone(GameTestHelper t) {
        level0 = t.getLevel(); Site a = land(new Site(2000, 64, 2600, Rotation.NONE)), b = land(new Site(2079, 64, 2600, Rotation.NONE)); allow(); String[] first = {null}, ground = {null}; Survey[] v = {null};
        GameTestSequence q = start(t, t.startSequence(), a, false, "all", ALL).thenExecute(() -> { complete(t, a); first[0] = digest(a); ground[0] = digest(b); });
        for (int[] at : new int[][] {{2078, 2600}, {2040, 2640}, {2000, 2600 - 91}}) q = q.thenExecute(() -> { v[0] = null; ok(() -> manager().survey(level0, blueprint(), new Site(at[0], 64, at[1], Rotation.NONE), ConstructionGameTests::hear, r -> v[0] = r)); }).thenWaitUntil(() -> { idle(t); t.assertTrue(v[0] != null, "no survey"); }).thenExecute(() -> {
            t.assertTrue(v[0].overlapping > 0, "the building at " + at[0] + " " + at[1] + " is not seen"); for (boolean replace : new boolean[] {false, true}) t.assertTrue(String.valueOf(refused(() -> manager().start(level0, v[0].code, replace, "all", ALL, ConstructionGameTests::hear))).startsWith("overlaps"), "would cover the first building at " + at[0] + " " + at[1]);
        });
        q = q.thenExecute(() -> { v[0] = null; ok(() -> manager().survey(level0, blueprint(), new Site(2000, 64, 2600 - 92, Rotation.NONE), ConstructionGameTests::hear, r -> v[0] = r)); }).thenWaitUntil(() -> { idle(t); t.assertTrue(v[0] != null, "no survey"); }).thenExecute(() -> { t.assertTrue(v[0].overlapping == 0, "the rows left to a neighbour count as used"); t.assertTrue(digest(a).equals(first[0]), "surveys changed the first building"); });
        q = start(t, q, b, false, "phase 1", u -> u.phase() <= 1).thenExecute(() -> { t.assertTrue(digest(a).equals(first[0]), "phase 1 changed the first building"); crash(); t.assertTrue(project(a).state == Project.State.COMPLETE && project(b).state == Project.State.PAUSED, "after the crash: " + project(a).state + " " + project(b).state); ok(() -> manager().run(project(b), "all", ALL, ConstructionGameTests::hear)); }).thenWaitUntil(() -> idle(t))
                .thenExecute(() -> { complete(t, b); complete(t, a); t.assertTrue(digest(a).equals(first[0]), "the second building changed the first"); });
        rollback(t, q, b, false).thenExecute(() -> { t.assertTrue(project(b).state == Project.State.ROLLED_BACK && project(b).cellsDifferent == 0 && digest(b).equals(ground[0]), "the ground of the second is not as it was"); complete(t, a); t.assertTrue(digest(a).equals(first[0]), "the rollback of the second changed the first"); }).thenSucceed();
    }

    // ------------------------------------------------------------ whole building, four directions
    private void turned(GameTestHelper t, int n, Rotation r) {
        Site s = land(t, n, r); allow(); String before = digest(s); Survey[] again = {null};
        GameTestSequence q = start(t, t.startSequence(), s, false, "all", ALL).thenExecute(() -> {
            complete(t, s); Project p = project(s); note("build_" + r.name().toLowerCase(), p); t.assertTrue(p.blocksPlaced > 39000 && p.blocksPlaced <= p.blueprint.cells, "placed " + p.blocksPlaced); settled(t, p);
            ok(() -> manager().survey(level0, blueprint(), s, ConstructionGameTests::hear, w -> again[0] = w));
        }).thenWaitUntil(() -> idle(t)).thenExecute(() -> {                                                                      // a second start is refused, a second run places nothing
            t.assertTrue(String.valueOf(refused(() -> manager().start(level0, again[0].code, true, "all", ALL, ConstructionGameTests::hear))).startsWith("already_exists"), "built twice"); project(s).blocksPlaced = 0;
        }).thenWaitUntil(() -> idle(t)).thenExecute(() -> ok(() -> manager().run(project(s), "all", ALL, ConstructionGameTests::hear))).thenWaitUntil(() -> idle(t)).thenExecute(() -> { complete(t, s); t.assertTrue(project(s).blocksPlaced == 0, "placed again: " + project(s).blocksPlaced); });
        rollback(t, q, s, false).thenExecute(() -> { note("rollback_" + r.name().toLowerCase(), project(s)); t.assertTrue(project(s).state == Project.State.ROLLED_BACK && digest(s).equals(before), "the site is not as it was"); }).thenSucceed();
    }

    /** The game itself would leave every block as it is: stair corners, hanging lanterns, petals and leaves. */
    private static void settled(GameTestHelper t, Project p) {
        BlockPos.MutableBlockPos q = new BlockPos.MutableBlockPos();
        for (Blueprint.Unit u : p.blueprint.units) for (int c : u.cells()) {
            BlockState s = level0.getBlockState(p.site.at(p.blueprint, c, q)); if (s.isAir()) continue; BlockPos at = q.immutable();
            t.assertTrue(s.canSurvive(level0, at), "would break off: " + s + " at " + at.toShortString());
            BlockState f = s; for (Direction d : Direction.values()) f = f.updateShape(d, level0.getBlockState(at.relative(d)), level0, at, at.relative(d)); t.assertTrue(f == s || s.is(BlockTags.LEAVES), "would change by itself: " + s + " to " + f + " at " + at.toShortString());
        }
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "construct05", timeoutTicks = 8000) public void buildsAsDrawn(GameTestHelper t) { turned(t, 2, Rotation.NONE); }
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct06", timeoutTicks = 8000) public void buildsTurned90(GameTestHelper t) { turned(t, 3, Rotation.CLOCKWISE_90); }
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct07", timeoutTicks = 8000) public void buildsTurned180(GameTestHelper t) { turned(t, 4, Rotation.CLOCKWISE_180); }
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct08", timeoutTicks = 8000) public void buildsTurned270(GameTestHelper t) { turned(t, 5, Rotation.COUNTERCLOCKWISE_90); }

    // ------------------------------------------------------------ parts, progress, crash
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct09", timeoutTicks = 8000)
    public void selectionsKeepTheOrderAndDoNotRepeat(GameTestHelper t) {
        Site s = land(t, 6, Rotation.NONE); allow(); String batch = blueprint().units.stream().filter(u -> u.part().equals("main")).findFirst().orElseThrow().batch(); int[] n = {0};
        GameTestSequence q = start(t, t.startSequence(), s, false, "phase 5", u -> u.phase() == 5).thenExecute(() -> { t.assertTrue(project(s).done.isEmpty(), "the roof was placed before the walls"); ok(() -> manager().run(project(s), "batch " + batch, u -> u.batch().equals(batch), ConstructionGameTests::hear)); })
                .thenWaitUntil(() -> idle(t)).thenExecute(() -> { Project p = project(s); n[0] = p.done.size(); t.assertTrue(p.state == Project.State.PAUSED && n[0] == blueprint().units.stream().filter(u -> u.batch().equals(batch)).count(), p.state + " with " + n[0]); ok(() -> manager().run(p, "phases 0 to 3", u -> u.phase() <= 3, ConstructionGameTests::hear)); })
                .thenWaitUntil(() -> idle(t)).thenExecute(() -> { Project p = project(s); t.assertTrue(p.done.size() > n[0] && p.state == Project.State.PAUSED, "no progress"); ok(() -> manager().run(p, "all", ALL, ConstructionGameTests::hear)); }).thenWaitUntil(() -> idle(t))
                .thenExecute(() -> { complete(t, s); Project p = project(s); t.assertTrue(p.blocksPlaced <= p.blueprint.cells, "cells were placed twice: " + p.blocksPlaced); });
        rollback(t, q, s, false).thenSucceed();
    }

    /** The manager disappears in the middle, the last journal line is torn, and the world has lost blocks that the journal calls finished. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct10", timeoutTicks = 8000)
    public void continuesAfterACrash(GameTestHelper t) {
        Site s = land(t, 7, Rotation.NONE); allow(); String before = digest(s); Survey[] v = {null}; int[] had = {0};
        GameTestSequence q = t.startSequence().thenExecute(() -> ok(() -> manager().survey(level0, blueprint(), s, ConstructionGameTests::hear, r -> v[0] = r))).thenWaitUntil(() -> idle(t)).thenExecute(() -> { ok(() -> manager().start(level0, v[0].code, false, "all", ALL, ConstructionGameTests::hear)); ConstructionManager.get().budgetMillis = 30; })
                .thenWaitUntil(() -> { ConstructionManager.get().budgetMillis = 30; t.assertTrue(manager30().projects.values().stream().anyMatch(p -> p.site.equals(s) && p.percent() >= 50), "not far enough"); }).thenExecute(() -> {
                    Project p = project30(s); t.assertTrue(p.state == Project.State.BUILDING && p.done.size() < p.blueprint.units.size(), "finished before the crash"); had[0] = p.done.size();
                    ok(() -> Files.writeString(p.dir.resolve("journal.log"), "1766570000000\tCOMM", StandardOpenOption.APPEND));
                    BlockPos.MutableBlockPos b = new BlockPos.MutableBlockPos(); Blueprint.Unit lost = p.blueprint.units.stream().filter(u -> u.phase() == 1 && p.done.contains(u.id())).findFirst().orElseThrow(); for (int c : lost.cells()) { p.site.at(p.blueprint, c, b); level0.setBlock(b, p.backup.at(b), 2 | 16); }
                    crash(); Project r = project(s); t.assertTrue(r != p && r.state == Project.State.PAUSED && r.done.size() == had[0], "read back " + r.state + " with " + r.done.size() + " of " + had[0]); t.assertTrue(r.note.contains("interrupted"), r.note);
                    t.assertTrue(String.valueOf(refused(() -> manager().start(level0, v[0].code, false, "all", ALL, ConstructionGameTests::hear))).startsWith("unknown_code"), "old code accepted"); ok(() -> manager().run(r, "all", ALL, ConstructionGameTests::hear));
                }).thenWaitUntil(() -> idle(t)).thenExecute(() -> { complete(t, s); t.assertTrue(project(s).redone >= 1, "the lost unit was not noticed"); note("after_crash", project(s)); });
        rollback(t, q, s, false).thenExecute(() -> t.assertTrue(digest(s).equals(before), "the site is not as it was")).thenSucceed();
    }

    private static ConstructionManager manager30() { return ConstructionManager.get(); }
    private static Project project30(Site s) { return ConstructionManager.get().projects.values().stream().filter(p -> p.site.equals(s)).findFirst().orElseThrow(); }

    @GameTest(template = EMPTY_STRUCTURE, batch = "construct11", timeoutTicks = 8000)
    public void playersWorkIsNotOverwritten(GameTestHelper t) {
        Site s = land(t, 8, Rotation.NONE); allow(); String before = digest(s); BlockPos mine = new BlockPos(s.x() + 39, 80, s.z() + 30), chest = mine.above();
        GameTestSequence q = start(t, t.startSequence(), s, false, "phases 0 to 4", u -> u.phase() <= 4).thenExecute(() -> { level0.setBlock(mine, Blocks.GOLD_BLOCK.defaultBlockState(), 3); ok(() -> manager().run(project(s), "all", ALL, ConstructionGameTests::hear)); })
                .thenWaitUntil(() -> idle(t)).thenExecute(() -> { Project p = project(s); t.assertTrue(p.state == Project.State.PAUSED && p.note.contains("foreign") && level0.getBlockState(mine).is(Blocks.GOLD_BLOCK), p.state + " " + p.note); level0.removeBlock(mine, false); ok(() -> manager().run(p, "all", ALL, ConstructionGameTests::hear)); })
                .thenWaitUntil(() -> idle(t)).thenExecute(() -> { complete(t, s); level0.setBlock(mine, Blocks.GOLD_BLOCK.defaultBlockState(), 3); level0.setBlock(chest, Blocks.CHEST.defaultBlockState(), 3); ((ChestBlockEntity) level0.getBlockEntity(chest)).setItem(0, new ItemStack(Items.EMERALD)); });
        q = rollback(t, q, s, false).thenExecute(() -> { t.assertTrue(project(s).state == Project.State.COMPLETE && level0.getBlockState(mine).is(Blocks.GOLD_BLOCK) && !((ChestBlockEntity) level0.getBlockEntity(chest)).isEmpty(), "a rollback removed a player's block without asking"); t.assertTrue(String.valueOf(refused(() -> manager().rollback(project(s), "00000000", true, ConstructionGameTests::hear))).startsWith("unknown_code"), "rollback without the code"); });
        rollback(t, q, s, true).thenExecute(() -> { t.assertTrue(digest(s).equals(before), "the site is not as it was"); t.assertTrue(Files.exists(project(s).dir.resolve("before_rollback.nbt")), "the state before the rollback was not kept"); }).thenSucceed();
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "construct12", timeoutTicks = 8000)
    public void damagedBackupIsNoticed(GameTestHelper t) {
        Site s = land(t, 9, Rotation.NONE); allow();
        start(t, t.startSequence(), s, false, "phases 0 to 1", u -> u.phase() <= 1).thenExecute(() -> ok(() -> {
            Path f = project(s).dir.resolve("backup.nbt"); byte[] good = Files.readAllBytes(f), bad = good.clone(); String id = project(s).id; for (int i = bad.length / 2; i < bad.length / 2 + 40; i++) bad[i] ^= 0x55;
            Files.write(f, bad); crash(); t.assertFalse(manager().projects.containsKey(id), "a project with a damaged backup was opened"); t.assertTrue(Files.exists(f), "its files were removed");
            Files.write(f, good); crash(); t.assertTrue(manager().projects.containsKey(id), "the repaired project was not opened");
        })).thenExecute(() -> ok(() -> manager().rollback(project(s), manager().rollbackCode(project(s)), false, ConstructionGameTests::hear))).thenWaitUntil(() -> idle(t)).thenSucceed();
    }

    /** A project that was rolled back stays that way when the game is opened again: nothing counts as built, and the same place can be used again. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct14", timeoutTicks = 8000)
    public void rolledBackProjectsStayRolledBack(GameTestHelper t) {
        Site s = land(t, 11, Rotation.NONE); allow(); String before = digest(s); Predicate<Blueprint.Unit> low = u -> u.phase() <= 1;
        GameTestSequence q = rollback(t, start(t, t.startSequence(), s, false, "phases 0 to 1", low), s, false).thenExecute(() -> { crash(); Project p = project(s); t.assertTrue(p.state == Project.State.ROLLED_BACK && p.done.isEmpty() && p.percent() == 0 && !p.note.isEmpty(), "read back as " + p.state + " with " + p.done.size() + " units, note '" + p.note + "'"); });
        q = start(t, q, s, false, "phases 0 to 1", low).thenExecute(() -> { Project p = project(s); t.assertTrue(p.state == Project.State.PAUSED && !p.done.isEmpty(), "not started again: " + p.state); t.assertTrue(Files.exists(p.dir.resolveSibling(p.id + ".old1").resolve("backup.nbt")), "the earlier backup is gone"); });
        rollback(t, q, s, false).thenExecute(() -> t.assertTrue(digest(s).equals(before), "the site is not as it was")).thenSucceed();
    }

    /** People live in the building: lamps go out, doors close, plates empty. It is still the building of the blueprint, and only things of value stop a rollback. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct16", timeoutTicks = 8000)
    public void daylyUseIsNotDamage(GameTestHelper t) {
        Site s = land(t, 12, Rotation.CLOCKWISE_90); allow(); String before = digest(s); int[] n = {0}, pictures = {0}; net.minecraft.world.Container[] chest = {null};
        GameTestSequence q = start(t, t.startSequence(), s, false, "all", ALL).thenExecute(() -> {
            complete(t, s); Project p = project(s); BlockPos.MutableBlockPos at = new BlockPos.MutableBlockPos();
            for (Blueprint.Unit u : p.blueprint.units) for (int c : u.cells()) {
                BlockPos w = p.site.at(p.blueprint, c, at).immutable(); BlockState b = level0.getBlockState(w); BlockState next = b; if (PalaceBlocks.info(b.getBlock()) == null) continue;
                if (b.hasProperty(PalaceBlock.LIT)) next = b.cycle(PalaceBlock.LIT); else if (b.hasProperty(PalaceBlock.OPEN)) next = b.cycle(PalaceBlock.OPEN); else if (b.hasProperty(PalaceBlock.SERVINGS)) next = b.setValue(PalaceBlock.SERVINGS, 0);
                else if (PalaceBlocks.is(b, "picture")) { next = PalaceBlocks.ALL.get(b.is(PalaceBlocks.ALL.get("calligraphy_fu")) ? "painting_flowers" : "calligraphy_fu").defaultBlockState().setValue(PalaceBlock.FACING, b.getValue(PalaceBlock.FACING)); pictures[0]++; }
                if (next != b) { level0.setBlock(w, next, 2 | 16); n[0]++; } if (chest[0] == null && PalaceBlocks.is(b, "chest")) chest[0] = (net.minecraft.world.Container) level0.getBlockEntity(w);
            }
            t.assertTrue(n[0] > 900 && pictures[0] > 0, "changed " + n[0] + ", pictures " + pictures[0]); t.assertTrue(p.worldDigest().equals(blueprint().sha256), "use counts as damage"); p.blocksPlaced = 0; ok(() -> manager().run(p, "all", ALL, ConstructionGameTests::hear));
        }).thenWaitUntil(() -> idle(t)).thenExecute(() -> { t.assertTrue(project(s).state == Project.State.COMPLETE && project(s).blocksPlaced == 0, "the tool put lamps and doors back: " + project(s).blocksPlaced); chest[0].setItem(0, new ItemStack(Items.EMERALD)); });
        q = rollback(t, q, s, false).thenExecute(() -> { t.assertTrue(project(s).state == Project.State.COMPLETE && !chest[0].isEmpty(), "a rollback threw away what lay in a cabinet"); chest[0].clearContent(); });
        rollback(t, q, s, false).thenExecute(() -> t.assertTrue(project(s).state == Project.State.ROLLED_BACK && digest(s).equals(before), "the site is not as it was")).thenSucceed();
    }

    // ------------------------------------------------------------ characters
    @GameTest(template = EMPTY_STRUCTURE, batch = "construct13", timeoutTicks = 24000)
    public void charactersWalkEveryRoute(GameTestHelper t) {
        Site s = land(t, 10, Rotation.NONE); allow(); List<ConstructionManager.Walk> walks = new ArrayList<>();
        start(t, t.startSequence(), s, false, "all", ALL).thenExecute(() -> { t.assertTrue(String.valueOf(refused(() -> manager().walk(project(s), "J1", ConstructionGameTests::hear))).startsWith("too_far"), "a walk began where nothing moves"); BoundingBox b = s.box(blueprint()); for (int x = b.minX() >> 4; x <= b.maxX() >> 4; x++) for (int z = b.minZ() - 40 >> 4; z <= b.maxZ() >> 4; z++) level0.setChunkForced(x, z, true); })
                .thenWaitUntil(() -> { BoundingBox b = s.box(blueprint()); for (int x = b.minX(); x <= b.maxX(); x += 13) for (int z = b.minZ() - 40; z <= b.maxZ(); z += 13) t.assertTrue(level0.isPositionEntityTicking(new BlockPos(x, 65, z)), "not active yet"); }).thenExecute(() -> ok(() -> {
            complete(t, s); Project p = project(s); BlockPos.MutableBlockPos q = new BlockPos.MutableBlockPos();
            for (Blueprint.Anchor a : p.blueprint.anchors) { p.site.at(p.blueprint, a.x(), a.footY(), a.z(), q); t.assertTrue(level0.getBlockState(q.below()).isCollisionShapeFullBlock(level0, q.below()) && level0.getBlockState(q).getCollisionShape(level0, q).max(Direction.Axis.Y) < .1 && level0.getBlockState(q.above()).getCollisionShape(level0, q.above()).isEmpty(), "no room to stand at " + a.id()); }
            t.assertTrue(manager().placeCharacters(p) == 8 && manager().placeCharacters(p) == 0 && p.characters().size() == 8, "characters " + p.characters().size());
            BoundingBox far = s.box(blueprint()); p.characters().getFirst().teleportTo(far.minX() + .5, 66, far.minZ() - 39.5); t.assertTrue(p.characters().size() == 8, "the one that walked away is forgotten"); t.assertTrue(manager().removeCharacters(p) == 8 && p.characters().isEmpty(), "not removed");
            Set<BlockPos> shut = new HashSet<>(); for (Blueprint.Unit u : p.blueprint.units) for (int c : u.cells()) { BlockState w = level0.getBlockState(p.site.at(p.blueprint, c, q)); if (PalaceBlocks.is(w, "door") && w.getValue(PalaceBlock.OPEN)) { shut.add(q.immutable()); PalaceUse.toggle(level0, q.immutable(), false); } }
            t.assertTrue(shut.size() == 14, "doors and gates " + shut.size());                               // every door is closed; the characters have to open them
            for (Blueprint.Route r : p.blueprint.routes) walks.add(manager().walk(p, r.id(), ConstructionGameTests::hear));
        })).thenWaitUntil(() -> t.assertTrue(walks.stream().allMatch(w -> w.arrived != null), "still walking")).thenExecute(() -> { JsonObject o = new JsonObject(); walks.forEach(w -> o.addProperty(w.route.id(), (w.arrived ? "arrived after " : "stuck after ") + w.ticks / 20 + " s")); FIGURES.add("routes", o); note("walked", project(s)); t.assertTrue(walks.stream().allMatch(w -> w.arrived), "stuck: " + o); ok(() -> manager().placeCharacters(project(s))); })
                .thenExecuteFor(1200, () -> { for (var e : project(s).characters()) { BlockState under = level0.getBlockState(BlockPos.containing(e.getX(), e.getY() - .1, e.getZ())); PalaceBlocks.Info i = PalaceBlocks.info(under.getBlock()); t.assertFalse(e.onGround() && i != null && !i.full() && !i.soft() && !i.is("door"), e.getName().getString() + " stands on " + under); } }).thenSucceed();
    }
}
