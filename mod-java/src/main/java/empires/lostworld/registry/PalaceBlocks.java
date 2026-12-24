package empires.lostworld.registry;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.mojang.serialization.MapCodec;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.LinkedHashMap;
import java.util.Map;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.Mirror;
import net.minecraft.world.level.block.Rotation;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.pathfinder.PathComputationType;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Palace furniture, ornaments and building parts. The list, with shape, light and sound of every block, comes from the blueprint folder; see palace_blocks.py there. */
public final class PalaceBlocks {
    /** All blocks by name, in the order of the list. */
    public static final Map<String, PalaceBlock> ALL = new LinkedHashMap<>();

    /** A block that only knows which way its front looks. */
    public static final class PalaceBlock extends HorizontalDirectionalBlock {
        private final MapCodec<PalaceBlock> codec = MapCodec.unit(this);
        private final VoxelShape[] shapes = new VoxelShape[4];
        /** full: an ordinary cube. soft: a carpet or something on the wall that nobody bumps into. cutout: has see-through pixels. */
        public final boolean full, soft, cutout;

        PalaceBlock(Properties p, JsonObject o) {
            super(p);
            full = o.get("full").getAsBoolean(); soft = o.get("soft").getAsBoolean(); cutout = o.get("cutout").getAsBoolean();
            for (int turn = 0; turn < 4; turn++) {
                VoxelShape s = Shapes.empty();
                for (JsonElement e : o.getAsJsonArray("shape")) {
                    JsonArray a = e.getAsJsonArray(); double x0 = a.get(0).getAsDouble(), z0 = a.get(2).getAsDouble(), x1 = a.get(3).getAsDouble(), z1 = a.get(5).getAsDouble();
                    for (int i = 0; i < turn; i++) { double t = x0; x0 = 16 - z1; z1 = x1; x1 = 16 - z0; z0 = t; }
                    s = Shapes.or(s, Block.box(x0, a.get(1).getAsDouble(), z0, x1, a.get(4).getAsDouble(), z1));
                }
                shapes[Direction.from2DDataValue(turn + 2).get2DDataValue()] = s;             // the front looks north without a turn
            }
            registerDefaultState(stateDefinition.any().setValue(FACING, Direction.NORTH));
        }

        @Override protected MapCodec<PalaceBlock> codec() { return codec; }
        @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) { b.add(FACING); }
        @Override public BlockState getStateForPlacement(BlockPlaceContext c) { return defaultBlockState().setValue(FACING, c.getHorizontalDirection().getOpposite()); }
        @Override protected BlockState rotate(BlockState s, Rotation r) { return s.setValue(FACING, r.rotate(s.getValue(FACING))); }
        @Override protected BlockState mirror(BlockState s, Mirror m) { return s.setValue(FACING, m.mirror(s.getValue(FACING))); }
        @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return full ? Shapes.block() : shapes[s.getValue(FACING).get2DDataValue()]; }
        /** Carpets keep their thin collision, so that nothing appears on them at night; pictures and herbs on a wall have none. */
        @Override protected VoxelShape getCollisionShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { VoxelShape v = getShape(s, l, p, c); return soft && v.max(Direction.Axis.Y) > .1 ? Shapes.empty() : v; }
        @Override protected boolean isPathfindable(BlockState s, PathComputationType t) { return soft; }
    }

    /** Registers every block of the list with its item. Call once from the mod initialiser. */
    public static void register() {
        JsonObject list;
        try (InputStream in = PalaceBlocks.class.getResourceAsStream("/data/empires/palace_blocks.json")) {
            if (in == null) throw new IllegalStateException("palace_blocks.json is missing");
            list = JsonParser.parseReader(new InputStreamReader(in, StandardCharsets.UTF_8)).getAsJsonObject().getAsJsonObject("blocks");
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
        for (var e : list.entrySet()) {
            JsonObject o = e.getValue().getAsJsonObject(); int light = o.get("light").getAsInt(); boolean full = o.get("full").getAsBoolean();
            BlockBehaviour.Properties p = BlockBehaviour.Properties.of().strength(1.5F, 4).sound(sound(o.get("sound").getAsString())).lightLevel(s -> light);
            if (!full) p = p.noOcclusion().isValidSpawn(Blocks::never).isRedstoneConductor((s, l, b) -> false).isSuffocating((s, l, b) -> false).isViewBlocking((s, l, b) -> false);
            ResourceLocation id = ResourceLocation.fromNamespaceAndPath("empires", e.getKey()); PalaceBlock block = Registry.register(BuiltInRegistries.BLOCK, id, new PalaceBlock(p, o));
            Registry.register(BuiltInRegistries.ITEM, id, new BlockItem(block, new Item.Properties())); ALL.put(e.getKey(), block);
        }
    }

    private static SoundType sound(String s) {
        return switch (s) { case "stone" -> SoundType.STONE; case "metal" -> SoundType.METAL; case "wool" -> SoundType.WOOL; case "glass" -> SoundType.GLASS; case "grass" -> SoundType.GRASS; default -> SoundType.WOOD; };
    }

    private PalaceBlocks() {}
}
