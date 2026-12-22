package empires.lostworld.render;

import empires.lostworld.character.CharacterDefinition;
import empires.lostworld.entity.QingNpcEntity;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import software.bernie.geckolib.animation.AnimationState;
import software.bernie.geckolib.cache.object.GeoBone;
import software.bernie.geckolib.constant.DataTickets;
import software.bernie.geckolib.model.GeoModel;
import software.bernie.geckolib.model.data.EntityModelData;

/** Picks model, texture and animations from the entity's character. Never called for an unknown character: the renderer skips those. */
public class QingNpcModel extends GeoModel<QingNpcEntity> {
    /** The head carries hat, beard and beads collar; a wider turn would push them through the shoulders. */
    private static final float MAX_HEAD_TURN = 35;

    private static CharacterDefinition character(QingNpcEntity npc) {
        return npc.getCharacter().orElseThrow(() -> new IllegalStateException("Unknown character " + npc.getCharacterId()));
    }

    @Override
    public ResourceLocation getModelResource(QingNpcEntity npc) {
        return character(npc).model();
    }

    @Override
    public ResourceLocation getTextureResource(QingNpcEntity npc) {
        return character(npc).texture();
    }

    @Override
    public ResourceLocation getAnimationResource(QingNpcEntity npc) {
        return character(npc).animation();
    }

    @Override
    public RenderType getRenderType(QingNpcEntity npc, ResourceLocation texture) {
        return RenderType.entityCutoutNoCull(texture);
    }

    /** Distant NPCs keep their last pose for a few frames instead of being animated again. */
    @Override
    public void handleAnimations(QingNpcEntity npc, long instanceId, AnimationState<QingNpcEntity> state, float partialTick) {
        if (NpcPose.of(npc).due) super.handleAnimations(npc, instanceId, state, partialTick);
    }

    @Override
    public void setCustomAnimations(QingNpcEntity npc, long instanceId, AnimationState<QingNpcEntity> state) {
        GeoBone head = getAnimationProcessor().getBone("head");
        EntityModelData look = state.getData(DataTickets.ENTITY_MODEL_DATA);
        if (head == null || look == null) return;
        head.setRotX(head.getRotX() + Mth.clamp(look.headPitch(), -20, 20) * Mth.DEG_TO_RAD);
        head.setRotY(head.getRotY() + Mth.clamp(look.netHeadYaw(), -MAX_HEAD_TURN, MAX_HEAD_TURN) * Mth.DEG_TO_RAD);
    }
}
