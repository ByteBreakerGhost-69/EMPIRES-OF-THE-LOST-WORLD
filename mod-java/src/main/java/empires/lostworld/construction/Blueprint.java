package empires.lostworld.construction;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.mojang.brigadier.exceptions.CommandSyntaxException;
import empires.lostworld.EmpiresMod;
import java.io.ByteArrayInputStream;
import java.io.DataInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.TreeSet;
import java.util.zip.GZIPInputStream;
import net.fabricmc.loader.api.FabricLoader;
import net.minecraft.SharedConstants;
import net.minecraft.commands.arguments.blocks.BlockStateParser;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.nbt.ListTag;
import net.minecraft.nbt.NbtAccounter;
import net.minecraft.nbt.NbtIo;
import net.minecraft.nbt.Tag;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;

/**
 * An approved blueprint: the voxel file plus its structure files, loaded only when both describe exactly the same blocks.
 * Coordinates are the blueprint's own: x east, z south, y = world height with the courtyard at {@link #COURT}.
 */
public final class Blueprint {
    /** Height of the courtyard paving in the blueprint. */
    public static final int COURT = 64;
    private static final String ROOT = "data/empires/construction";

    /** One placement step: the cells of one part and phase inside one 16 x 16 batch. Positions are packed with {@link #pack}. */
    public record Unit(String id, String batch, int phase, String part, int[] cells, BlockState[] states) {}
    public record Anchor(String id, String character, String place, int x, int footY, int z, String facing) {}
    public record Route(String id, String name, String from, String to, int steps, List<int[]> waypoints) {}
    public record Room(String id, String name, int floorY) {}
    /** Why a blueprint was refused; every problem found is listed. */
    public static final class Refused extends Exception {
        public final List<String> problems;
        Refused(List<String> problems) { super(String.join("; ", problems.subList(0, Math.min(8, problems.size())))); this.problems = List.copyOf(problems); }
    }

    public final String name;
    public final String structureId;
    public final String sha256;
    public final int sizeX, minY, maxY, sizeZ;
    /** All controlled cells, air included, sorted by phase, batch and part. Phase 0 is clearing. */
    public final List<Unit> units;
    public final Map<Integer, String> phases = new TreeMap<>();
    public final Map<String, String> parts = new LinkedHashMap<>();
    public final Map<Integer, CompoundTag> blockEntities = new HashMap<>();
    public final Map<String, Integer> materials = new TreeMap<>();
    public final List<Anchor> anchors = new ArrayList<>();
    public final List<Route> routes = new ArrayList<>();
    public final List<Room> rooms = new ArrayList<>();
    public final int blocks, cells, structureFiles;
    /** One cell of every column that holds a controlled cell. */
    final int[] columns;
    /** Every controlled cell in the order of the checksum. */
    final int[] order;
    /** The state of each of them. */
    final BlockState[] states;

    public static int pack(int x, int y, int z) { return y << 20 | z << 10 | x; }
    public static int x(int p) { return p & 1023; }
    public static int y(int p) { return p >> 20; }
    public static int z(int p) { return p >> 10 & 1023; }

    public static List<String> available() {
        return FabricLoader.getInstance().getModContainer(EmpiresMod.ID).flatMap(m -> m.findPath(ROOT)).map(p -> {
            try (var s = Files.list(p)) { return s.map(q -> q.getFileName().toString().replace("/", "")).sorted().toList(); } catch (IOException e) { return List.<String>of(); }
        }).orElse(List.of());
    }

    public static Blueprint load(String name) throws Refused {
        if (!available().contains(name)) throw new Refused(List.of("no blueprint named " + name));
        return load(name, FabricLoader.getInstance().getModContainer(EmpiresMod.ID).orElseThrow().findPath(ROOT + "/" + name).orElseThrow());
    }

    public static Blueprint load(String name, Path dir) throws Refused {
        try {
            return new Blueprint(name, dir);
        } catch (Refused e) {
            throw e;
        } catch (IOException | RuntimeException e) {
            throw new Refused(List.of("cannot read the blueprint: " + e));
        }
    }

    private Blueprint(String name, Path dir) throws IOException, Refused {
        this.name = name;
        List<String> bad = new ArrayList<>();
        JsonObject o = JsonParser.parseString(Files.readString(dir.resolve(name + ".voxels.json"))).getAsJsonObject();
        structureId = o.get("structure_id").getAsString();
        sha256 = o.get("sha256_expected").getAsString();
        if (!o.get("schema").getAsString().equals("empires.voxel_blueprint/1")) bad.add("unknown schema " + o.get("schema"));
        int data = o.getAsJsonObject("minecraft").get("data_version").getAsInt(), here = SharedConstants.getCurrentVersion().getDataVersion().getVersion();
        if (data != here) bad.add("made for data version " + data + ", this game is " + here);
        JsonObject b = o.getAsJsonObject("bounds");
        sizeX = b.getAsJsonArray("x").get(1).getAsInt(); minY = b.getAsJsonArray("y").get(0).getAsInt(); maxY = b.getAsJsonArray("y").get(1).getAsInt(); sizeZ = b.getAsJsonArray("z").get(1).getAsInt();
        JsonArray off = o.getAsJsonObject("test_tile").getAsJsonArray("offset");
        int tx = off.get(0).getAsInt(), tz = off.get(1).getAsInt();
        for (var e : o.getAsJsonObject("phases").entrySet()) phases.put(Integer.parseInt(e.getKey()), e.getValue().getAsString());
        for (var e : o.getAsJsonObject("parts").entrySet()) parts.put(e.getKey(), e.getValue().getAsString());
        // block states: every one must exist in this game with exactly the written properties
        List<BlockState> palette = new ArrayList<>(); Map<String, BlockState> byText = new HashMap<>(); byText.put("minecraft:air", Blocks.AIR.defaultBlockState());
        for (JsonElement e : o.getAsJsonArray("palette")) { BlockState s = parse(e.getAsString(), bad); palette.add(s); byText.put(e.getAsString(), s); }
        // the structure files give the state of every controlled cell
        Map<Integer, BlockState> all = new HashMap<>(); Map<Integer, String> batchOf = new HashMap<>(); int files = 0, listed = 0;
        List<Map<String, String>> batches = csv(dir.resolve("BATCHES.csv"));
        for (Map<String, String> r : batches) {
            String file = r.get("file"); byte[] raw;
            try (InputStream in = new GZIPInputStream(Files.newInputStream(dir.resolve("nbt").resolve(file)))) { raw = in.readAllBytes(); } catch (IOException e) { bad.add(file + " cannot be read: " + e.getMessage()); continue; }
            if (!sha(raw).equals(r.get("sha256_uncompressed"))) { bad.add(file + " does not match its checksum"); continue; }
            CompoundTag tag = NbtIo.read(new DataInputStream(new ByteArrayInputStream(raw)), NbtAccounter.unlimitedHeap()); files++;
            ListTag pal = tag.getList("palette", Tag.TAG_COMPOUND), cells = tag.getList("blocks", Tag.TAG_COMPOUND); BlockState[] ps = new BlockState[pal.size()];
            for (int i = 0; i < ps.length; i++) { String t = text(pal.getCompound(i)); ps[i] = byText.get(t); if (ps[i] == null) { ps[i] = Blocks.AIR.defaultBlockState(); bad.add(file + " uses a block the voxel file does not list: " + t); } }
            int x0 = Integer.parseInt(r.get("x0")) - tx, y0 = Integer.parseInt(r.get("y0")), z0 = Integer.parseInt(r.get("z0")) - tz;
            for (int i = 0; i < cells.size(); i++) {
                CompoundTag c = cells.getCompound(i); ListTag p = c.getList("pos", Tag.TAG_INT); int x = p.getInt(0) + x0, y = p.getInt(1) + y0, z = p.getInt(2) + z0;
                if (x < 0 || x >= sizeX || z < 0 || z >= sizeZ || y < minY || y >= maxY) { bad.add(file + " has a cell outside the blueprint at " + x + " " + y + " " + z); break; }
                int k = pack(x, y, z); if (all.put(k, ps[c.getInt("state")]) != null) { bad.add(file + " repeats the cell " + x + " " + y + " " + z); break; }
                batchOf.put(k, r.get("batch_id")); if (c.contains("nbt")) blockEntities.put(k, c.getCompound("nbt"));
            }
            listed += Integer.parseInt(r.get("blocks"));
        }
        structureFiles = files;
        // the voxel file adds part and phase, and must agree with the structure files on every block
        JsonArray order = o.getAsJsonArray("part_order"); Map<Integer, int[]> tags = new HashMap<>(); int differ = 0;
        for (var layer : o.getAsJsonObject("layers").entrySet()) for (JsonElement e : layer.getValue().getAsJsonArray()) {
            JsonArray r = e.getAsJsonArray(); int y = Integer.parseInt(layer.getKey());
            for (int i = 0; i < r.get(2).getAsInt(); i++) { int k = pack(r.get(1).getAsInt() + i, y, r.get(0).getAsInt()); tags.put(k, new int[] {r.get(5).getAsInt(), r.get(4).getAsInt()}); if (all.get(k) != palette.get(r.get(3).getAsInt())) differ++; }
        }
        int solid = 0; for (var e : all.entrySet()) { if (!e.getValue().isAir()) { solid++; materials.merge(BuiltInRegistries.BLOCK.getKey(e.getValue().getBlock()).toString(), 1, Integer::sum); if (!tags.containsKey(e.getKey())) differ++; } }
        if (differ > 0) bad.add(differ + " cells differ between the voxel file and the structure files");
        blocks = solid; cells = all.size();
        if (solid != o.get("block_count").getAsInt() || solid != listed) bad.add("block count is " + solid + ", expected " + o.get("block_count") + " and " + listed);
        if (bad.isEmpty()) { String h = digest(all); if (!h.equals(sha256)) bad.add("content checksum is " + h + ", expected " + sha256); }
        for (Map<String, String> r : csv(dir.resolve("MATERIALS.csv"))) if (materials.getOrDefault(r.get("block"), 0) != Integer.parseInt(r.get("blocks"))) bad.add("material list says " + r.get("blocks") + " " + r.get("block") + ", the structures have " + materials.get(r.get("block")));
        for (Map<String, String> r : csv(dir.resolve("NPC_ANCHORS.csv"))) anchors.add(new Anchor(r.get("id"), r.get("character"), r.get("place"), Integer.parseInt(r.get("x")), Integer.parseInt(r.get("foot_y")), Integer.parseInt(r.get("z")), r.get("facing")));
        for (Map<String, String> r : csv(dir.resolve("NPC_ROUTES.csv"))) routes.add(new Route(r.get("id"), r.get("name"), r.get("from"), r.get("to"), Integer.parseInt(r.get("steps")), Arrays.stream(r.get("waypoints_x_z_floor").split(" ")).map(w -> Arrays.stream(w.split("/")).mapToInt(Integer::parseInt).toArray()).toList()));
        for (Map<String, String> r : csv(dir.resolve("ROOMS.csv"))) rooms.add(new Room(r.get("id"), r.get("name"), Integer.parseInt(r.get("floor_y"))));
        if (!bad.isEmpty()) throw new Refused(bad);
        TreeMap<String, List<Integer>> groups = new TreeMap<>();
        for (int k : new TreeSet<>(all.keySet())) { int[] t = tags.get(k); String part = t == null ? "air" : order.get(t[1]).getAsString(); groups.computeIfAbsent((t == null ? 0 : t[0]) + "/" + batchOf.get(k) + "/" + part, q -> new ArrayList<>()).add(k); }
        List<Unit> list = new ArrayList<>();
        groups.forEach((id, ks) -> { String[] q = id.split("/"); list.add(new Unit(id, q[1], Integer.parseInt(q[0]), q[2], ks.stream().mapToInt(i -> i).toArray(), ks.stream().map(all::get).toArray(BlockState[]::new))); });
        columns = all.keySet().stream().mapToInt(k -> pack(x(k), 0, z(k))).distinct().sorted().toArray(); units = List.copyOf(list); this.order = all.keySet().stream().sorted(Blueprint::compare).mapToInt(i -> i).toArray(); states = Arrays.stream(this.order).mapToObj(all::get).toArray(BlockState[]::new);
    }

    /** The same checksum the blueprint tests use: every cell in x, y, z order with its full block state. */
    public static String digest(Map<Integer, BlockState> all) {
        MessageDigest d = sha(); Map<BlockState, String> names = new HashMap<>();
        all.keySet().stream().sorted(Blueprint::compare).forEach(k -> d.update(line(k, all.get(k), names)));
        return HexFormat.of().formatHex(d.digest());
    }

    private static int compare(int a, int b) { int c = Integer.compare(x(a), x(b)); if (c == 0) c = Integer.compare(y(a), y(b)); return c != 0 ? c : Integer.compare(z(a), z(b)); }
    static byte[] line(int k, BlockState s, Map<BlockState, String> names) { return (x(k) + "," + y(k) + "," + z(k) + "=" + names.computeIfAbsent(s, BlockStateParser::serialize) + "\n").getBytes(StandardCharsets.UTF_8); }

    private static BlockState parse(String s, List<String> bad) {
        try {
            BlockState state = BlockStateParser.parseForBlock(BuiltInRegistries.BLOCK.asLookup(), s, false).blockState();
            if (!BlockStateParser.serialize(state).equals(s)) bad.add("this game reads " + s + " as " + BlockStateParser.serialize(state));
            return state;
        } catch (CommandSyntaxException e) {
            bad.add("unknown block: " + s);
            return Blocks.AIR.defaultBlockState();
        }
    }

    private static String text(CompoundTag t) {
        CompoundTag p = t.getCompound("Properties");
        return t.getString("Name") + (p.isEmpty() ? "" : "[" + String.join(",", p.getAllKeys().stream().sorted().map(k -> k + "=" + p.getString(k)).toList()) + "]");
    }

    static MessageDigest sha() {
        try { return MessageDigest.getInstance("SHA-256"); } catch (NoSuchAlgorithmException e) { throw new IllegalStateException(e); }
    }

    static String sha(byte[] b) { return HexFormat.of().formatHex(sha().digest(b)); }

    /** The project's own CSV files: UTF-8 with a mark, commas, quotes only around values that need them. */
    static List<Map<String, String>> csv(Path file) throws IOException {
        List<Map<String, String>> out = new ArrayList<>(); List<String> head = null;
        for (String line : Files.readString(file).replace("\ufeff", "").split("\r?\n")) {
            List<String> row = new ArrayList<>(); StringBuilder s = new StringBuilder(); boolean quoted = false;
            for (char c : line.toCharArray()) { if (c == '"') quoted = !quoted; else if (c == ',' && !quoted) { row.add(s.toString()); s.setLength(0); } else s.append(c); }
            row.add(s.toString());
            if (head == null) { head = row; continue; }
            Map<String, String> m = new HashMap<>(); for (int i = 0; i < head.size(); i++) m.put(head.get(i), row.get(i)); out.add(m);
        }
        return out;
    }
}
