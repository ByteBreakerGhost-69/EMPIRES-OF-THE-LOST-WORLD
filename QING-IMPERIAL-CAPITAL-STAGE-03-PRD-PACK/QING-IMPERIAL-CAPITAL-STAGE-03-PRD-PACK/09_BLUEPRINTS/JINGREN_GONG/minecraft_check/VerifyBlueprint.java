import com.google.gson.*;
import empires.lostworld.registry.GlazedRoofBlocks;      // from mod-java
import java.lang.reflect.*;
import java.nio.file.*;
import java.security.MessageDigest;
import java.util.*;
import net.minecraft.SharedConstants;
import net.minecraft.commands.arguments.blocks.BlockStateParser;
import net.minecraft.core.*;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.*;
import net.minecraft.server.Bootstrap;
import net.minecraft.world.level.*;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplate;
import net.minecraft.world.level.material.Fluids;

/** Loads the blueprint files with the real Minecraft 1.21.1 classes. No world is opened and no block is placed. Arguments: blueprint folder, result file. */
public class VerifyBlueprint {
    static final Map<BlockPos, BlockState> WORLD = new HashMap<>();
    static Field field(Class<?> c, String n) throws Exception { Field f = c.getDeclaredField(n); f.setAccessible(true); return f; }
    static void thaw(Registry<?> r) throws Exception { field(MappedRegistry.class, "frozen").set(r, false); field(MappedRegistry.class, "unregisteredIntrusiveHolders").set(r, new IdentityHashMap<>()); }
    static BlockState at(BlockPos p) { BlockState s = WORLD.get(p); return s != null ? s : p.getY() < 64 ? Blocks.DIRT.defaultBlockState() : p.getY() == 64 ? Blocks.GRASS_BLOCK.defaultBlockState() : Blocks.AIR.defaultBlockState(); }

    public static void main(String[] a) throws Exception {
        SharedConstants.tryDetectVersion(); Bootstrap.bootStrap(); thaw(BuiltInRegistries.BLOCK); thaw(BuiltInRegistries.ITEM); GlazedRoofBlocks.register(); empires.lostworld.registry.PalaceBlocks.register(); BuiltInRegistries.BLOCK.freeze(); BuiltInRegistries.ITEM.freeze();
        Path dir = Path.of(a[0]); JsonObject bp = JsonParser.parseString(Files.readString(dir.resolve("jingren_gong.voxels.json"))).getAsJsonObject(), out = new JsonObject();
        var look = BuiltInRegistries.BLOCK.asLookup(); int bad = 0; JsonArray notes = new JsonArray();
        for (var e : bp.getAsJsonArray("palette")) { String s = e.getAsString(); try { String t = BlockStateParser.serialize(BlockStateParser.parseForBlock(look, s, false).blockState()); if (!t.equals(s)) { bad++; notes.add(s + " -> " + t); } } catch (Exception x) { bad++; notes.add(s + ": " + x.getMessage()); } }
        out.addProperty("minecraft", SharedConstants.getCurrentVersion().getName()); out.addProperty("palette_states", bp.getAsJsonArray("palette").size()); out.addProperty("palette_states_rejected", bad);
        List<String> rows = Files.readAllLines(dir.resolve("BATCHES.csv")); List<String> h = Arrays.asList(rows.get(0).replace("\ufeff", "").split(",")); int files = 0, cells = 0; var off = bp.getAsJsonObject("test_tile").getAsJsonArray("offset");
        for (String r : rows.subList(1, rows.size())) {
            String[] c = r.split(","); CompoundTag tag = NbtIo.readCompressed(dir.resolve("nbt").resolve(c[h.indexOf("file")]), NbtAccounter.unlimitedHeap()); StructureTemplate t = new StructureTemplate(); t.load(look, tag); files++;
            int x0 = Integer.parseInt(c[h.indexOf("x0")]) - off.get(0).getAsInt(), y0 = Integer.parseInt(c[h.indexOf("y0")]), z0 = Integer.parseInt(c[h.indexOf("z0")]) - off.get(1).getAsInt();
            for (Object p : (List<?>) field(StructureTemplate.class, "palettes").get(t)) for (var b : ((StructureTemplate.Palette) p).blocks()) { cells++; WORLD.put(b.pos().offset(x0, y0, z0), b.state()); }
        }
        MessageDigest md = MessageDigest.getInstance("SHA-256"); List<BlockPos> ps = new ArrayList<>(WORLD.keySet()); ps.sort(Comparator.<BlockPos>comparingInt(BlockPos::getX).thenComparingInt(BlockPos::getY).thenComparingInt(BlockPos::getZ));
        for (BlockPos p : ps) md.update((p.getX() + "," + p.getY() + "," + p.getZ() + "=" + BlockStateParser.serialize(WORLD.get(p)) + "\n").getBytes("UTF-8"));
        String sha = HexFormat.of().formatHex(md.digest()); out.addProperty("blueprint_sha256", sha); out.addProperty("structure_files_loaded", files); out.addProperty("cells", cells); out.addProperty("matches_voxel_blueprint", sha.equals(bp.get("sha256_expected").getAsString()));
        LevelReader lr = (LevelReader) Proxy.newProxyInstance(VerifyBlueprint.class.getClassLoader(), new Class<?>[]{LevelReader.class}, (o, m, v) -> switch (m.getName()) {
            case "getBlockState" -> at((BlockPos) v[0]); case "getFluidState" -> at((BlockPos) v[0]).getFluidState(); case "getMinBuildHeight" -> -64; case "getHeight" -> v == null ? 384 : 64; case "getBlockEntity" -> null; case "getRawBrightness", "getMaxLocalRawBrightness" -> 15; case "isClientSide" -> false; case "hashCode" -> 1; case "equals" -> o == v[0];
            default -> { if (m.isDefault()) yield InvocationHandler.invokeDefault(o, m, v); throw new UnsupportedOperationException(m.toString()); } });
        Method shape = StairBlock.class.getDeclaredMethod("getStairsShape", BlockState.class, BlockGetter.class, BlockPos.class); shape.setAccessible(true); int stairs = 0, wrong = 0, fall = 0, unchecked = 0;
        for (BlockPos p : ps) { BlockState s = WORLD.get(p); if (s.isAir()) continue;
            if (s.getBlock() instanceof StairBlock) { stairs++; if (shape.invoke(null, s, lr, p) != s.getValue(StairBlock.SHAPE)) { wrong++; if (wrong < 6) notes.add("stairs " + p.toShortString()); } }
            boolean soil = s.is(Blocks.PINK_PETALS) && (at(p.below()).is(Blocks.GRASS_BLOCK) || at(p.below()).is(Blocks.DIRT));      // block tags are not loaded here, so this rule is written out
            try { if (!soil && !s.canSurvive(lr, p)) { fall++; if (fall < 9) notes.add("cannot stay " + p.toShortString() + " " + s); } } catch (UnsupportedOperationException x) { unchecked++; } 
            if (s.getBlock() instanceof FallingBlock && at(p.below()).isAir()) { fall++; notes.add("falls " + p.toShortString()); } }
        out.addProperty("stairs_checked", stairs); out.addProperty("stairs_with_wrong_corner", wrong); out.addProperty("blocks_that_would_break_off", fall); out.addProperty("blocks_not_checkable", unchecked);
        BlockPos beam = ps.stream().filter(p -> WORLD.get(p).is(Blocks.SPRUCE_PLANKS) && at(p.below()).isAir() && at(p.below(2)).isAir()).findFirst().orElseThrow(); BlockState lamp = Blocks.LANTERN.defaultBlockState().setValue(LanternBlock.HANGING, true);
        BlockPos st = ps.stream().filter(p -> WORLD.get(p).getBlock() instanceof StairBlock && WORLD.get(p).getValue(StairBlock.SHAPE) != net.minecraft.world.level.block.state.properties.StairsShape.STRAIGHT).findFirst().orElseThrow(); BlockState turned = WORLD.get(st).setValue(StairBlock.SHAPE, net.minecraft.world.level.block.state.properties.StairsShape.STRAIGHT);
        out.addProperty("control_missing_support_is_detected", lamp.canSurvive(lr, beam.below()) && !lamp.canSurvive(lr, beam.below(2))); out.addProperty("control_wrong_corner_is_detected", shape.invoke(null, turned, lr, st) != turned.getValue(StairBlock.SHAPE));
        MessageDigest sp = MessageDigest.getInstance("SHA-256"); int floors = 0; List<String> list = new ArrayList<>();
        for (BlockPos p : ps) { if (WORLD.get(p).isAir() || p.getZ() < 3 || !WORLD.get(p).isValidSpawn(lr, p, net.minecraft.world.entity.EntityType.ZOMBIE)) continue; boolean open = true; for (int i = 1; i < 3; i++) { BlockState u = at(p.above(i)); open &= u.getCollisionShape(lr, p.above(i)).isEmpty() && u.getFluidState().isEmpty(); } if (open) { floors++; String t = p.getX() + "," + p.getY() + "," + p.getZ() + "\n"; list.add(t); sp.update(t.getBytes()); } }
        out.addProperty("floors_where_monsters_can_stand", floors); out.addProperty("floors_sha256", HexFormat.of().formatHex(sp.digest())); if (a.length > 2) Files.writeString(Path.of(a[2]), String.join("", list));
        JsonObject cs = new JsonObject(); for (String n : GlazedRoofBlocks.FAMILY.keySet()) { Block b = BuiltInRegistries.BLOCK.get(net.minecraft.resources.ResourceLocation.fromNamespaceAndPath("empires", "yellow_glazed_" + n)); cs.addProperty("empires:yellow_glazed_" + n, b.getStateDefinition().getPossibleStates().size()); }
        int own = 0; for (Block b : empires.lostworld.registry.PalaceBlocks.ALL.values()) own += b.getStateDefinition().getPossibleStates().size(); out.addProperty("palace_blocks", empires.lostworld.registry.PalaceBlocks.ALL.size()); out.addProperty("palace_block_states", own);
        out.add("custom_block_states", cs); out.add("notes", notes); Files.writeString(Path.of(a[1]), new GsonBuilder().setPrettyPrinting().disableHtmlEscaping().create().toJson(out) + "\n"); System.out.println(out); System.exit(0);
    }
}
