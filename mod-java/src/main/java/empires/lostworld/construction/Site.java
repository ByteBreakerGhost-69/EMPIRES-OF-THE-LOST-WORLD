package empires.lostworld.construction;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.world.level.block.Rotation;
import net.minecraft.world.level.levelgen.structure.BoundingBox;

/** Where a blueprint stands: the north-west corner of its footprint at courtyard height, and a quarter turn. */
public record Site(int x, int courtY, int z, Rotation rotation) {
    public int width(Blueprint b) { return turned() ? b.sizeZ : b.sizeX; }
    public int depth(Blueprint b) { return turned() ? b.sizeX : b.sizeZ; }
    private boolean turned() { return rotation == Rotation.CLOCKWISE_90 || rotation == Rotation.COUNTERCLOCKWISE_90; }

    /** World position of a packed blueprint cell. */
    public BlockPos.MutableBlockPos at(Blueprint b, int cell, BlockPos.MutableBlockPos out) { return at(b, Blueprint.x(cell), Blueprint.y(cell), Blueprint.z(cell), out); }

    public BlockPos.MutableBlockPos at(Blueprint b, int lx, int ly, int lz, BlockPos.MutableBlockPos out) {
        int px, pz;
        switch (rotation) {
            case CLOCKWISE_90 -> { px = b.sizeZ - 1 - lz; pz = lx; }
            case CLOCKWISE_180 -> { px = b.sizeX - 1 - lx; pz = b.sizeZ - 1 - lz; }
            case COUNTERCLOCKWISE_90 -> { px = lz; pz = b.sizeX - 1 - lx; }
            default -> { px = lx; pz = lz; }
        }
        return out.set(x + px, courtY + ly - Blueprint.COURT, z + pz);
    }

    /** The world columns, as packed x and z, that the blueprint really builds in or clears. Rows that it leaves untouched for a neighbour are not among them. */
    public long[] columns(Blueprint b) {
        BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos(); long[] out = new long[b.columns.length];
        for (int i = 0; i < out.length; i++) { at(b, b.columns[i], p); out[i] = net.minecraft.world.level.ChunkPos.asLong(p.getX(), p.getZ()); } return out;
    }

    public Direction facing(String blueprintFacing) { return rotation.rotate(Direction.byName(blueprintFacing)); }
    public Rotation back() { return rotation == Rotation.CLOCKWISE_90 ? Rotation.COUNTERCLOCKWISE_90 : rotation == Rotation.COUNTERCLOCKWISE_90 ? Rotation.CLOCKWISE_90 : rotation; }
    public BoundingBox box(Blueprint b) { return new BoundingBox(x, courtY + b.minY - Blueprint.COURT, z, x + width(b) - 1, courtY + b.maxY - 1 - Blueprint.COURT, z + depth(b) - 1); }
}
