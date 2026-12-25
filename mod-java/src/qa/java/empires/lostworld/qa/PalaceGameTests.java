package empires.lostworld.qa;

import empires.lostworld.character.CharacterRegistry;
import empires.lostworld.entity.QingNpcEntity;
import empires.lostworld.palace.PalaceBlock;
import empires.lostworld.palace.PalaceBlocks;
import empires.lostworld.palace.PalaceEntities;
import empires.lostworld.palace.PalaceUse;
import empires.lostworld.palace.SeatEntity;
import java.util.List;
import java.util.Set;
import java.util.TreeSet;
import net.fabricmc.fabric.api.gametest.v1.FabricGameTest;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.gametest.framework.GameTest;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.Container;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.inventory.ChestMenu;
import net.minecraft.world.inventory.CraftingMenu;
import net.minecraft.world.inventory.SmokerMenu;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.block.BedBlock;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BedPart;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;

/** Every piece of the palace is used with a click, as a player would do it. */
public class PalaceGameTests implements FabricGameTest {
    /** Walls, floors, beams and other parts of the building itself: the only pieces that do nothing. */
    private static final Set<String> BUILDING = Set.of("palace_door_skirt", "lacquer_panel", "palace_column", "palace_column_top", "column_base", "beam_dragon", "beam_dragon_end", "beam_phoenix", "beam_whirl", "beam_whirl_end", "dougong", "eave_rafters", "dragon_ceiling", "hall_wall", "hall_wall_border", "hall_wall_base", "palace_floor", "marble_relief", "marble_cloud", "bed_canopy_rear");
    private static final BlockPos AT = new BlockPos(3, 2, 3);

    private static Block block(String n) { return PalaceBlocks.ALL.get(n); }
    private static void floor(GameTestHelper t) { for (int x = 0; x < 8; x++) for (int z = 0; z < 8; z++) t.setBlock(x, 1, z, Blocks.STONE); }
    private static ServerPlayer player(GameTestHelper t, GameType g) { ServerPlayer p = t.makeMockServerPlayerInLevel(); p.setGameMode(g); Vec3 v = Vec3.atBottomCenterOf(t.absolutePos(new BlockPos(3, 2, 5))); p.moveTo(v.x, v.y, v.z, 180, 0); p.getInventory().clearContent(); return p; }
    private static void leave(ServerPlayer p) { p.stopRiding(); p.closeContainer(); p.discard(); p.server.getPlayerList().remove(p); }

    /** One right click, first with the thing in the hand and then, if that did nothing, with the bare hand. */
    private static boolean click(GameTestHelper t, ServerPlayer p, BlockPos at) {
        ServerLevel l = t.getLevel(); BlockPos q = t.absolutePos(at); BlockHitResult hit = new BlockHitResult(Vec3.atCenterOf(q), Direction.UP, q, false); ItemInteractionResult r = l.getBlockState(q).useItemOn(p.getMainHandItem(), l, p, InteractionHand.MAIN_HAND, hit);
        if (r.consumesAction()) return true; InteractionResult s = r == ItemInteractionResult.PASS_TO_DEFAULT_BLOCK_INTERACTION ? l.getBlockState(q).useWithoutItem(l, p, hit) : InteractionResult.PASS; return s.consumesAction();
    }

    private static BlockState state(GameTestHelper t, BlockPos p) { return t.getLevel().getBlockState(t.absolutePos(p)); }
    private static void hold(ServerPlayer p, Item i, int n) { p.setItemInHand(InteractionHand.MAIN_HAND, new ItemStack(i, n)); }
    private static void bed(GameTestHelper t, String n) { BlockState s = block(n).defaultBlockState().setValue(BlockStateProperties.HORIZONTAL_FACING, Direction.NORTH); t.getLevel().setBlock(t.absolutePos(AT), s.setValue(BedBlock.PART, BedPart.FOOT), 2 | 16); t.getLevel().setBlock(t.absolutePos(AT.north()), s.setValue(BedBlock.PART, BedPart.HEAD), 2 | 16); }

    @GameTest(template = EMPTY_STRUCTURE, batch = "palace0")
    public void everyPieceOfFurnitureDoesSomething(GameTestHelper t) {
        floor(t); ServerPlayer p = player(t, GameType.SURVIVAL); Set<String> silent = new TreeSet<>(); int used = 0;
        for (var e : PalaceBlocks.ALL.entrySet()) {
            if (PalaceBlocks.info(e.getValue()).is("bed")) bed(t, e.getKey()); else t.setBlock(AT, e.getValue().defaultBlockState());
            if (click(t, p, AT)) used++; else silent.add(e.getKey());
            p.stopRiding(); p.closeContainer(); p.setItemSlot(EquipmentSlot.CHEST, ItemStack.EMPTY); t.getLevel().getEntitiesOfClass(SeatEntity.class, new AABB(t.absolutePos(AT)).inflate(3)).forEach(SeatEntity::discard); t.setBlock(AT.north(), Blocks.AIR); t.setBlock(AT, Blocks.AIR);
        }
        t.assertTrue(silent.equals(new TreeSet<>(BUILDING)), "without use: " + silent); t.assertTrue(used == PalaceBlocks.ALL.size() - BUILDING.size() && used >= 90, "used " + used); leave(p); t.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "palace1")
    public void cabinetsKeepWhatIsPutIn(GameTestHelper t) {
        floor(t); ServerPlayer p = player(t, GameType.SURVIVAL); ServerLevel l = t.getLevel(); int n = 0;
        for (var e : PalaceBlocks.ALL.entrySet()) {
            if (!PalaceBlocks.info(e.getValue()).is("chest")) continue; n++; t.setBlock(AT, e.getValue().defaultBlockState()); t.assertTrue(click(t, p, AT) && p.containerMenu instanceof ChestMenu m && m.getContainer().getContainerSize() == PalaceBlocks.info(e.getValue()).size(), "does not open: " + e.getKey()); p.closeContainer();
            Container c = (Container) l.getBlockEntity(t.absolutePos(AT)); c.setItem(c.getContainerSize() - 1, new ItemStack(Items.DIAMOND, 5)); CompoundTag saved = ((BlockEntity) c).saveWithFullMetadata(l.registryAccess());
            BlockEntity again = BlockEntity.loadStatic(t.absolutePos(AT), state(t, AT), saved, l.registryAccess()); t.assertTrue(again instanceof Container d && d.getItem(d.getContainerSize() - 1).getCount() == 5, "forgets: " + e.getKey());
            l.destroyBlock(t.absolutePos(AT), false); List<ItemEntity> out = l.getEntitiesOfClass(ItemEntity.class, new AABB(t.absolutePos(AT)).inflate(2)); t.assertTrue(out.stream().anyMatch(i -> i.getItem().is(Items.DIAMOND)), "swallows: " + e.getKey()); out.forEach(ItemEntity::discard);
        }
        t.assertTrue(n == 11, "cabinets " + n); leave(p); t.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "palace2", timeoutTicks = 200)
    public void seatsHoldOnePersonAndLetGo(GameTestHelper t) {
        floor(t); t.setBlock(AT, block("dragon_throne").defaultBlockState().setValue(PalaceBlock.FACING, Direction.SOUTH)); t.setBlock(AT.north(), Blocks.STONE); t.setBlock(AT.north().above(), Blocks.STONE); ServerPlayer a = player(t, GameType.SURVIVAL), b = player(t, GameType.SURVIVAL);
        QingNpcEntity npc = QingNpcEntity.spawn(t.getLevel(), CharacterRegistry.all().iterator().next(), Vec3.atBottomCenterOf(t.absolutePos(new BlockPos(6, 2, 6))), 0).orElseThrow(); npc.setNoAi(true);
        t.assertTrue(click(t, a, AT) && a.getVehicle() instanceof SeatEntity, "cannot sit"); t.assertTrue(npc.isBusy(), "nobody greets the throne"); click(t, b, AT); t.assertFalse(b.isPassenger(), "two on one chair");
        double high = a.getVehicle().getY() - t.absolutePos(AT).getY(); t.assertTrue(Math.abs(high - .5) < .01, "seat height " + high);
        a.stopRiding(); t.assertTrue(a.getZ() > t.absolutePos(AT).getZ() + 1, "got up into the wall: " + a.position()); npc.discard();
        t.runAfterDelay(5, () -> { t.assertTrue(t.getLevel().getEntitiesOfClass(SeatEntity.class, new AABB(t.absolutePos(AT)).inflate(2)).isEmpty(), "the seat stays behind"); leave(a); leave(b); t.succeed(); });
    }

    /** Night: a real sleep, with the spawn point. Day: a place to sit. Both halves work and break together. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "palace3", timeoutTicks = 200)
    public void bedsAreRealBeds(GameTestHelper t) {
        floor(t); ServerLevel l = t.getLevel(); long time = l.getDayTime(); ServerPlayer p = player(t, GameType.SURVIVAL);
        for (var e : PalaceBlocks.ALL.entrySet()) {
            if (!PalaceBlocks.info(e.getValue()).is("bed")) continue; bed(t, e.getKey());
            l.setDayTime(1000); l.updateSkyBrightness(); t.assertTrue(click(t, p, AT) && p.isPassenger() && !p.isSleeping(), "does not seat by day: " + e.getKey()); p.stopRiding(); l.getEntitiesOfClass(SeatEntity.class, new AABB(t.absolutePos(AT)).inflate(2)).forEach(SeatEntity::discard);
            l.setDayTime(15000); l.updateSkyBrightness(); Vec3 v = Vec3.atBottomCenterOf(t.absolutePos(AT.south())); p.moveTo(v.x, v.y, v.z); click(t, p, AT); t.assertTrue(p.isSleeping(), "nobody can sleep in " + e.getKey()); t.assertTrue(state(t, AT.north()).getValue(BedBlock.OCCUPIED), "not marked as taken"); t.assertTrue(t.absolutePos(AT.north()).equals(p.getRespawnPosition()), "no spawn point");
            t.assertTrue(!p.findRespawnPositionAndUseSpawnBlock(true, net.minecraft.world.level.portal.DimensionTransition.DO_NOTHING).missingRespawnBlock(), "cannot wake up here after death"); p.stopSleepInBed(true, true); t.assertFalse(p.isSleeping(), "does not wake"); l.destroyBlock(t.absolutePos(AT), false); t.setBlock(AT, Blocks.AIR); t.setBlock(AT.north(), Blocks.AIR);
        }
        l.setDayTime(time); l.updateSkyBrightness(); leave(p); t.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "palace4")
    public void lampsWindowsAndScreensChange(GameTestHelper t) {
        floor(t); ServerPlayer p = player(t, GameType.SURVIVAL);
        for (var e : PalaceBlocks.ALL.entrySet()) {
            PalaceBlocks.Info i = PalaceBlocks.info(e.getValue()); if (!i.is("light") && !i.is("window") && !i.is("screen")) continue; t.setBlock(AT, e.getValue().defaultBlockState()); BlockState a = state(t, AT); click(t, p, AT); BlockState b = state(t, AT); click(t, p, AT);
            t.assertTrue(a != b && state(t, AT) == a, "does not switch: " + e.getKey()); if (i.is("light")) t.assertTrue(a.getLightEmission() == i.light() && b.getLightEmission() == 0, "light " + a.getLightEmission() + " and " + b.getLightEmission() + " of " + e.getKey());
            t.assertTrue(PalaceBlocks.sameApartFromUse(a, b) && !PalaceBlocks.sameApartFromUse(a, a.setValue(PalaceBlock.FACING, Direction.WEST)), "use and place are confused on " + e.getKey());
        }
        leave(p); t.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "palace5")
    public void toolsMakeThings(GameTestHelper t) {
        floor(t); ServerPlayer p = player(t, GameType.SURVIVAL);
        Object[][] work = {{"writing_set", Items.PAPER, 1, block("calligraphy_fu").asItem(), 1}, {"spinning_wheel", Items.WHITE_WOOL, 1, Items.STRING, 4}, {"embroidery_frame", Items.STRING, 4, block("dragon_carpet_center").asItem(), 1}, {"mortar", Items.BONE, 1, Items.BONE_MEAL, 4}, {"water_jar", Items.BUCKET, 1, Items.WATER_BUCKET, 1}, {"gilt_vat", Items.GLASS_BOTTLE, 1, Items.POTION, 1}, {"well_winch", Items.BUCKET, 1, Items.WATER_BUCKET, 1}, {"basin_stand", Items.BUCKET, 1, Items.WATER_BUCKET, 1}};
        for (Object[] w : work) { p.getInventory().clearContent(); hold(p, (Item) w[1], (int) w[2]); t.setBlock(AT, block((String) w[0]).defaultBlockState()); t.assertTrue(click(t, p, AT), "refuses: " + w[0]); t.assertTrue(p.getInventory().countItem((Item) w[3]) == (int) w[4] && p.getInventory().countItem((Item) w[1]) == 0, "makes " + p.getInventory().countItem((Item) w[3]) + " with " + w[0]); }
        p.getInventory().clearContent(); t.setBlock(AT, block("chopping_table").defaultBlockState()); click(t, p, AT); t.assertTrue(p.containerMenu instanceof CraftingMenu m && m.stillValid(p), "no workbench"); p.closeContainer();
        // robe, mirror and table
        t.setBlock(AT, block("robe_rack").defaultBlockState()); click(t, p, AT); t.assertTrue(p.getItemBySlot(EquipmentSlot.CHEST).is(PalaceEntities.DRAGON_ROBE) && state(t, AT).getValue(PalaceBlock.OPEN), "the robe stays on the stand"); click(t, p, AT); t.assertTrue(p.getItemBySlot(EquipmentSlot.CHEST).isEmpty() && !state(t, AT).getValue(PalaceBlock.OPEN), "the robe does not go back");
        t.setBlock(AT, block("palace_mirror").defaultBlockState()); hold(p, Items.GOLDEN_HELMET, 1); click(t, p, AT); t.assertTrue(p.getItemBySlot(EquipmentSlot.HEAD).is(Items.GOLDEN_HELMET) && p.getMainHandItem().isEmpty(), "the mirror does not dress"); hold(p, Items.IRON_HELMET, 1); click(t, p, AT); t.assertTrue(p.getItemBySlot(EquipmentSlot.HEAD).is(Items.IRON_HELMET) && p.getInventory().countItem(Items.GOLDEN_HELMET) == 1, "the old hat is lost");
        p.getInventory().clearContent(); t.setBlock(AT, block("rosewood_table").defaultBlockState()); hold(p, Items.APPLE, 3); click(t, p, AT); t.assertTrue(p.getMainHandItem().getCount() == 2 && ((PalaceEntities.Table) t.getBlockEntity(AT)).getTheItem().is(Items.APPLE), "the table does not hold it"); p.getInventory().clearContent(); click(t, p, AT); t.assertTrue(p.getInventory().countItem(Items.APPLE) == 1 && ((PalaceEntities.Table) t.getBlockEntity(AT)).isEmpty(), "the table does not give it back");
        leave(p); t.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, batch = "palace6", timeoutTicks = 3000)
    public void mealsRunOutAndComeBackAndStovesCook(GameTestHelper t) {
        floor(t); ServerPlayer p = player(t, GameType.SURVIVAL); t.setBlock(AT, block("fruit_plate").defaultBlockState()); p.getFoodData().setFoodLevel(1);
        for (int i = 3; i > 0; i--) { t.assertTrue(state(t, AT).getValue(PalaceBlock.SERVINGS) == i, "servings " + state(t, AT)); click(t, p, AT); } int full = p.getFoodData().getFoodLevel(); t.assertTrue(full == 13, "food " + full); click(t, p, AT); t.assertTrue(p.getFoodData().getFoodLevel() == full && state(t, AT).getValue(PalaceBlock.SERVINGS) == 0, "eats from an empty plate");
        BlockPos stove = new BlockPos(5, 2, 3); t.setBlock(stove, block("clay_stove").defaultBlockState()); click(t, p, stove); t.assertTrue(p.containerMenu instanceof SmokerMenu, "no cooking screen"); p.closeContainer(); Container c = (Container) t.getBlockEntity(stove); c.setItem(0, new ItemStack(Items.BEEF)); c.setItem(1, new ItemStack(Items.COAL)); leave(p);
        t.runAfterDelay(20, () -> t.assertTrue(state(t, stove).getValue(PalaceBlock.LIT) && state(t, stove).getLightEmission() == 9, "no fire")); t.runAfterDelay(140, () -> t.assertTrue(((Container) t.getBlockEntity(stove)).getItem(2).is(Items.COOKED_BEEF), "not cooked"));
        t.runAfterDelay(2450, () -> { t.assertTrue(state(t, AT).getValue(PalaceBlock.SERVINGS) == 3, "no new dishes"); t.succeed(); });
    }

    /** A door closes and opens as one piece, a closed one stops people, and a character opens it on the way and closes it behind. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "palace7", timeoutTicks = 600)
    public void charactersOpenAndCloseDoors(GameTestHelper t) {
        floor(t); ServerLevel l = t.getLevel(); for (int x = 0; x < 8; x++) for (int y = 2; y < 6; y++) t.setBlock(x, y, 4, x >= 2 && x <= 4 && y < 5 ? block(y == 2 ? "palace_door_lower" : "palace_door").defaultBlockState() : Blocks.STONE.defaultBlockState());
        for (int x : new int[] {1, 5}) for (int y = 2; y < 5; y++) t.setBlock(x, y, 3, block(y == 2 ? "palace_door_leaf_skirt" : "palace_door_leaf").defaultBlockState());
        BlockPos middle = new BlockPos(3, 2, 4), leaf = new BlockPos(1, 3, 3); ServerPlayer p = player(t, GameType.SURVIVAL); t.assertTrue(state(t, middle).getCollisionShape(l, t.absolutePos(middle)).isEmpty() && !PalaceUse.closedDoor(state(t, middle)), "open doors stop people");
        click(t, p, leaf); for (int x = 2; x <= 4; x++) for (int y = 2; y < 5; y++) t.assertTrue(PalaceUse.closedDoor(state(t, new BlockPos(x, y, 4))), "a gap in the closed door at " + x + " " + y); t.assertFalse(state(t, middle).getCollisionShape(l, t.absolutePos(middle)).isEmpty(), "walks through a closed door"); leave(p);
        QingNpcEntity npc = QingNpcEntity.spawn(l, CharacterRegistry.all().iterator().next(), Vec3.atBottomCenterOf(t.absolutePos(new BlockPos(3, 2, 1))), 0).orElseThrow(); Vec3 goal = Vec3.atBottomCenterOf(t.absolutePos(new BlockPos(3, 2, 6))); boolean[] seen = {false, false};                 // the door stood open; the character is behind the wall
        t.onEachTick(() -> { if (!PalaceUse.closedDoor(state(t, middle))) seen[0] = true; if (npc.getZ() > t.absolutePos(middle).getZ() + 1.4 && seen[0]) seen[1] = true; if (!seen[1] && npc.tickCount % 10 == 1) npc.getNavigation().moveTo(npc.getNavigation().createPath(goal.x, goal.y, goal.z, 0), 1); });
        t.succeedWhen(() -> { t.assertTrue(seen[0], "never opened the door, stands at " + t.relativeVec(npc.position())); t.assertTrue(seen[1], "did not come through, stands at " + t.relativeVec(npc.position())); t.assertTrue(PalaceUse.closedDoor(state(t, middle)), "left the door open"); npc.discard(); });
    }

    /** Two doors close together, and the character is gone at once behind the second: both doors still close. */
    @GameTest(template = EMPTY_STRUCTURE, batch = "palace8", timeoutTicks = 600)
    public void doorsCloseBehindSomebodyWhoIsGone(GameTestHelper t) {
        floor(t); ServerLevel l = t.getLevel(); for (int z : new int[] {3, 5}) for (int x = 0; x < 8; x++) for (int y = 2; y < 6; y++) t.setBlock(x, y, z, x >= 2 && x <= 4 && y < 5 ? block(y == 2 ? "palace_door_lower" : "palace_door").defaultBlockState().setValue(PalaceBlock.OPEN, false) : Blocks.STONE.defaultBlockState());
        BlockPos first = new BlockPos(3, 2, 3), second = new BlockPos(3, 2, 5); QingNpcEntity npc = QingNpcEntity.spawn(l, CharacterRegistry.all().iterator().next(), Vec3.atBottomCenterOf(t.absolutePos(new BlockPos(3, 2, 1))), 0).orElseThrow(); Vec3 goal = Vec3.atBottomCenterOf(t.absolutePos(new BlockPos(3, 2, 7))); boolean[] seen = {false, false, false};
        t.onEachTick(() -> { if (!PalaceUse.closedDoor(state(t, first))) seen[0] = true; if (!PalaceUse.closedDoor(state(t, second))) seen[1] = true; if (npc.isRemoved()) return; if (npc.getZ() > t.absolutePos(second).getZ() + 1.3) { seen[2] = true; npc.discard(); } else if (npc.tickCount % 10 == 1) npc.getNavigation().moveTo(npc.getNavigation().createPath(goal.x, goal.y, goal.z, 0), 1); });
        t.succeedWhen(() -> { t.assertTrue(seen[0] && seen[1] && seen[2], "did not come through both doors, stands at " + t.relativeVec(npc.position())); t.assertTrue(PalaceUse.closedDoor(state(t, first)), "left the first door open"); t.assertTrue(PalaceUse.closedDoor(state(t, second)), "left the second door open"); });
    }
}
