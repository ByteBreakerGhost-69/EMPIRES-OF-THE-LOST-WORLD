package empires.lostworld.palace;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.entity.vehicle.DismountHelper;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

/** The invisible place on a chair, a couch or a bed. It exists only while somebody sits there and is never saved. */
public final class SeatEntity extends Entity {
    private BlockPos seat = BlockPos.ZERO;
    private Direction front = Direction.NORTH;

    public SeatEntity(EntityType<? extends SeatEntity> t, Level l) { super(t, l); noPhysics = true; }

    /** Seats a player at the given height in sixteenths. False when the place is taken. */
    static boolean sit(ServerLevel l, BlockPos p, Direction front, int height, Player who) {
        if (!l.getEntitiesOfClass(SeatEntity.class, new AABB(p)).isEmpty()) { who.displayClientMessage(Component.translatable("use.empires.taken"), true); return false; }
        SeatEntity s = new SeatEntity(PalaceEntities.SEAT, l); s.seat = p.immutable(); s.front = front; s.moveTo(p.getX() + .5, p.getY() + height / 16.0, p.getZ() + .5, front.toYRot(), 0);
        if (!l.addFreshEntity(s)) return false;
        who.setYRot(front.toYRot()); who.setYHeadRot(front.toYRot());
        if (!who.startRiding(s)) { s.discard(); return false; }
        return true;
    }

    @Override public void tick() { super.tick(); if (!level().isClientSide && (getPassengers().isEmpty() || level().getBlockState(seat).isAir())) discard(); }
    @Override protected void defineSynchedData(SynchedEntityData.Builder b) {}
    @Override protected void readAdditionalSaveData(CompoundTag t) {}
    @Override protected void addAdditionalSaveData(CompoundTag t) {}
    @Override public boolean isPickable() { return false; }

    /** Gets up towards the front, or to a side, never into the wall behind. */
    @Override public Vec3 getDismountLocationForPassenger(LivingEntity who) {
        for (int far = 1; far <= 2; far++) for (Direction d : new Direction[] {front, front.getClockWise(), front.getCounterClockWise()}) {
            Vec3 v = DismountHelper.findSafeDismountLocation(who.getType(), level(), seat.relative(d, far), false); if (v != null) return v;
        }
        return new Vec3(getX(), seat.getY() + 1.05, getZ());
    }
}
