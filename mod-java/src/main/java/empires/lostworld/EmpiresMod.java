package empires.lostworld;

import empires.lostworld.character.CharacterRegistry;
import empires.lostworld.command.EmpiresCommand;
import empires.lostworld.construction.ConstructionCommand;
import empires.lostworld.construction.ConstructionManager;
import empires.lostworld.registry.GlazedRoofBlocks;
import empires.lostworld.registry.ModEntities;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.fabricmc.fabric.api.itemgroup.v1.ItemGroupEvents;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.CreativeModeTabs;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public final class EmpiresMod implements ModInitializer {
    public static final String ID = "empires";
    public static final Logger LOG = LoggerFactory.getLogger("Empires");

    public static ResourceLocation id(String path) {
        return ResourceLocation.fromNamespaceAndPath(ID, path);
    }

    @Override
    public void onInitialize() {
        CharacterRegistry.load();
        ModEntities.register();
        GlazedRoofBlocks.register();
        ItemGroupEvents.modifyEntriesEvent(CreativeModeTabs.BUILDING_BLOCKS).register(tab -> GlazedRoofBlocks.all().forEach(tab::accept));
        ConstructionManager.register();
        CommandRegistrationCallback.EVENT.register((dispatcher, access, environment) -> {
            EmpiresCommand.register(dispatcher);
            ConstructionCommand.register(dispatcher);
        });
        LOG.info("Loaded {} characters", CharacterRegistry.all().size());
    }
}
