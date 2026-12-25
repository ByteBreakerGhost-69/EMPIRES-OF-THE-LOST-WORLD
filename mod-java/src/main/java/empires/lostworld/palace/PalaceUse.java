package empires.lostworld.palace;

import empires.lostworld.entity.QingNpcEntity;
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.LinkedHashSet;
import java.util.Set;
import java.util.function.Predicate;
import net.fabricmc.fabric.api.networking.v1.ServerPlayNetworking;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.particles.ParticleOptions;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.tags.ItemTags;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.MenuProvider;
import net.minecraft.world.SimpleMenuProvider;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.inventory.ContainerLevelAccess;
import net.minecraft.world.inventory.CraftingMenu;
import net.minecraft.world.item.Equipable;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.ItemUtils;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.alchemy.PotionContents;
import net.minecraft.world.item.alchemy.Potions;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;

/** What happens when somebody uses a piece of the palace. The kinds of use are those of palace_blocks.py. */
public final class PalaceUse {
    private static final String[] HOURS = {"子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"};
    private static final String[] PICTURES = {"painting_landscape", "painting_flowers", "calligraphy_fu"};
    /** Five-note scale of the zither, in half tones from the lowest string. */
    private static final int[] STRINGS = {0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24};

    private PalaceUse() {}

    private static void tell(Player who, String key, Object... args) { who.displayClientMessage(Component.translatable("use.empires." + key, args), true); }
    private static void sound(ServerLevel l, BlockPos p, SoundEvent s, float volume, float pitch) { l.playSound(null, p, s, SoundSource.BLOCKS, volume, pitch); }
    private static void sparkle(ServerLevel l, BlockPos p, ParticleOptions what, int n, double height) { l.sendParticles(what, p.getX() + .5, p.getY() + height, p.getZ() + .5, n, .3, .2, .3, .02); }

    // ------------------------------------------------------------ with something in the hand
    static ItemInteractionResult withItem(PalaceBlocks.Info i, ItemStack held, BlockState s, Level level, BlockPos p, Player who, InteractionHand hand) {
        ItemInteractionResult plain = ItemInteractionResult.PASS_TO_DEFAULT_BLOCK_INTERACTION; if (held.isEmpty()) return plain;
        boolean wants = switch (i.use()) {
            case "table" -> level.getBlockState(p.above()).isAir() && level.getBlockEntity(p) instanceof PalaceEntities.Table t && t.isEmpty();
            case "water" -> held.is(Items.BUCKET) || held.is(Items.GLASS_BOTTLE);
            case "write" -> held.is(Items.PAPER); case "spin" -> held.is(ItemTags.WOOL); case "embroider" -> held.is(Items.STRING) && held.getCount() >= 4; case "grind" -> held.is(Items.BONE);
            case "robe" -> held.is(PalaceEntities.DRAGON_ROBE) && s.getValue(PalaceBlock.OPEN);
            case "mirror" -> held.getItem() instanceof Equipable e && e.getEquipmentSlot().isArmor();
            default -> false;
        };
        if (!wants) return plain;
        if (!(level instanceof ServerLevel l)) return ItemInteractionResult.SUCCESS;
        switch (i.use()) {
            case "table" -> { ((PalaceEntities.Table) l.getBlockEntity(p)).setTheItem(held.consumeAndReturn(1, who)); sound(l, p, SoundEvents.ITEM_FRAME_ADD_ITEM, 1, 1); }
            case "water" -> { boolean bucket = held.is(Items.BUCKET); who.setItemInHand(hand, ItemUtils.createFilledResult(held, who, bucket ? new ItemStack(Items.WATER_BUCKET) : PotionContents.createItemStack(Items.POTION, Potions.WATER))); sound(l, p, bucket ? SoundEvents.BUCKET_FILL : SoundEvents.BOTTLE_FILL, 1, 1); }
            case "write" -> { give(who, held, 1, new ItemStack(PalaceBlocks.ALL.get("calligraphy_fu"))); sound(l, p, SoundEvents.BOOK_PAGE_TURN, 1, 1.2F); tell(who, "written"); }
            case "spin" -> { give(who, held, 1, new ItemStack(Items.STRING, 4)); sound(l, p, SoundEvents.UI_LOOM_TAKE_RESULT, 1, 1); }
            case "embroider" -> { give(who, held, 4, new ItemStack(PalaceBlocks.ALL.get("dragon_carpet_center"))); sound(l, p, SoundEvents.UI_LOOM_TAKE_RESULT, 1, 1.3F); }
            case "grind" -> { give(who, held, 1, new ItemStack(Items.BONE_MEAL, 4)); sound(l, p, SoundEvents.GRINDSTONE_USE, .6F, 1.3F); }
            case "robe" -> { held.consume(1, who); l.setBlock(p, s.setValue(PalaceBlock.OPEN, false), 3); sound(l, p, SoundEvents.ARMOR_EQUIP_LEATHER.value(), 1, 1); }
            case "mirror" -> { EquipmentSlot slot = ((Equipable) held.getItem()).getEquipmentSlot(); ItemStack worn = who.getItemBySlot(slot).copy(); who.setItemSlot(slot, held.copyWithCount(1)); if (!who.getAbilities().instabuild) held.shrink(1); if (!worn.isEmpty()) who.getInventory().placeItemBackInInventory(worn); admire(l, p, who); }
            default -> {}
        }
        return ItemInteractionResult.CONSUME;
    }

    private static void give(Player who, ItemStack held, int cost, ItemStack result) { held.consume(cost, who); who.getInventory().placeItemBackInInventory(result); }

    // ------------------------------------------------------------ with the bare hand, or with something that does not matter
    static void plain(PalaceBlocks.Info i, BlockState s, ServerLevel l, BlockPos p, Player who, BlockHitResult hit) {
        switch (i.use()) {
            case "chest", "cook" -> { if (l.getBlockEntity(p) instanceof MenuProvider m) { who.openMenu(m); sound(l, p, i.is("cook") ? SoundEvents.SMOKER_SMOKE : SoundEvents.BARREL_OPEN, .6F, 1); } }
            case "workbench" -> who.openMenu(new SimpleMenuProvider((id, inv, w) -> new CraftingMenu(id, inv, ContainerLevelAccess.create(l, p)) { @Override public boolean stillValid(Player q) { return l.getBlockState(p) == s && q.canInteractWithBlock(p, 4); } }, s.getBlock().getName()));
            case "read" -> { if (who instanceof ServerPlayer q) ServerPlayNetworking.send(q, new ReadPayload(i.topic())); sound(l, p, SoundEvents.BOOK_PAGE_TURN, 1, 1); }
            case "say" -> tell(who, "say." + i.name());
            case "sit" -> { if (SeatEntity.sit(l, p, s.getValue(PalaceBlock.FACING), i.size(), who)) seated(i, l, p, who); }
            case "light", "incense" -> { boolean on = !s.getValue(PalaceBlock.LIT); l.setBlock(p, s.setValue(PalaceBlock.LIT, on), 3); sound(l, p, on ? SoundEvents.FLINTANDSTEEL_USE : SoundEvents.CANDLE_EXTINGUISH, 1, 1); }
            case "eat" -> eat(s, l, p, who);
            case "drink" -> { who.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 100)); who.getFoodData().eat(1, .5F); sound(l, p, SoundEvents.GENERIC_DRINK, 1, 1); sparkle(l, p, ParticleTypes.CLOUD, 3, .5); tell(who, "tea"); }
            case "go" -> { l.setBlock(p, s.cycle(PalaceBlock.SERVINGS), 3); sound(l, p, SoundEvents.STONE_BUTTON_CLICK_ON, 1, 1.6F); tell(who, "go." + s.cycle(PalaceBlock.SERVINGS).getValue(PalaceBlock.SERVINGS)); }
            case "music" -> { int n = STRINGS[Math.min(STRINGS.length - 1, (int) (along(s, p, hit) * STRINGS.length))]; sound(l, p, SoundEvents.NOTE_BLOCK_GUITAR.value(), 2, (float) Math.pow(2, (n - 12) / 12.0)); l.sendParticles(ParticleTypes.NOTE, hit.getLocation().x, p.getY() + .5, hit.getLocation().z, 0, n / 24.0, 0, 0, 1); }
            case "gong" -> { sound(l, p, SoundEvents.BELL_BLOCK, 3, .5F); sound(l, p, SoundEvents.BELL_RESONATE, 2, .6F); for (QingNpcEntity n : near(l, p, 24)) n.getLookControl().setLookAt(p.getX() + .5, p.getY() + 1, p.getZ() + .5); for (Player q : l.getEntitiesOfClass(Player.class, new AABB(p).inflate(48))) tell(q, "gong", HOURS[doubleHour(l)]); }
            case "clock" -> { long t = (l.getDayTime() + 6000) % 24000; tell(who, "clock", String.format("%02d:%02d", t / 1000, t % 1000 * 60 / 1000), HOURS[doubleHour(l)]); sound(l, p, SoundEvents.NOTE_BLOCK_CHIME.value(), 1, 1); }
            case "write", "spin", "embroider", "grind" -> tell(who, "need." + i.use());
            case "herbs" -> { who.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 60)); who.removeEffect(MobEffects.POISON); who.removeEffect(MobEffects.CONFUSION); sound(l, p, SoundEvents.AZALEA_LEAVES_BREAK, 1, 1); tell(who, "herbs"); }
            case "water" -> { who.clearFire(); sound(l, p, i.name().equals("well_winch") ? SoundEvents.CHAIN_PLACE : SoundEvents.GENERIC_SPLASH, .6F, 1); sparkle(l, p, ParticleTypes.SPLASH, 12, 1); tell(who, "water"); }
            case "robe" -> robe(s, l, p, who);
            case "smell" -> { sound(l, p, SoundEvents.CHERRY_LEAVES_STEP, 1, 1); sparkle(l, p, i.name().equals("bonsai") ? ParticleTypes.HAPPY_VILLAGER : ParticleTypes.CHERRY_LEAVES, 6, 1.1); tell(who, "smell." + i.name()); }
            case "sweep" -> { sound(l, p, SoundEvents.BRUSH_GENERIC, 1, 1); l.sendParticles(ParticleTypes.POOF, who.getX(), who.getY() + .1, who.getZ(), 8, .6, .05, .6, .01); tell(who, "sweep"); }
            case "picture" -> { int n = 0; while (!PICTURES[n].equals(i.name())) n++; l.setBlock(p, PalaceBlocks.ALL.get(PICTURES[(n + 1) % 3]).defaultBlockState().setValue(PalaceBlock.FACING, s.getValue(PalaceBlock.FACING)), 3); sound(l, p, SoundEvents.PAINTING_PLACE, 1, 1); }
            case "table" -> { if (l.getBlockEntity(p) instanceof PalaceEntities.Table t && !t.isEmpty()) { who.getInventory().placeItemBackInInventory(t.getTheItem().copy()); t.setTheItem(ItemStack.EMPTY); sound(l, p, SoundEvents.ITEM_FRAME_REMOVE_ITEM, 1, 1); } else tell(who, "table"); }
            case "mirror" -> admire(l, p, who);
            case "door", "screen", "curtain" -> toggle(l, p, null);
            case "window" -> { l.setBlock(p, s.cycle(PalaceBlock.OPEN), 3); sound(l, p, s.getValue(PalaceBlock.OPEN) ? SoundEvents.WOODEN_TRAPDOOR_CLOSE : SoundEvents.WOODEN_TRAPDOOR_OPEN, .7F, 1.2F); }
            default -> {}
        }
    }

    /** How far to the right on the piece somebody touched it, from 0 to 1. */
    private static double along(BlockState s, BlockPos p, BlockHitResult hit) {
        Vec3 v = hit.getLocation().subtract(p.getX(), p.getY(), p.getZ()); double d = switch (s.getValue(PalaceBlock.FACING)) { case NORTH -> 1 - v.x; case SOUTH -> v.x; case WEST -> v.z; default -> 1 - v.z; }; return Math.clamp(d, 0, .999);
    }

    private static int doubleHour(Level l) { return (int) (((l.getDayTime() + 6000) % 24000 + 1000) / 2000) % 12; }
    private static Iterable<QingNpcEntity> near(ServerLevel l, BlockPos p, double r) { return l.getEntitiesOfClass(QingNpcEntity.class, new AABB(p).inflate(r)); }

    /** On the throne everybody in the hall greets; in the bath the water splashes. */
    private static void seated(PalaceBlocks.Info i, ServerLevel l, BlockPos p, Player who) {
        if (i.name().equals("dragon_throne")) { tell(who, "throne"); for (QingNpcEntity n : near(l, p, 14)) n.getCharacter().ifPresent(c -> { n.getLookControl().setLookAt(who); n.playAction(c.greeting()); }); }
        if (i.name().equals("bathtub")) { who.clearFire(); who.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 200)); sound(l, p, SoundEvents.PLAYER_SPLASH, .5F, 1); sparkle(l, p, ParticleTypes.SPLASH, 20, .8); tell(who, "bath"); }
    }

    private static void eat(BlockState s, ServerLevel l, BlockPos p, Player who) {
        int left = s.getValue(PalaceBlock.SERVINGS);
        if (left == 0) { tell(who, "plate_empty"); return; }
        if (!who.canEat(false)) { tell(who, "not_hungry"); return; }
        who.getFoodData().eat(4, .6F); l.setBlock(p, s.setValue(PalaceBlock.SERVINGS, left - 1), 3); sound(l, p, SoundEvents.GENERIC_EAT, 1, 1); if (left == 1) l.scheduleTick(p, s.getBlock(), 2400);
    }

    private static void robe(BlockState s, ServerLevel l, BlockPos p, Player who) {
        ItemStack worn = who.getItemBySlot(EquipmentSlot.CHEST); boolean taken = s.getValue(PalaceBlock.OPEN);
        if (taken && !worn.is(PalaceEntities.DRAGON_ROBE)) { tell(who, "robe_away"); return; }
        if (!taken && !worn.isEmpty()) { tell(who, "robe_other"); return; }
        who.setItemSlot(EquipmentSlot.CHEST, taken ? ItemStack.EMPTY : new ItemStack(PalaceEntities.DRAGON_ROBE)); l.setBlock(p, s.setValue(PalaceBlock.OPEN, !taken), 3); sound(l, p, SoundEvents.ARMOR_EQUIP_LEATHER.value(), 1, 1); tell(who, taken ? "robe_back" : "robe_on");
    }

    private static void admire(ServerLevel l, BlockPos p, Player who) { sound(l, p, SoundEvents.AMETHYST_BLOCK_CHIME, 1, 1.4F); l.sendParticles(ParticleTypes.END_ROD, who.getX(), who.getY() + 1.2, who.getZ(), 6, .4, .5, .4, .01); tell(who, who.getItemBySlot(EquipmentSlot.CHEST).is(PalaceEntities.DRAGON_ROBE) ? "mirror_robe" : "mirror"); }

    // ------------------------------------------------------------ doors, screens and curtains move as a whole
    /** All pieces that belong to the door, screen or curtain at this place. */
    static Set<BlockPos> group(Level l, BlockPos p) {
        PalaceBlocks.Info i = PalaceBlocks.info(l.getBlockState(p).getBlock()); boolean gate = i.name().startsWith("gate"); Predicate<BlockState> same = s -> { PalaceBlocks.Info j = PalaceBlocks.info(s.getBlock()); return j != null && j.is(i.use()) && j.name().startsWith("gate") == gate; };
        Set<BlockPos> all = new LinkedHashSet<>(Set.of(p)); Deque<BlockPos> next = new ArrayDeque<>(all);
        while (!next.isEmpty() && all.size() < 80) { BlockPos q = next.poll(); for (BlockPos n : BlockPos.betweenClosed(q.offset(-1, -1, -1), q.offset(1, 1, 1))) if (!all.contains(n) && same.test(l.getBlockState(n))) { BlockPos m = n.immutable(); all.add(m); next.add(m); } }
        return all;
    }

    /** Opens or closes the whole group; open = null means the other way round. */
    public static boolean toggle(ServerLevel l, BlockPos p, Boolean open) {
        BlockState s = l.getBlockState(p); if (!s.hasProperty(BlockStateProperties.OPEN)) return false; boolean to = open == null ? !s.getValue(PalaceBlock.OPEN) : open; if (to == s.getValue(PalaceBlock.OPEN)) return false;
        for (BlockPos q : group(l, p)) l.setBlock(q, l.getBlockState(q).setValue(PalaceBlock.OPEN, to), 3);
        sound(l, p, PalaceBlocks.is(s, "curtain") ? SoundEvents.WOOL_PLACE : to ? SoundEvents.WOODEN_DOOR_OPEN : SoundEvents.WOODEN_DOOR_CLOSE, 1, PalaceBlocks.info(s.getBlock()).name().startsWith("gate") ? .7F : 1); return true;
    }

    /** A character goes through: the door opens and closes by itself three seconds later. */
    public static void letThrough(ServerLevel l, BlockPos p) { if (toggle(l, p, true)) l.scheduleTick(p, l.getBlockState(p).getBlock(), 60); }
    /** Time to close, unless somebody stands in the opening. */
    static void closeAgain(ServerLevel l, BlockPos p) { if (clear(l, p)) toggle(l, p, false); else l.scheduleTick(p, l.getBlockState(p).getBlock(), 20); }

    /** True for a door panel that stands closed in its opening. */
    public static boolean closedDoor(BlockState s) { return PalaceBlocks.is(s, "door") && !s.getValue(PalaceBlock.OPEN) && !PalaceBlocks.info(s.getBlock()).name().contains("leaf"); }
    /** Nobody stands in the opening; somebody close beside it does not keep the door open. */
    public static boolean clear(ServerLevel l, BlockPos p) { for (BlockPos q : group(l, p)) if (!l.getEntitiesOfClass(net.minecraft.world.entity.LivingEntity.class, new AABB(q).inflate(.05)).isEmpty()) return false; return true; }
    public static Direction front(BlockState s) { return s.getValue(PalaceBlock.FACING); }
}
