package empires.lostworld.construction;

import net.minecraft.world.level.levelgen.structure.BoundingBox;
import java.util.Set;
import java.util.HashSet;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.BlockTags;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.decoration.ArmorStand;
import net.minecraft.world.entity.decoration.HangingEntity;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.phys.AABB;

/** What already stands on the site. Anything that is not air, plants or natural ground counts as a conflict. */
public final class Survey {
    public final Blueprint blueprint;
    public final Site site;
    public final Snapshot snapshot;
    public final String code;
    /** Cells that already hold the right block, are free, are natural ground at or below the court, or are ground above the court that would be cut away. */
    public int same, free, ground, cut;
    public int conflicts;
    public final List<String> examples = new ArrayList<>();
    /** Columns whose ground does not end at the court: too low or under water, too high, or with a hollow below. Two columns around the site count as well. */
    public int low, high, hollow;
    public final List<String> unevenAt = new ArrayList<>();
    /** Columns that another building of this world already uses, and the first of them. */
    public int overlapping;
    public String overlapWith = "";
    private static final int EDGE = 2;

    Survey(Blueprint b, Site s, Snapshot snap, ServerLevel level, Map<Long, String> taken) {
        blueprint = b; site = s; snapshot = snap;
        BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos(); Set<Long> right = new HashSet<>();
        for (Blueprint.Unit u : b.units) for (int i = 0; i < u.cells().length; i++) {
            BlockState now = snap.at(s.at(b, u.cells()[i], p)), want = u.states()[i].rotate(s.rotation());
            if (now == want && snap.entityAt(p) == null) { same++; if (!now.isAir() || p.getY() <= s.courtY()) right.add(p.asLong()); }
            else if (free(now)) free++;
            else if (natural(now)) { if (p.getY() > s.courtY()) cut++; else ground++; }
            else conflict(p.toShortString() + " " + BuiltInRegistries.BLOCK.getKey(now.getBlock()));
        }
        for (Entity e : level.getEntities((Entity) null, AABB.of(s.box(b)), e -> e instanceof HangingEntity || e instanceof ArmorStand)) conflict(e.blockPosition().toShortString() + " " + BuiltInRegistries.ENTITY_TYPE.getKey(e.getType()));
        for (long c : s.columns(b)) if (taken.containsKey(c) && overlapping++ == 0) overlapWith = taken.get(c) + " at " + ChunkPos.getX(c) + " " + ChunkPos.getZ(c);
        ground(snap, level, right, taken);
        code = Blueprint.sha((b.sha256 + s + level.dimension().location() + snap.digest()).getBytes(StandardCharsets.UTF_8)).substring(0, 8);
    }

    /** The ground must end exactly at the court, with solid earth below it. What already is as in the blueprint, and what is counted as a conflict, is left out here. */
    private void ground(Snapshot snap, ServerLevel level, Set<Long> right, Map<Long, String> taken) {
        BoundingBox b = snap.box; int top = site.courtY(); BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos();
        for (int x = b.minX() - EDGE; x <= b.maxX() + EDGE; x++) for (int z = b.minZ() - EDGE; z <= b.maxZ() + EDGE; z++) {
            boolean inside = x >= b.minX() && x <= b.maxX() && z >= b.minZ() && z <= b.maxZ(); String why = null; if (taken.containsKey(ChunkPos.asLong(x, z))) continue;          // the floor of a neighbour is not ground
            for (int y = top; y >= (inside ? b.minY() : top) && why == null; y--) { BlockState s = inside ? snap.at(p.set(x, y, z)) : level.getBlockState(p.set(x, y, z)); if ((free(s) || !s.getFluidState().isEmpty()) && !right.contains(p.asLong())) { if (y == top) { low++; why = s.getFluidState().isEmpty() ? "low" : "water"; } else { hollow++; why = "hollow"; } } }
            for (int y = top + 1; y <= (inside ? b.maxY() : top + 1) && why == null; y++) { BlockState s = inside ? snap.at(p.set(x, y, z)) : level.getBlockState(p.set(x, y, z)); if (natural(s) && !right.contains(p.asLong())) { high++; why = "high"; } }
            if (why != null && unevenAt.size() < 5) unevenAt.add(why + " " + p.getX() + " " + p.getY() + " " + p.getZ());
        }
    }

    public boolean even() { return low + high + hollow == 0; }

    private void conflict(String what) { conflicts++; if (examples.size() < 10) examples.add(what); }

    /** Air, or something that gives way when a player builds there. Water and lava do not count as free. */
    static boolean free(BlockState s) { return s.isAir() || s.canBeReplaced() && s.getFluidState().isEmpty(); }
    static boolean natural(BlockState s) { return !s.hasBlockEntity() && (s.is(BlockTags.DIRT) || s.is(BlockTags.BASE_STONE_OVERWORLD) || s.is(BlockTags.SAND) || s.is(Blocks.GRAVEL) || s.is(Blocks.CLAY) || s.is(Blocks.SANDSTONE)); }
    /** Grass and dirt turn into each other by themselves. */
    static boolean drift(BlockState a, BlockState b) { return (a.is(Blocks.GRASS_BLOCK) || a.is(Blocks.DIRT)) && (b.is(Blocks.GRASS_BLOCK) || b.is(Blocks.DIRT)); }
}
