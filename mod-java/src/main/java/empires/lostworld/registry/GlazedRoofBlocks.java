package empires.lostworld.registry;

import com.mojang.serialization.MapCodec;
import java.util.Map;
import java.util.function.Function;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.StringRepresentable;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.Mirror;
import net.minecraft.world.level.block.Rotation;
import net.minecraft.world.level.block.SlabBlock;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.StairBlock;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.EnumProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.level.material.MapColor;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/** The yellow glazed roof tile family of the Jingren Gong blueprint. Every piece turns and mirrors with a structure. */
public final class GlazedRoofBlocks {
    public enum EaveShape implements StringRepresentable { STRAIGHT, OUTER; @Override public String getSerializedName() { return name().toLowerCase(java.util.Locale.ROOT); } }
    public enum Profile implements StringRepresentable { STAIRS, LOWER, UPPER; @Override public String getSerializedName() { return name().toLowerCase(java.util.Locale.ROOT); } }
    public enum Corner implements StringRepresentable {
        NE, SE, SW, NW;                                                         // clockwise, so that a quarter turn is the next one
        Corner turn(Rotation r) { return values()[(ordinal() + r.ordinal()) % 4]; }
        Corner flip(Mirror m) { return m == Mirror.NONE ? this : m == Mirror.LEFT_RIGHT ? values()[ordinal() ^ 1] : values()[3 - ordinal()]; }
        @Override public String getSerializedName() { return name().toLowerCase(java.util.Locale.ROOT); }
    }

    public static final EnumProperty<Direction.Axis> AXIS = BlockStateProperties.HORIZONTAL_AXIS;
    public static final EnumProperty<Profile> PROFILE = EnumProperty.create("profile", Profile.class);
    private static final VoxelShape LOW = Block.box(0, 0, 0, 16, 8, 16);

    private static BlockBehaviour.Properties props() {
        return BlockBehaviour.Properties.of().mapColor(MapColor.GOLD).strength(1.8F, 6.0F).sound(SoundType.DEEPSLATE_TILES).requiresCorrectToolForDrops().isValidSpawn(Blocks::never);
    }

    private static BlockState turnAxis(BlockState s, Rotation r) {
        return r == Rotation.CLOCKWISE_90 || r == Rotation.COUNTERCLOCKWISE_90 ? s.setValue(AXIS, s.getValue(AXIS) == Direction.Axis.X ? Direction.Axis.Z : Direction.Axis.X) : s;
    }

    public static class GlazedTileBlock extends Block {
        public GlazedTileBlock(Properties p) { super(p); registerDefaultState(stateDefinition.any().setValue(AXIS, Direction.Axis.X)); }
        @Override protected BlockState rotate(BlockState s, Rotation r) { return turnAxis(s, r); }
        @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) { b.add(AXIS); }
        @Override public BlockState getStateForPlacement(BlockPlaceContext c) { return defaultBlockState().setValue(AXIS, c.getHorizontalDirection().getAxis()); }
    }

    public static class GlazedTileSlabBlock extends SlabBlock {
        public GlazedTileSlabBlock(Properties p) { super(p); registerDefaultState(defaultBlockState().setValue(AXIS, Direction.Axis.X)); }
        @Override protected BlockState rotate(BlockState s, Rotation r) { return turnAxis(s, r); }
        @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) { super.createBlockStateDefinition(b); b.add(AXIS); }
        @Override public BlockState getStateForPlacement(BlockPlaceContext c) {
            BlockState s = super.getStateForPlacement(c);
            return s == null || c.getLevel().getBlockState(c.getClickedPos()).is(this) ? s : s.setValue(AXIS, c.getHorizontalDirection().getAxis());
        }
    }

    public static class GlazedRidgeBlock extends GlazedTileBlock {
        private static final VoxelShape X = Block.box(0, 0, 4, 16, 14, 12), Z = Block.box(4, 0, 0, 12, 14, 16);
        public GlazedRidgeBlock(Properties p) { super(p); }
        @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return s.getValue(AXIS) == Direction.Axis.X ? X : Z; }
    }

    /** Shared base of the pieces that face one of four directions. */
    public abstract static class Facing extends HorizontalDirectionalBlock {
        protected Facing(Properties p) { super(p); }
        @Override protected BlockState rotate(BlockState s, Rotation r) { return s.setValue(FACING, r.rotate(s.getValue(FACING))); }
        @Override protected BlockState mirror(BlockState s, Mirror m) { return s.setValue(FACING, m.mirror(s.getValue(FACING))); }
        @Override public BlockState getStateForPlacement(BlockPlaceContext c) { return defaultBlockState().setValue(FACING, c.getHorizontalDirection()); }
    }

    public static class GlazedEaveBlock extends Facing {
        public static final MapCodec<GlazedEaveBlock> CODEC = simpleCodec(GlazedEaveBlock::new);
        public static final EnumProperty<EaveShape> SHAPE = EnumProperty.create("shape", EaveShape.class);
        public GlazedEaveBlock(Properties p) { super(p); registerDefaultState(stateDefinition.any().setValue(FACING, Direction.SOUTH).setValue(SHAPE, EaveShape.STRAIGHT)); }
        @Override protected MapCodec<GlazedEaveBlock> codec() { return CODEC; }
        /** An outer corner lies between its direction and the next one clockwise, so a mirror image starts from that other side. */
        @Override protected BlockState mirror(BlockState s, Mirror m) { return m == Mirror.NONE ? s : s.setValue(FACING, m.mirror(s.getValue(SHAPE) == EaveShape.OUTER ? s.getValue(FACING).getClockWise() : s.getValue(FACING))); }
        @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) { b.add(FACING, SHAPE); }
        @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return LOW; }
    }

    public static class GlazedRidgeEndBlock extends Facing {
        public static final MapCodec<GlazedRidgeEndBlock> CODEC = simpleCodec(GlazedRidgeEndBlock::new);
        private static final VoxelShape SHAPE = Block.box(3, 0, 3, 13, 16, 13);
        public GlazedRidgeEndBlock(Properties p) { super(p); registerDefaultState(stateDefinition.any().setValue(FACING, Direction.WEST)); }
        @Override protected MapCodec<GlazedRidgeEndBlock> codec() { return CODEC; }
        @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) { b.add(FACING); }
        @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return SHAPE; }
    }

    public static class GlazedSlopeRidgeBlock extends Facing {
        public static final MapCodec<GlazedSlopeRidgeBlock> CODEC = simpleCodec(GlazedSlopeRidgeBlock::new);
        private static final VoxelShape NS = Block.box(5, 0, 0, 11, 6, 16), WE = Block.box(0, 0, 5, 16, 6, 11);
        public GlazedSlopeRidgeBlock(Properties p) { super(p); registerDefaultState(stateDefinition.any().setValue(FACING, Direction.NORTH).setValue(PROFILE, Profile.STAIRS)); }
        @Override protected MapCodec<GlazedSlopeRidgeBlock> codec() { return CODEC; }
        @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) { b.add(FACING, PROFILE); }
        @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return s.getValue(FACING).getAxis() == Direction.Axis.Z ? NS : WE; }
    }

    public static class GlazedHipRidgeBlock extends Block {
        public static final EnumProperty<Corner> CORNER = EnumProperty.create("corner", Corner.class);
        public static final IntegerProperty FIGURE = IntegerProperty.create("figure", 0, 5);
        private static final VoxelShape SHAPE = Block.box(4, 0, 4, 12, 7, 12);
        @Override protected BlockState rotate(BlockState s, Rotation r) { return s.setValue(CORNER, s.getValue(CORNER).turn(r)); }
        @Override protected BlockState mirror(BlockState s, Mirror m) { return s.setValue(CORNER, s.getValue(CORNER).flip(m)); }
        public GlazedHipRidgeBlock(Properties p) { super(p); registerDefaultState(stateDefinition.any().setValue(CORNER, Corner.NE).setValue(FIGURE, 0).setValue(PROFILE, Profile.STAIRS)); }
        @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) { b.add(CORNER, FIGURE, PROFILE); }
        @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return SHAPE; }
    }

    public static final Map<String, Function<Block, Block>> FAMILY = new java.util.LinkedHashMap<>();
    static {
        FAMILY.put("tile", b -> new GlazedTileBlock(props()));
        FAMILY.put("tile_stairs", b -> new StairBlock(b.defaultBlockState(), props()));
        FAMILY.put("tile_slab", b -> new GlazedTileSlabBlock(props()));
        FAMILY.put("eave", b -> new GlazedEaveBlock(props()));
        FAMILY.put("ridge", b -> new GlazedRidgeBlock(props().noOcclusion()));
        FAMILY.put("ridge_end", b -> new GlazedRidgeEndBlock(props().noOcclusion()));
        FAMILY.put("slope_ridge", b -> new GlazedSlopeRidgeBlock(props().noOcclusion()));
        FAMILY.put("hip_ridge", b -> new GlazedHipRidgeBlock(props().noOcclusion()));
    }

    /** Registers the blocks and their items. Call once from the mod initialiser. */
    public static void register() {
        Block base = null;
        for (var e : FAMILY.entrySet()) {
            ResourceLocation id = ResourceLocation.fromNamespaceAndPath("empires", "yellow_glazed_" + e.getKey());
            Block block = Registry.register(BuiltInRegistries.BLOCK, id, e.getValue().apply(base));
            if (base == null) base = block;
            Registry.register(BuiltInRegistries.ITEM, id, new BlockItem(block, new Item.Properties()));
        }
    }

    /** The registered blocks, in the order of the specification. */
    public static java.util.List<Block> all() {
        return FAMILY.keySet().stream().map(n -> BuiltInRegistries.BLOCK.get(ResourceLocation.fromNamespaceAndPath("empires", "yellow_glazed_" + n))).toList();
    }

    private GlazedRoofBlocks() {}
}
