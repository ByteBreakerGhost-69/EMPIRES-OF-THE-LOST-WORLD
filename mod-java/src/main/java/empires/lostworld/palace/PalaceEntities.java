package empires.lostworld.palace;

import empires.lostworld.EmpiresMod;
import java.util.List;
import java.util.Map;
import net.minecraft.Util;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Holder;
import net.minecraft.core.HolderLookup;
import net.minecraft.core.NonNullList;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.protocol.Packet;
import net.minecraft.network.protocol.game.ClientGamePacketListener;
import net.minecraft.network.protocol.game.ClientboundBlockEntityDataPacket;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.ContainerHelper;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;
import net.minecraft.world.entity.player.Inventory;
import net.minecraft.world.inventory.AbstractContainerMenu;
import net.minecraft.world.inventory.ChestMenu;
import net.minecraft.world.inventory.MenuType;
import net.minecraft.world.inventory.SmokerMenu;
import net.minecraft.world.item.ArmorItem;
import net.minecraft.world.item.ArmorMaterial;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.crafting.Ingredient;
import net.minecraft.world.item.crafting.RecipeType;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.entity.AbstractFurnaceBlockEntity;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.entity.RandomizableContainerBlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.ticks.ContainerSingleItem;

/** What the pieces of the palace remember, the seat, and the robe that can be worn. */
public final class PalaceEntities {
    public static final BlockEntityType<Cabinet> CABINET = type("palace_cabinet", Cabinet::new, "chest");
    public static final BlockEntityType<Stove> STOVE = type("palace_stove", Stove::new, "cook");
    public static final BlockEntityType<Table> TABLE = type("palace_table", Table::new, "table");
    public static final BlockEntityType<Looking> MIRROR = type("palace_mirror", Looking::new, "mirror");
    public static final EntityType<SeatEntity> SEAT = Registry.register(BuiltInRegistries.ENTITY_TYPE, EmpiresMod.id("seat"), EntityType.Builder.<SeatEntity>of(SeatEntity::new, MobCategory.MISC).sized(.1F, .01F).clientTrackingRange(8).updateInterval(20).noSave().noSummon().build());
    private static final Holder<ArmorMaterial> SILK = Registry.registerForHolder(BuiltInRegistries.ARMOR_MATERIAL, EmpiresMod.id("dragon_robe"), new ArmorMaterial(Util.make(new java.util.EnumMap<>(ArmorItem.Type.class), m -> { for (ArmorItem.Type t : ArmorItem.Type.values()) m.put(t, 1); }), 25, SoundEvents.ARMOR_EQUIP_LEATHER, () -> Ingredient.of(Items.YELLOW_WOOL), List.of(new ArmorMaterial.Layer(EmpiresMod.id("dragon_robe"))), 0, 0));
    public static final Item DRAGON_ROBE = Registry.register(BuiltInRegistries.ITEM, EmpiresMod.id("dragon_robe"), new ArmorItem(SILK, ArmorItem.Type.CHESTPLATE, new Item.Properties().stacksTo(1)));

    private static <T extends BlockEntity> BlockEntityType<T> type(String name, BlockEntityType.BlockEntitySupplier<T> make, String use) {
        return Registry.register(BuiltInRegistries.BLOCK_ENTITY_TYPE, EmpiresMod.id(name), BlockEntityType.Builder.of(make, PalaceBlocks.ALL.values().stream().filter(b -> PalaceBlocks.info(b).is(use)).toArray(Block[]::new)).build(null));
    }

    /** Loads this class, and with it everything above. Call after {@link PalaceBlocks#register}. */
    public static void register() {}
    private PalaceEntities() {}

    private static Component name(BlockState s) { return s.getBlock().getName(); }

    /** Chests, wardrobes, shelves, jars and baskets. */
    public static final class Cabinet extends RandomizableContainerBlockEntity {
        private NonNullList<ItemStack> items;
        public Cabinet(BlockPos p, BlockState s) { super(CABINET, p, s); items = NonNullList.withSize(getContainerSize(), ItemStack.EMPTY); }
        @Override public int getContainerSize() { return PalaceBlocks.info(getBlockState().getBlock()).size(); }
        @Override protected NonNullList<ItemStack> getItems() { return items; }
        @Override protected void setItems(NonNullList<ItemStack> i) { items = i; }
        @Override protected Component getDefaultName() { return name(getBlockState()); }
        @Override protected AbstractContainerMenu createMenu(int id, Inventory inv) { return getContainerSize() == 27 ? ChestMenu.threeRows(id, inv, this) : new ChestMenu(MenuType.GENERIC_9x1, id, inv, this, 1); }
        @Override protected void saveAdditional(CompoundTag t, HolderLookup.Provider r) { super.saveAdditional(t, r); if (!trySaveLootTable(t)) ContainerHelper.saveAllItems(t, items, r); }
        @Override protected void loadAdditional(CompoundTag t, HolderLookup.Provider r) { super.loadAdditional(t, r); items = NonNullList.withSize(getContainerSize(), ItemStack.EMPTY); if (!tryLoadLootTable(t)) ContainerHelper.loadAllItems(t, items, r); }
    }

    /** The kitchen stoves cook like a smoker. */
    public static final class Stove extends AbstractFurnaceBlockEntity {
        public Stove(BlockPos p, BlockState s) { super(STOVE, p, s, RecipeType.SMOKING); }
        @Override protected Component getDefaultName() { return name(getBlockState()); }
        @Override protected AbstractContainerMenu createMenu(int id, Inventory inv) { return new SmokerMenu(id, inv, this, dataAccess); }
    }

    /** One thing lying on a table, seen by everybody. */
    public static final class Table extends BlockEntity implements ContainerSingleItem.BlockContainerSingleItem {
        private ItemStack item = ItemStack.EMPTY;
        public Table(BlockPos p, BlockState s) { super(TABLE, p, s); }
        @Override public ItemStack getTheItem() { return item; }
        @Override public void setTheItem(ItemStack i) { item = i; setChanged(); if (level != null) level.sendBlockUpdated(worldPosition, getBlockState(), getBlockState(), 3); }
        @Override public int getMaxStackSize() { return 1; }
        @Override public BlockEntity getContainerBlockEntity() { return this; }
        @Override protected void saveAdditional(CompoundTag t, HolderLookup.Provider r) { super.saveAdditional(t, r); if (!item.isEmpty()) t.put("item", item.save(r)); }
        @Override protected void loadAdditional(CompoundTag t, HolderLookup.Provider r) { super.loadAdditional(t, r); item = t.contains("item") ? ItemStack.parse(r, t.getCompound("item")).orElse(ItemStack.EMPTY) : ItemStack.EMPTY; }
        @Override public CompoundTag getUpdateTag(HolderLookup.Provider r) { return saveWithoutMetadata(r); }
        @Override public Packet<ClientGamePacketListener> getUpdatePacket() { return ClientboundBlockEntityDataPacket.create(this); }
    }

    /** Keeps nothing; it tells the client where the mirrors are. */
    public static final class Looking extends BlockEntity { public Looking(BlockPos p, BlockState s) { super(MIRROR, p, s); } }
}
