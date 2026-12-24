package empires.lostworld;

import empires.lostworld.registry.ModEntities;
import empires.lostworld.render.PalaceClient;
import empires.lostworld.render.QingNpcRenderer;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;

public final class EmpiresClient implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        EntityRendererRegistry.register(ModEntities.QING_NPC, QingNpcRenderer::new);
        PalaceClient.register();
    }
}
