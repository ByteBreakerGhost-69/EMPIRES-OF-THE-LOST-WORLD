package empires.lostworld.construction;

import java.io.BufferedOutputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.io.OutputStream;
import java.nio.channels.Channels;
import java.nio.channels.FileChannel;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.nio.file.StandardOpenOption;
import java.security.MessageDigest;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HexFormat;
import java.util.List;
import java.util.Map;
import java.util.zip.GZIPOutputStream;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.nbt.IntArrayTag;
import net.minecraft.nbt.ListTag;
import net.minecraft.nbt.NbtAccounter;
import net.minecraft.nbt.NbtIo;
import net.minecraft.nbt.NbtUtils;
import net.minecraft.nbt.Tag;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.structure.BoundingBox;

/** The original blocks and block entities of a box of the world, and the file that keeps them. The box is read in small steps and written once, complete. */
public final class Snapshot {
    public final BoundingBox box;
    private final int[] states;
    private final List<BlockState> palette = new ArrayList<>();
    private final Map<BlockState, Integer> index = new HashMap<>();
    private final Map<Integer, CompoundTag> entities = new HashMap<>();
    private int next;

    public Snapshot(BoundingBox box) { this.box = box; states = new int[box.getXSpan() * box.getYSpan() * box.getZSpan()]; }

    private int cell(BlockPos p) { return ((p.getY() - box.minY()) * box.getZSpan() + p.getZ() - box.minZ()) * box.getXSpan() + p.getX() - box.minX(); }
    private BlockPos pos(int i) { int xs = box.getXSpan(), zs = box.getZSpan(); return new BlockPos(box.minX() + i % xs, box.minY() + i / xs / zs, box.minZ() + i / xs % zs); }
    public int size() { return states.length; }
    public int read() { return next; }
    public BlockState at(BlockPos p) { return palette.get(states[cell(p)]); }
    public CompoundTag entityAt(BlockPos p) { return entities.get(cell(p)); }
    public int entityCount() { return entities.size(); }

    /** Reads on until the time is used up. True when the whole box has been read. */
    public boolean readFrom(ServerLevel level, long deadline) {
        while (next < states.length) {
            if ((next & 255) == 0 && System.nanoTime() > deadline) return false;
            BlockPos p = pos(next); BlockState s = level.getBlockState(p); Integer k = index.get(s);
            if (k == null) { index.put(s, k = palette.size()); palette.add(s); }
            states[next] = k;
            if (s.hasBlockEntity()) { BlockEntity e = level.getBlockEntity(p); if (e != null) entities.put(next, e.saveWithFullMetadata(level.registryAccess())); }
            next++;
        }
        return true;
    }

    public String digest() {
        MessageDigest d = Blueprint.sha(); List<byte[]> names = palette.stream().map(s -> (s + ";").getBytes(StandardCharsets.UTF_8)).toList();
        for (int i = 0; i < states.length; i++) { d.update(names.get(states[i])); CompoundTag e = entities.get(i); if (e != null) d.update(e.toString().getBytes(StandardCharsets.UTF_8)); }
        return HexFormat.of().formatHex(d.digest());
    }

    /** Writes a temporary file, forces it to the disk, reads it back and only then gives it its name. */
    public void write(Path file) throws IOException {
        CompoundTag t = new CompoundTag(); t.put("box", new IntArrayTag(new int[] {box.minX(), box.minY(), box.minZ(), box.maxX(), box.maxY(), box.maxZ()}));
        ListTag p = new ListTag(); palette.forEach(s -> p.add(NbtUtils.writeBlockState(s))); t.put("palette", p); t.put("states", new IntArrayTag(states));
        ListTag l = new ListTag(); entities.forEach((i, e) -> { CompoundTag c = new CompoundTag(); c.putInt("cell", i); c.put("nbt", e); l.add(c); }); t.put("block_entities", l); t.putString("digest", digest());
        Path part = file.resolveSibling(file.getFileName() + ".part");
        try (FileChannel ch = FileChannel.open(part, StandardOpenOption.CREATE, StandardOpenOption.TRUNCATE_EXISTING, StandardOpenOption.WRITE)) {
            OutputStream raw = Channels.newOutputStream(ch); DataOutputStream out = new DataOutputStream(new BufferedOutputStream(new GZIPOutputStream(raw))); NbtIo.write(t, out); out.flush();
            out.close();
        }
        try (FileChannel ch = FileChannel.open(part, StandardOpenOption.WRITE)) { ch.force(true); }
        if (!load(part).digest().equals(digest())) throw new IOException("the backup file does not read back as written");
        Files.move(part, file, StandardCopyOption.ATOMIC_MOVE, StandardCopyOption.REPLACE_EXISTING);
    }

    public static Snapshot load(Path file) throws IOException {
        CompoundTag t = NbtIo.readCompressed(file, NbtAccounter.unlimitedHeap()); int[] b = t.getIntArray("box");
        if (b.length != 6) throw new IOException("not a backup file: " + file.getFileName());
        Snapshot s = new Snapshot(new BoundingBox(b[0], b[1], b[2], b[3], b[4], b[5])); int[] states = t.getIntArray("states"); ListTag p = t.getList("palette", Tag.TAG_COMPOUND);
        if (states.length != s.states.length) throw new IOException("the backup file is incomplete");
        for (int i = 0; i < p.size(); i++) s.palette.add(NbtUtils.readBlockState(BuiltInRegistries.BLOCK.asLookup(), p.getCompound(i)));
        System.arraycopy(states, 0, s.states, 0, states.length); s.next = states.length;
        for (Tag e : t.getList("block_entities", Tag.TAG_COMPOUND)) s.entities.put(((CompoundTag) e).getInt("cell"), ((CompoundTag) e).getCompound("nbt"));
        if (!s.digest().equals(t.getString("digest"))) throw new IOException("the backup file is damaged");
        return s;
    }
}
