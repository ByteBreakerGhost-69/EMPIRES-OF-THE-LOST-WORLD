package empires.lostworld.render;

import com.mojang.blaze3d.vertex.PoseStack;
import empires.lostworld.character.CharacterDefinition;
import empires.lostworld.entity.QingNpcEntity;
import net.minecraft.client.renderer.culling.Frustum;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import software.bernie.geckolib.cache.object.BakedGeoModel;
import software.bernie.geckolib.renderer.GeoEntityRenderer;

public class QingNpcRenderer extends GeoEntityRenderer<QingNpcEntity> {
    /** The models are 32 px tall without the hat, like the vanilla player model, and use the vanilla player's scale. */
    private static final float PLAYER_SCALE = 0.9375F;

    public QingNpcRenderer(EntityRendererProvider.Context context) {
        super(context, new QingNpcModel());
        shadowRadius = 0.5F;
    }

    /** A character this client does not know is not drawn at all, rather than shown as somebody else. */
    @Override
    public boolean shouldRender(QingNpcEntity npc, Frustum frustum, double x, double y, double z) {
        return npc.getCharacter().isPresent() && super.shouldRender(npc, frustum, x, y, z);
    }

    @Override
    public void scaleModelForRender(float width, float height, PoseStack pose, QingNpcEntity npc, BakedGeoModel model, boolean isReRender, float partialTick, int light, int overlay) {
        float scale = PLAYER_SCALE * npc.getCharacter().map(CharacterDefinition::scale).orElse(1F);
        super.scaleModelForRender(width * scale, height * scale, pose, npc, model, isReRender, partialTick, light, overlay);
    }
}
