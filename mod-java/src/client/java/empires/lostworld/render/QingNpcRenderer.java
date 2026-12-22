package empires.lostworld.render;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import empires.lostworld.character.CharacterDefinition;
import empires.lostworld.entity.QingNpcEntity;
import java.util.IdentityHashMap;
import java.util.Map;
import net.fabricmc.loader.api.FabricLoader;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.culling.Frustum;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import org.jetbrains.annotations.Nullable;
import org.joml.Matrix4f;
import software.bernie.geckolib.cache.object.BakedGeoModel;
import software.bernie.geckolib.cache.object.GeoBone;
import software.bernie.geckolib.renderer.GeoEntityRenderer;

/**
 * Draws characters from {@link NpcMesh} instead of cube by cube. Detail and animation rate follow the size of a model pixel on the screen,
 * so a spyglass or a large window brings the full model back.
 */
public class QingNpcRenderer extends GeoEntityRenderer<QingNpcEntity> {
    /** GeckoLib's own drawing, for comparison: -Dempires.classicRendering=true. */
    public static boolean classic = Boolean.getBoolean("empires.classicRendering");
    /** The models are 32 px tall without the hat, like the vanilla player model, and use the vanilla player's scale. */
    private static final float PLAYER_SCALE = 0.9375F;
    /** Screen pixels per model pixel down to which full detail, then medium detail, is used. */
    private static final double FULL_DETAIL = 3, MEDIUM_DETAIL = 1.5;
    /** Shader packs draw the scene again from the sun, where faces turned away from the camera do count. */
    private static final boolean SHADERS_POSSIBLE = FabricLoader.getInstance().isModLoaded("iris");

    /** A resource reload creates a new renderer, so meshes of old models are dropped with it. */
    private final Map<BakedGeoModel, NpcMesh> meshes = new IdentityHashMap<>();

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

    @Override
    public void preRender(PoseStack stack, QingNpcEntity npc, BakedGeoModel model, @Nullable MultiBufferSource buffers, @Nullable VertexConsumer buffer, boolean isReRender, float partialTick, int light, int overlay, int colour) {
        NpcPose pose = NpcPose.of(npc);
        if (classic) {
            pose.due = true;
        } else {
            double distance = Math.sqrt(entityRenderDispatcher.distanceToSqr(npc));
            Matrix4f view = stack.last().pose();
            // In the level the camera is the origin. In a menu it is not, and the NPC is drawn in full.
            boolean inLevel = Math.abs(Math.sqrt(view.m30() * view.m30() + view.m31() * view.m31() + view.m32() * view.m32()) - distance) < 1.5;
            pose.prepare(meshes.computeIfAbsent(model, NpcMesh::new), inLevel ? detail(distance) : 0, inLevel && !SHADERS_POSSIBLE, npc.tickCount + npc.getId());
        }
        super.preRender(stack, npc, model, buffers, buffer, isReRender, partialTick, light, overlay, colour);
    }

    private static int detail(double distance) {
        Minecraft mc = Minecraft.getInstance();
        double fov = mc.options.fov().get() * (mc.player == null ? 1 : mc.player.getFieldOfViewModifier());
        double pixels = mc.getWindow().getHeight() / (2 * Math.tan(Math.toRadians(fov) / 2)) / Math.max(distance, 0.1) * PLAYER_SCALE / 16;
        return pixels >= FULL_DETAIL ? 0 : pixels >= MEDIUM_DETAIL ? 1 : 2;
    }

    /** Called once per top-level bone; the mesh holds all of them, so the first call draws everything. */
    @Override
    public void renderRecursively(PoseStack stack, QingNpcEntity npc, GeoBone bone, RenderType type, MultiBufferSource buffers, VertexConsumer buffer, boolean isReRender, float partialTick, int light, int overlay, int colour) {
        if (classic) {
            super.renderRecursively(stack, npc, bone, type, buffers, buffer, isReRender, partialTick, light, overlay, colour);
            return;
        }
        NpcPose pose = NpcPose.of(npc);
        if (bone != pose.mesh.source.topLevelBones().getFirst()) return;
        if (pose.due) pose.mesh.capture(pose.bones);
        pose.mesh.draw(stack.last().pose(), pose.bones, pose.level, pose.cull, buffer, light, overlay, colour);
    }
}
