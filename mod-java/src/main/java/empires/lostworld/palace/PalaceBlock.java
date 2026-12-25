package empires.lostworld.palace;

import com.mojang.serialization.MapCodec;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.DyeColor;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.Containers;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.BedBlock;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.EntityBlock;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.Mirror;
import net.minecraft.world.level.block.RenderShape;
import net.minecraft.world.level.block.Rotation;
import net.minecraft.world.level.block.entity.AbstractFurnaceBlockEntity;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityTicker;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.level.pathfinder.PathComputationType;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/** One piece of the palace. It knows which way its front looks and, depending on its use, whether it is lit, open or how much is left on it. */
public class PalaceBlock extends HorizontalDirectionalBlock {
    public static final BooleanProperty LIT = BlockStateProperties.LIT, OPEN = BlockStateProperties.OPEN;
    /** What is left on a plate, or how far a game of go has come. */
    public static final IntegerProperty SERVINGS = IntegerProperty.create("servings", 0, 3);
    /** The properties are asked for inside the constructor of Block, before any field of this class is set. */
    private static PalaceBlocks.Info building;

    private final MapCodec<PalaceBlock> codec = MapCodec.unit(this);
    public final PalaceBlocks.Info info;

    static Block create(Properties p, PalaceBlocks.Info i) {
        building = i;
        return switch (i.use()) { case "bed" -> new Bed(p, i); case "chest", "cook", "table", "mirror" -> new WithEntity(p, i); default -> new PalaceBlock(p, i); };
    }

    protected PalaceBlock(Properties p, PalaceBlocks.Info i) {
        super(p); info = i; BlockState s = stateDefinition.any().setValue(FACING, Direction.NORTH);
        if (s.hasProperty(LIT)) s = s.setValue(LIT, !i.is("cook"));
        if (s.hasProperty(OPEN)) s = s.setValue(OPEN, !i.is("window") && !i.is("robe"));
        if (s.hasProperty(SERVINGS)) s = s.setValue(SERVINGS, 3);
        registerDefaultState(s);
    }

    @Override protected MapCodec<? extends HorizontalDirectionalBlock> codec() { return codec; }
    @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) {
        b.add(FACING);
        switch (building.use()) { case "light", "incense", "cook" -> b.add(LIT); case "door", "curtain", "screen", "window", "robe" -> b.add(OPEN); case "eat", "go" -> b.add(SERVINGS); default -> {} }
    }

    @Override public BlockState getStateForPlacement(BlockPlaceContext c) {
        BlockState s = defaultBlockState().setValue(FACING, c.getHorizontalDirection().getOpposite());
        return info.is("door") && !leaf() ? s.setValue(OPEN, false) : s;                       // a door panel that was placed open could not be seen
    }

    /** The folded leaves beside an opening; the other door blocks are the panels inside it. */
    private boolean leaf() { return info.name().contains("leaf"); }
    @Override protected BlockState rotate(BlockState s, Rotation r) { return s.setValue(FACING, r.rotate(s.getValue(FACING))); }
    @Override protected BlockState mirror(BlockState s, Mirror m) { return s.setValue(FACING, m.mirror(s.getValue(FACING))); }

    @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) {
        if (info.full()) return Shapes.block();
        if (info.is("door") && s.getValue(OPEN) != leaf()) return Shapes.empty();
        return (info.folded() != null && !s.getValue(OPEN) ? info.folded() : info.shape())[s.getValue(FACING).get2DDataValue()];
    }

    /** Carpets keep their thin collision, so that nothing appears on them at night; pictures and herbs on a wall have none. */
    @Override protected VoxelShape getCollisionShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { VoxelShape v = getShape(s, l, p, c); return info.soft() && v.max(Direction.Axis.Y) > .1 ? Shapes.empty() : v; }
    @Override protected boolean isPathfindable(BlockState s, PathComputationType t) { return info.soft() || info.is("door") && s.getValue(OPEN) != leaf(); }

    @Override protected ItemInteractionResult useItemOn(ItemStack held, BlockState s, Level l, BlockPos p, Player who, InteractionHand hand, BlockHitResult hit) { return PalaceUse.withItem(info, held, s, l, p, who, hand); }
    @Override protected InteractionResult useWithoutItem(BlockState s, Level l, BlockPos p, Player who, BlockHitResult hit) {
        if (info.use().isEmpty()) return InteractionResult.PASS;
        if (l instanceof ServerLevel server) PalaceUse.plain(info, s, server, p, who, hit);
        return InteractionResult.sidedSuccess(l.isClientSide);
    }

    /** Servants bring new dishes after a while; a door that a character opened closes again. */
    @Override protected void tick(BlockState s, ServerLevel l, BlockPos p, RandomSource r) { if (info.is("eat")) l.setBlock(p, s.setValue(SERVINGS, 3), 3); else if (info.is("door")) PalaceUse.closeAgain(l, p); }

    @Override public void animateTick(BlockState s, Level l, BlockPos p, RandomSource r) {
        if (!s.hasProperty(LIT) || !s.getValue(LIT)) return; double x = p.getX() + .35 + r.nextDouble() * .3, z = p.getZ() + .35 + r.nextDouble() * .3;
        if (info.is("incense") && r.nextInt(2) == 0) l.addParticle(ParticleTypes.CAMPFIRE_COSY_SMOKE, x, p.getY() + 1.1, z, 0, .02, 0);
        if (info.is("cook")) { l.addParticle(ParticleTypes.SMOKE, x, p.getY() + 1.1, z, 0, .03, 0); l.addParticle(ParticleTypes.FLAME, x, p.getY() + .95, z, 0, .01, 0); }
        if (info.name().equals("charcoal_brazier") && r.nextInt(3) == 0) l.addParticle(ParticleTypes.SMALL_FLAME, x, p.getY() + .6, z, 0, .01, 0);
    }

    /** Pieces that keep something: cabinets, stoves, tables, and mirrors, which the client has to find. */
    static final class WithEntity extends PalaceBlock implements EntityBlock {
        WithEntity(Properties p, PalaceBlocks.Info i) { super(p, i); }
        @Override public BlockEntity newBlockEntity(BlockPos p, BlockState s) { return switch (info.use()) { case "chest" -> new PalaceEntities.Cabinet(p, s); case "cook" -> new PalaceEntities.Stove(p, s); case "table" -> new PalaceEntities.Table(p, s); default -> new PalaceEntities.Looking(p, s); }; }
        @Override public <T extends BlockEntity> BlockEntityTicker<T> getTicker(Level l, BlockState s, BlockEntityType<T> t) { return l.isClientSide || t != PalaceEntities.STOVE ? null : (level, pos, state, e) -> AbstractFurnaceBlockEntity.serverTick(level, pos, state, (AbstractFurnaceBlockEntity) e); }
        @Override protected void onRemove(BlockState s, Level l, BlockPos p, BlockState next, boolean moved) { Containers.dropContentsOnDestroy(s, next, l, p); super.onRemove(s, l, p, next, moved); }
    }

    /** A real bed: sleeping, waking and coming back after death are those of Minecraft. By day, or when sneaking, it is a place to sit. */
    static final class Bed extends BedBlock {
        private final PalaceBlocks.Info info;
        Bed(Properties p, PalaceBlocks.Info i) { super(DyeColor.RED, p); info = i; }
        @Override public RenderShape getRenderShape(BlockState s) { return RenderShape.MODEL; }
        @Override public BlockEntity newBlockEntity(BlockPos p, BlockState s) { return null; }
        @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return info.shape()[0]; }
        @Override protected InteractionResult useWithoutItem(BlockState s, Level l, BlockPos p, Player who, BlockHitResult hit) {
            boolean night = !l.isDay() || l.isThundering();
            if (l.isClientSide) return InteractionResult.CONSUME;
            if (night && !who.isSecondaryUseActive()) return super.useWithoutItem(s, l, p, who, hit);
            SeatEntity.sit((ServerLevel) l, p, s.getValue(FACING).getOpposite(), 11, who); return InteractionResult.SUCCESS;
        }
    }
}
