package empires.lostworld.construction;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import empires.lostworld.EmpiresMod;
import empires.lostworld.palace.PalaceBlocks;
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.channels.FileChannel;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.nio.file.StandardOpenOption;
import java.security.MessageDigest;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.HexFormat;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.function.Predicate;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.Registries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.Clearable;
import net.minecraft.world.Container;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Rotation;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;

/**
 * One building site in one world: its backup, its progress and the work on it.
 * The order on disk is always backup, then project file, then blocks, then journal. After a crash the blocks in the world decide what is finished; the journal only explains.
 */
public final class Project {
    public enum State { BUILDING, PAUSED, COMPLETE, ROLLING_BACK, ROLLED_BACK }
    /** Sends blocks to players, keeps every shape as written and drops no items. */
    private static final int FLAGS = Block.UPDATE_CLIENTS | Block.UPDATE_KNOWN_SHAPE | Block.UPDATE_SUPPRESS_DROPS;
    private static final Gson GSON = new GsonBuilder().setPrettyPrinting().disableHtmlEscaping().create();

    public final String id;
    public final Path dir;
    public final ServerLevel level;
    public final Blueprint blueprint;
    public final Site site;
    public final Snapshot backup;
    public State state;
    public String note = "";
    public final Set<String> done = new HashSet<>();
    /** Work figures of the present run of the game. */
    public long blocksPlaced, cellsChecked, busyNanos, longestStep, started = System.nanoTime(); public int steps, redone, saves; public long saveNanos;
    /** What the comparison after a rollback found; -1 as long as there was none. */
    public int cellsCompared = -1, cellsDifferent = -1;

    private Project(String id, Path dir, ServerLevel level, Blueprint b, Site s, Snapshot backup, State state) { this.id = id; this.dir = dir; this.level = level; blueprint = b; site = s; this.backup = backup; this.state = state; }

    static String id(Blueprint b, Site s, ServerLevel level) { return b.name + "-" + Blueprint.sha((s + level.dimension().location().toString()).getBytes(StandardCharsets.UTF_8)).substring(0, 8); }

    /** Writes the backup, reads it back, and only then creates the project. No block has changed at this point. */
    static Project create(Path root, Survey v, ServerLevel level) throws IOException {
        String id = id(v.blueprint, v.site, level); Path dir = root.resolve(id);
        if (Files.exists(dir)) { int n = 1; while (Files.exists(root.resolve(id + ".old" + n))) n++; Files.move(dir, root.resolve(id + ".old" + n)); }      // an earlier, rolled back project keeps its files
        Files.createDirectories(dir); v.snapshot.write(dir.resolve("backup.nbt"));
        Project p = new Project(id, dir, level, v.blueprint, v.site, v.snapshot, State.PAUSED); p.journal("CREATED", "backup " + v.snapshot.digest()); p.save(); return p;
    }

    static Project open(Path dir, MinecraftServer server) throws IOException, Blueprint.Refused {
        JsonObject o = JsonParser.parseString(Files.readString(dir.resolve("project.json"))).getAsJsonObject();
        ServerLevel level = server.getLevel(ResourceKey.create(Registries.DIMENSION, ResourceLocation.parse(o.get("dimension").getAsString())));
        if (level == null) throw new IOException("the dimension is missing: " + o.get("dimension"));
        Blueprint b = Blueprint.load(o.get("blueprint").getAsString());
        if (!b.sha256.equals(o.get("sha256").getAsString())) throw new IOException("the blueprint has changed since this project began");
        Project p = new Project(o.get("id").getAsString(), dir, level, b, new Site(o.get("x").getAsInt(), o.get("court_y").getAsInt(), o.get("z").getAsInt(), Rotation.valueOf(o.get("rotation").getAsString())), Snapshot.load(dir.resolve("backup.nbt")), State.valueOf(o.get("state").getAsString()));
        for (String line : Files.readAllLines(dir.resolve("journal.log"))) { String[] q = line.split("\t"); if (q.length != 4 || !q[3].equals(".")) continue; switch (q[1]) { case "COMMITTED" -> p.done.add(q[2]); case "LOST" -> p.done.remove(q[2]); case "CREATED", "ROLLED_BACK" -> p.done.clear(); default -> {} } }       // a line cut off by a crash has no closing dot
        p.note = o.get("note").getAsString();
        if (p.state == State.BUILDING) { p.state = State.PAUSED; p.note = "interrupted while building"; p.journal("INTERRUPTED", "found at start"); p.save(); }
        return p;
    }

    /** Replaces the project file in one move, so that a crash leaves either the old or the new one. */
    void save() throws IOException {
        JsonObject o = new JsonObject(); o.addProperty("id", id); o.addProperty("blueprint", blueprint.name); o.addProperty("sha256", blueprint.sha256); o.addProperty("dimension", level.dimension().location().toString());
        o.addProperty("x", site.x()); o.addProperty("court_y", site.courtY()); o.addProperty("z", site.z()); o.addProperty("rotation", site.rotation().name()); o.addProperty("state", state.name()); o.addProperty("note", note); o.addProperty("units_done", done.size()); o.addProperty("units", blueprint.units.size());
        write(dir.resolve("project.json"), GSON.toJson(o));
    }

    static void write(Path file, String text) throws IOException {
        Path part = file.resolveSibling(file.getFileName() + ".part");
        try (FileChannel c = FileChannel.open(part, StandardOpenOption.CREATE, StandardOpenOption.TRUNCATE_EXISTING, StandardOpenOption.WRITE)) { c.write(ByteBuffer.wrap((text + "\n").getBytes(StandardCharsets.UTF_8))); c.force(true); }
        Files.move(part, file, StandardCopyOption.ATOMIC_MOVE, StandardCopyOption.REPLACE_EXISTING);
    }

    void journal(String event, String what) throws IOException {
        try (FileChannel c = FileChannel.open(dir.resolve("journal.log"), StandardOpenOption.CREATE, StandardOpenOption.APPEND)) { c.write(ByteBuffer.wrap((System.currentTimeMillis() + "\t" + event + "\t" + what.replace('\t', ' ').replace('\n', ' ') + "\t.\n").getBytes(StandardCharsets.UTF_8))); c.force(true); }
    }

    void set(State s, String why) throws IOException { state = s; note = why; journal(s.name(), why); save(); }
    public int percent() { return 100 * done.size() / blueprint.units.size(); }
    BlockState want(BlockState blueprintState) { return blueprintState.rotate(site.rotation()); }

    // ------------------------------------------------------------ building
    /** Places one unit and reads it back. Returns what went wrong, or null. Nothing is touched if a cell holds something that is neither the old nor the new block. */
    String build(Blueprint.Unit u) throws IOException {
        BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos(); int n = u.cells().length, changed = 0;
        for (int i = 0; i < n; i++) { BlockState now = level.getBlockState(site.at(blueprint, u.cells()[i], p)); if (!PalaceBlocks.sameApartFromUse(now, want(u.states()[i])) && !original(now, p)) return failed(u, "changed since the backup at " + p.toShortString() + ": " + now); }
        for (int i = 0; i < n; i++) {
            BlockState want = want(u.states()[i]); site.at(blueprint, u.cells()[i], p); CompoundTag nbt = blueprint.blockEntities.get(u.cells()[i]);
            if (!PalaceBlocks.sameApartFromUse(level.getBlockState(p), want)) { Clearable.tryClear(level.getBlockEntity(p)); level.setBlock(p, want, FLAGS); changed++; }
            if (nbt != null) { BlockEntity e = level.getBlockEntity(p); if (e == null) return failed(u, "no block entity at " + p.toShortString()); e.loadWithComponents(nbt.copy(), level.registryAccess()); e.setChanged(); level.sendBlockUpdated(p, want, want, Block.UPDATE_CLIENTS); }
        }
        for (int i = 0; i < n; i++) { BlockState now = level.getBlockState(site.at(blueprint, u.cells()[i], p)); if (!PalaceBlocks.sameApartFromUse(now, want(u.states()[i]))) return failed(u, "reads back as " + now + " at " + p.toShortString()); }
        blocksPlaced += changed; cellsChecked += n; if (done.add(u.id())) journal("COMMITTED", u.id()); return null;
    }

    private String failed(Blueprint.Unit u, String why) throws IOException { journal("FAILED_RETRYABLE", u.id() + ": " + why); return u.id() + ": " + why; }
    private boolean original(BlockState now, BlockPos p) { BlockState was = backup.at(p); return now == was || Survey.drift(now, was); }

    /** Compares the unit with the world: 1 = finished, 0 = still to do, -1 = holds foreign blocks. */
    int compare(Blueprint.Unit u, List<String> foreign) {
        BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos(); boolean all = true; int bad = 0; cellsChecked += u.cells().length;
        for (int i = 0; i < u.cells().length; i++) {
            BlockState now = level.getBlockState(site.at(blueprint, u.cells()[i], p)); if (PalaceBlocks.sameApartFromUse(now, want(u.states()[i]))) continue;      // a lamp that is out or a door that is closed is still in its place
            all = false; if (!original(now, p)) { bad++; if (foreign.size() < 20) foreign.add(p.toShortString() + " " + now); }
        }
        return bad > 0 ? -1 : all ? 1 : 0;
    }

    /** Checksum of the finished building, turned back to the blueprint's own directions. Equal to the blueprint's checksum when every cell is right. */
    public String worldDigest() { Checksum c = new Checksum(); c.step(Long.MAX_VALUE); return c.result; }

    /** The same checksum in small steps, so that the game keeps running meanwhile. */
    final class Checksum {
        private final MessageDigest d = Blueprint.sha(); private final Map<BlockState, String> names = new HashMap<>(); private final BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos(); private int next; String result;
        boolean step(long deadline) {
            for (; next < blueprint.order.length; next++) { if ((next & 255) == 0 && System.nanoTime() > deadline) return false; int c = blueprint.order[next]; BlockState now = level.getBlockState(site.at(blueprint, c, p)).rotate(site.back()), drawn = blueprint.states[next]; d.update(Blueprint.line(c, PalaceBlocks.sameApartFromUse(now, drawn) ? drawn : now, names)); }
            if (result == null) result = HexFormat.of().formatHex(d.digest()); return true;
        }
    }

    /** Lets Minecraft write the world to the disk, so that a power cut costs at most one phase. */
    void checkpoint(String what) throws IOException { long t = System.nanoTime(); level.save(null, true, false); saves++; saveNanos += System.nanoTime() - t; journal("WORLD_SAVED", what); }

    // ------------------------------------------------------------ rollback
    /** Things that a rollback would destroy although this tool did not put them there. */
    List<String> laterChanges(Blueprint.Unit u) {
        List<String> out = new ArrayList<>(); BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos();
        for (int i = 0; i < u.cells().length; i++) {
            BlockState now = level.getBlockState(site.at(blueprint, u.cells()[i], p)), want = want(u.states()[i]);
            if (!PalaceBlocks.sameApartFromUse(now, want) && !original(now, p) && !Survey.drift(now, want)) out.add(p.toShortString() + " " + now);
            else if (now.is(want.getBlock()) && now != backup.at(p) && level.getBlockEntity(p) instanceof Container c && !c.isEmpty()) out.add(p.toShortString() + " has items inside");
        }
        return out;
    }

    /** Puts the original blocks of one unit back, with the contents of chests and signs. */
    String restore(Blueprint.Unit u) {
        BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos();
        for (int i = u.cells().length - 1; i >= 0; i--) {
            BlockState was = backup.at(site.at(blueprint, u.cells()[i], p)); CompoundTag nbt = backup.entityAt(p);
            if (level.getBlockState(p) != was || nbt != null) { Clearable.tryClear(level.getBlockEntity(p)); level.setBlock(p, was, FLAGS); blocksPlaced++; }
            if (nbt != null) { BlockEntity e = level.getBlockEntity(p); if (e == null) return "no block entity at " + p.toShortString(); e.loadWithComponents(nbt.copy(), level.registryAccess()); e.setChanged(); level.sendBlockUpdated(p, was, was, Block.UPDATE_CLIENTS); }
        }
        for (int c : u.cells()) if (level.getBlockState(site.at(blueprint, c, p)) != backup.at(p)) return "not restored at " + p.toShortString();
        cellsChecked += u.cells().length; return null;
    }

    /** Cells of the unit that do not hold what the backup says, block entities included. */
    List<String> notOriginal(Blueprint.Unit u) {
        List<String> out = new ArrayList<>(); BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos();
        for (int c : u.cells()) { BlockState now = level.getBlockState(site.at(blueprint, c, p)); if (!original(now, p) || (level.getBlockEntity(p) == null) != (backup.entityAt(p) == null)) out.add(p.toShortString() + " " + now); }
        return out;
    }

    // ------------------------------------------------------------ characters
    String tag() { return "empires_project_" + id; }
    /** All characters of this building that are loaded, however far they have walked. */
    public List<Entity> characters() { List<Entity> out = new ArrayList<>(); for (Entity e : level.getAllEntities()) if (e.getTags().contains(tag())) out.add(e); return out; }

    public JsonObject report() {
        JsonObject o = new JsonObject(); o.addProperty("project", id); o.addProperty("state", state.name()); o.addProperty("note", note); o.addProperty("units_done", done.size()); o.addProperty("units", blueprint.units.size()); o.addProperty("blocks_changed", blocksPlaced); o.addProperty("cells_checked", cellsChecked);
        o.addProperty("work_ms", busyNanos / 1_000_000); o.addProperty("steps", steps); o.addProperty("longest_step_ms", Math.round(longestStep / 1e4) / 100.0); o.addProperty("world_saves", saves); o.addProperty("world_save_ms", saveNanos / 1_000_000); o.addProperty("units_redone", redone); if (cellsCompared >= 0) { o.addProperty("cells_compared_with_the_backup", cellsCompared); o.addProperty("cells_different", cellsDifferent); } o.addProperty("wall_clock_s", Math.round((System.nanoTime() - started) / 1e8) / 10.0); return o;
    }

    void writeReport(String name) { try { write(dir.resolve(name + ".json"), GSON.toJson(report())); } catch (IOException e) { EmpiresMod.LOG.error("Report not written", e); } }
    static Predicate<Blueprint.Unit> everything() { return u -> true; }
}
