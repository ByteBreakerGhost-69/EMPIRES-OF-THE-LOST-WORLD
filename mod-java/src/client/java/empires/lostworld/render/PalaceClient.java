package empires.lostworld.render;

import net.minecraft.world.item.ItemStack;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.client.model.geom.ModelLayers;
import net.minecraft.client.model.HumanoidModel;
import net.minecraft.client.Minecraft;
import net.fabricmc.fabric.api.client.rendering.v1.ArmorRenderer;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import empires.lostworld.palace.PalaceBlock;
import empires.lostworld.palace.PalaceBlocks;
import empires.lostworld.palace.PalaceEntities;
import empires.lostworld.palace.ReadPayload;
import java.util.ArrayList;
import java.util.List;
import net.fabricmc.fabric.api.blockrenderlayer.v1.BlockRenderLayerMap;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.minecraft.client.gui.screens.inventory.BookViewScreen;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.blockentity.BlockEntityRenderer;
import net.minecraft.client.renderer.blockentity.BlockEntityRendererProvider;
import net.minecraft.client.renderer.blockentity.BlockEntityRenderers;
import net.minecraft.client.renderer.entity.ItemRenderer;
import net.minecraft.client.renderer.entity.NoopRenderer;
import net.minecraft.client.resources.language.I18n;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.ItemDisplayContext;

/** Pictures and screens of the interactive palace. */
public final class PalaceClient {
    private PalaceClient() {}

    public static void register() {
        PalaceBlocks.ALL.values().stream().filter(b -> PalaceBlocks.info(b).cutout()).forEach(b -> BlockRenderLayerMap.INSTANCE.putBlock(b, RenderType.cutout()));
        EntityRendererRegistry.register(PalaceEntities.SEAT, NoopRenderer::new); BlockEntityRenderers.register(PalaceEntities.TABLE, OnTable::new); MirrorRenderer.register(); ArmorRenderer.register(PalaceClient::robe, PalaceEntities.DRAGON_ROBE);
        ClientPlayNetworking.registerGlobalReceiver(ReadPayload.TYPE, (p, c) -> {
            List<Component> pages = new ArrayList<>(); for (int n = 1; I18n.exists("read.empires." + p.topic() + "." + n); n++) pages.add(Component.translatable("read.empires." + p.topic() + "." + n)); c.client().setScreen(new BookViewScreen(new BookViewScreen.BookAccess(pages)));
        });
    }

    private static HumanoidModel<LivingEntity> robe;

    /** The dragon robe reaches down to the shoes; ordinary chest armour would end at the belt. */
    private static void robe(PoseStack at, MultiBufferSource out, ItemStack stack, LivingEntity who, EquipmentSlot slot, int light, HumanoidModel<LivingEntity> body) {
        if (slot != EquipmentSlot.CHEST) return; if (robe == null) robe = new HumanoidModel<>(Minecraft.getInstance().getEntityModels().bakeLayer(ModelLayers.PLAYER_OUTER_ARMOR));
        body.copyPropertiesTo(robe); robe.setAllVisible(false); robe.body.visible = robe.leftArm.visible = robe.rightArm.visible = robe.leftLeg.visible = robe.rightLeg.visible = true;
        ArmorRenderer.renderPart(at, out, light, stack, robe, ResourceLocation.fromNamespaceAndPath("empires", "textures/models/armor/dragon_robe_layer_1.png"));
    }

    /** The thing that lies on a table. */
    private record OnTable(ItemRenderer items) implements BlockEntityRenderer<PalaceEntities.Table> {
        OnTable(BlockEntityRendererProvider.Context c) { this(c.getItemRenderer()); }
        @Override public void render(PalaceEntities.Table t, float part, PoseStack at, MultiBufferSource out, int light, int overlay) {
            if (t.isEmpty() || t.getLevel() == null) return; boolean block = t.getTheItem().getItem() instanceof BlockItem;
            at.pushPose(); at.translate(.5, block ? 1.25 : 1.02, .5); at.mulPose(Axis.YP.rotationDegrees(-t.getBlockState().getValue(PalaceBlock.FACING).toYRot())); if (!block) { at.mulPose(Axis.XP.rotationDegrees(90)); at.scale(.6F, .6F, .6F); }
            items.renderStatic(t.getTheItem(), ItemDisplayContext.FIXED, net.minecraft.client.renderer.LevelRenderer.getLightColor(t.getLevel(), t.getBlockPos().above()), overlay, at, out, t.getLevel(), 0); at.popPose();
        }
    }
}
