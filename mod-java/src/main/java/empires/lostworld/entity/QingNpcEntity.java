package empires.lostworld.entity;

import empires.lostworld.EmpiresMod;
import empires.lostworld.character.CharacterDefinition;
import empires.lostworld.character.CharacterRegistry;
import empires.lostworld.registry.ModEntities;
import java.util.Optional;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.PathfinderMob;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.FloatGoal;
import net.minecraft.world.entity.ai.goal.LookAtPlayerGoal;
import net.minecraft.world.entity.ai.goal.RandomLookAroundGoal;
import net.minecraft.world.entity.ai.goal.WaterAvoidingRandomStrollGoal;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.entity.ai.navigation.GroundPathNavigation;
import net.minecraft.world.entity.ai.navigation.PathNavigation;
import net.minecraft.world.level.pathfinder.PathType;
import empires.lostworld.palace.PalaceUse;
import net.minecraft.core.BlockPos;
import net.minecraft.world.phys.Vec3;
import software.bernie.geckolib.animatable.GeoEntity;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.Animation;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.PlayState;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.util.GeckoLibUtil;

/** An NPC of the Qing collection. The server owns the character id; clients only receive it and pick the matching resources. */
public class QingNpcEntity extends PathfinderMob implements GeoEntity {
    public static final String TAG_CHARACTER = "CharacterId";
    public static final String MAIN = "main";
    public static final String ACTION = "action";
    /** A calm walk, about 1.3 blocks per second. */
    private static final double STROLL_SPEED = 0.68;
    /** One walk cycle carries the feet 0.88 blocks, so at strolling pace it has to run this much faster to avoid sliding. */
    private static final double WALK_CYCLE_SPEED = 1.45;
    /** Time to return to the normal pose after an action, before the NPC may walk again. */
    private static final int ACTION_RECOVERY_TICKS = 6;
    private static final EntityDataAccessor<String> CHARACTER = SynchedEntityData.defineId(QingNpcEntity.class, EntityDataSerializers.STRING);
    private static final RawAnimation IDLE = RawAnimation.begin().thenLoop("idle");
    private static final RawAnimation WALK = RawAnimation.begin().thenLoop("walk");

    private final AnimatableInstanceCache cache = GeckoLibUtil.createInstanceCache(this);
    private int busyTicks;
    private BlockPos openedDoor;
    private int closeAt;

    public QingNpcEntity(EntityType<? extends QingNpcEntity> type, Level level) {
        super(type, level);
        setPersistenceRequired();
        setPathfindingMalus(PathType.TRAPDOOR, -1);                             // furniture is in the way ...
        setPathfindingMalus(PathType.DANGER_TRAPDOOR, -1);                      // ... and not a place to stand on
    }

    public static AttributeSupplier.Builder createAttributes() {
        return PathfinderMob.createMobAttributes().add(Attributes.MAX_HEALTH, 20).add(Attributes.MOVEMENT_SPEED, 0.25).add(Attributes.FOLLOW_RANGE, 16);
    }

    /** Creates the NPC on the server, already carrying its identity before clients learn about it. */
    public static Optional<QingNpcEntity> spawn(ServerLevel level, CharacterDefinition character, Vec3 pos, float yaw) {
        QingNpcEntity npc = new QingNpcEntity(ModEntities.QING_NPC, level);
        npc.setCharacterId(character.id());
        npc.moveTo(pos.x, pos.y, pos.z, yaw, 0);
        npc.setYBodyRot(yaw);
        npc.setYHeadRot(yaw);
        return level.addFreshEntity(npc) ? Optional.of(npc) : Optional.empty();
    }

    @Override
    protected void defineSynchedData(SynchedEntityData.Builder builder) {
        super.defineSynchedData(builder);
        builder.define(CHARACTER, "");
    }

    public String getCharacterId() {
        return entityData.get(CHARACTER);
    }

    public Optional<CharacterDefinition> getCharacter() {
        return CharacterRegistry.get(getCharacterId());
    }

    public void setCharacterId(String id) {
        if (level().isClientSide) throw new IllegalStateException("Only the server may set a character id");
        entityData.set(CHARACTER, id);
    }

    @Override
    protected Component getTypeName() {
        return getCharacter().<Component>map(c -> Component.literal(c.name())).orElseGet(super::getTypeName);
    }

    @Override
    public void addAdditionalSaveData(CompoundTag tag) {
        super.addAdditionalSaveData(tag);
        tag.putString(TAG_CHARACTER, getCharacterId());
    }

    @Override
    public void readAdditionalSaveData(CompoundTag tag) {
        super.readAdditionalSaveData(tag);
        String id = tag.getString(TAG_CHARACTER);
        // An id this version does not know is kept as it is, so a later version can still restore the character.
        if (CharacterRegistry.get(id).isEmpty()) EmpiresMod.LOG.warn("NPC {} has unknown character id '{}'", getUUID(), id);
        entityData.set(CHARACTER, id);
    }

    @Override
    protected void registerGoals() {
        goalSelector.addGoal(0, new FloatGoal(this));
        goalSelector.addGoal(5, new WaterAvoidingRandomStrollGoal(this, STROLL_SPEED) {
            @Override public boolean canUse() { return busyTicks == 0 && super.canUse(); }
            @Override public boolean canContinueToUse() { return busyTicks == 0 && super.canContinueToUse(); }
        });
        goalSelector.addGoal(6, new LookAtPlayerGoal(this, Player.class, 6));
        goalSelector.addGoal(7, new RandomLookAroundGoal(this));
    }

    /** Counted here and not in the AI step, which does not run for an NPC that was placed with NoAI. */
    @Override
    public void tick() {
        super.tick();
        if (busyTicks > 0) busyTicks--;
        if (level() instanceof ServerLevel l && tickCount % 4 == 0) doors(l);
    }

    /** Opens a palace door on its way and closes it again behind itself, once nobody stands in it. */
    private void doors(ServerLevel l) {
        if (openedDoor != null && tickCount > closeAt) { if (PalaceUse.clear(l, openedDoor)) { PalaceUse.toggle(l, openedDoor, false); openedDoor = null; } else closeAt = tickCount + 20; }
        if (getNavigation().isDone()) return;
        for (BlockPos p : BlockPos.betweenClosed(blockPosition().offset(-1, 0, -1), blockPosition().offset(1, 1, 1))) if (PalaceUse.closedDoor(l.getBlockState(p))) { BlockPos door = p.immutable(); if (PalaceUse.toggle(l, door, true)) { openedDoor = door; closeAt = tickCount + 60; } return; }
    }

    @Override
    protected PathNavigation createNavigation(Level level) {
        GroundPathNavigation n = new GroundPathNavigation(this, level); n.setCanOpenDoors(true); n.setCanPassDoors(true); return n;
    }

    /** True on the server while an action plays; the NPC does not stroll meanwhile. */
    public boolean isBusy() {
        return busyTicks > 0;
    }

    /** Plays one of the character's own actions for everybody nearby. Returns false when the character does not have it. */
    public boolean playAction(String action) {
        Integer ticks = level().isClientSide ? null : getCharacter().map(c -> c.actionTicks().get(action)).orElse(null);
        if (ticks == null) return false;
        busyTicks = ticks + ACTION_RECOVERY_TICKS;
        getNavigation().stop();
        triggerAnim(ACTION, action);
        return true;
    }

    @Override
    protected InteractionResult mobInteract(Player player, InteractionHand hand) {
        if (hand != InteractionHand.MAIN_HAND) return InteractionResult.PASS;
        if (!level().isClientSide) getCharacter().ifPresent(c -> {
            // Everybody who asks gets an answer; a greeting already under way is not started again.
            player.displayClientMessage(Component.translatable("message.empires.introduce", c.name(), c.nameZh(), c.role()), true);
            if (busyTicks == 0) {
                getLookControl().setLookAt(player, 30, 30);
                playAction(c.greeting());
            }
        });
        return InteractionResult.sidedSuccess(level().isClientSide);
    }

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
        controllers.add(new AnimationController<>(this, MAIN, 4, state -> {
            state.getController().setAnimationSpeed(state.isMoving() ? WALK_CYCLE_SPEED : 1);
            return state.setAndContinue(state.isMoving() ? WALK : IDLE);
        }));
        AnimationController<QingNpcEntity> actions = new AnimationController<>(this, ACTION, 3, state -> PlayState.STOP);
        CharacterRegistry.all().stream().flatMap(c -> c.actions().stream()).distinct()
                .forEach(name -> actions.triggerableAnim(name, RawAnimation.begin().then(name, Animation.LoopType.PLAY_ONCE)));
        controllers.add(actions);
    }

    @Override
    public AnimatableInstanceCache getAnimatableInstanceCache() {
        return cache;
    }
}
