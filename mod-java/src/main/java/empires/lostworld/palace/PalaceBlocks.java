package empires.lostworld.palace;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import net.fabricmc.fabric.api.registry.LandPathNodeTypesRegistry;
import net.minecraft.core.Direction;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.BedItem;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.Property;
import net.minecraft.world.level.pathfinder.PathType;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Palace furniture, ornaments and building parts. The list, with shape, light, sound and use of every block, comes from the blueprint folder; see palace_blocks.py there. */
public final class PalaceBlocks {
    /**
     * What the list says about one block. use: what a right click does, see {@link PalaceUse}; size: slots or seat height; topic: what there is to read.
     * full: an ordinary cube. soft: a carpet or something on the wall that nobody bumps into. cutout: has see-through pixels.
     */
    public record Info(String name, String use, int size, String topic, int light, boolean full, boolean soft, boolean cutout, VoxelShape[] shape, VoxelShape[] folded) {
        public boolean is(String kind) { return use.equals(kind); }
    }

    /** All blocks by name, in the order of the list. */
    public static final Map<String, Block> ALL = new LinkedHashMap<>();
    private static final Map<Block, Info> INFO = new LinkedHashMap<>();
    /** Properties that change when somebody uses a block. The building is still the same building. */
    private static final List<Property<?>> USED = List.of(BlockStateProperties.LIT, BlockStateProperties.OPEN, PalaceBlock.SERVINGS, BlockStateProperties.OCCUPIED);

    public static Info info(Block b) { return INFO.get(b); }
    public static boolean is(BlockState s, String use) { Info i = INFO.get(s.getBlock()); return i != null && i.is(use); }

    /** True when both states are the same piece of the palace and differ at most in how it is being used: a lamp that is out, a door that is closed, another scroll on the same nail. */
    public static boolean sameApartFromUse(BlockState a, BlockState b) {
        if (a == b) return true;
        if (is(a, "picture") && is(b, "picture")) return a.getValue(PalaceBlock.FACING) == b.getValue(PalaceBlock.FACING);
        if (a.getBlock() != b.getBlock() || !INFO.containsKey(a.getBlock())) return false;
        for (Property<?> p : a.getProperties()) if (!USED.contains(p) && !a.getValue(p).equals(b.getValue(p))) return false;
        return true;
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
            JsonObject o = e.getValue().getAsJsonObject(); String[] use = (o.get("use").getAsString() + ":").split(":", 3); boolean number = !use[1].isEmpty() && Character.isDigit(use[1].charAt(0));
            Info i = new Info(e.getKey(), use[0], number ? Integer.parseInt(use[1]) : 0, number ? "" : use[1], o.get("light").getAsInt(), o.get("full").getAsBoolean(), o.get("soft").getAsBoolean(), o.get("cutout").getAsBoolean(), shapes(o.getAsJsonArray("shape")), o.has("folded") ? shapes(o.getAsJsonArray("folded")) : null);
            BlockBehaviour.Properties p = BlockBehaviour.Properties.of().strength(1.5F, 4).sound(sound(o.get("sound").getAsString())).lightLevel(s -> !s.hasProperty(BlockStateProperties.LIT) || s.getValue(BlockStateProperties.LIT) ? i.light : 0);
            if (!i.full) p = p.noOcclusion().isValidSpawn(Blocks::never).isRedstoneConductor((s, l, b) -> false).isSuffocating((s, l, b) -> false).isViewBlocking((s, l, b) -> false);
            ResourceLocation id = ResourceLocation.fromNamespaceAndPath("empires", e.getKey()); Block block = Registry.register(BuiltInRegistries.BLOCK, id, PalaceBlock.create(p, i));
            Registry.register(BuiltInRegistries.ITEM, id, i.is("bed") ? new BedItem(block, new Item.Properties().stacksTo(1)) : new BlockItem(block, new Item.Properties())); ALL.put(e.getKey(), block); INFO.put(block, i);
        }
    }

    /** For the path finder a closed palace door is a closed wooden door: those who can open doors plan their way through it, all others go around. */
    public static void registerDoors() {
        for (Block b : ALL.values()) if (INFO.get(b).is("door")) LandPathNodeTypesRegistry.register(b, (s, beside) -> !beside && PalaceUse.closedDoor(s) ? PathType.DOOR_WOOD_CLOSED : null);
    }

    /** The shape for each direction, by its number; the list gives it with the front to the north. */
    private static VoxelShape[] shapes(JsonArray list) {
        VoxelShape[] out = new VoxelShape[4];
        for (int turn = 0; turn < 4; turn++) {
            VoxelShape s = Shapes.empty();
            for (JsonElement e : list) {
                JsonArray a = e.getAsJsonArray(); double x0 = a.get(0).getAsDouble(), z0 = a.get(2).getAsDouble(), x1 = a.get(3).getAsDouble(), z1 = a.get(5).getAsDouble();
                for (int i = 0; i < turn; i++) { double t = x0; x0 = 16 - z1; z1 = x1; x1 = 16 - z0; z0 = t; }
                s = Shapes.or(s, Block.box(x0, a.get(1).getAsDouble(), z0, x1, a.get(4).getAsDouble(), z1));
            }
            out[Direction.from2DDataValue(turn + 2).get2DDataValue()] = s;
        }
        return out;
    }

    private static SoundType sound(String s) {
        return switch (s) { case "stone" -> SoundType.STONE; case "metal" -> SoundType.METAL; case "wool" -> SoundType.WOOL; case "glass" -> SoundType.GLASS; case "grass" -> SoundType.GRASS; default -> SoundType.WOOD; };
    }

    private PalaceBlocks() {}
}
