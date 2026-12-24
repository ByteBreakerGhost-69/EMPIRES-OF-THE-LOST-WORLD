package empires.lostworld;

import empires.lostworld.registry.ModEntities;
import empires.lostworld.registry.PalaceBlocks;
import empires.lostworld.render.QingNpcRenderer;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.blockrenderlayer.v1.BlockRenderLayerMap;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.minecraft.client.renderer.RenderType;

public final class EmpiresClient implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        EntityRendererRegistry.register(ModEntities.QING_NPC, QingNpcRenderer::new);
        PalaceBlocks.ALL.values().stream().filter(b -> b.cutout).forEach(b -> BlockRenderLayerMap.INSTANCE.putBlock(b, RenderType.cutout()));
    }
}
