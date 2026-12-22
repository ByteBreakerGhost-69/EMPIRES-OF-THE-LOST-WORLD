package empires.lostworld;

import empires.lostworld.character.CharacterRegistry;
import empires.lostworld.command.EmpiresCommand;
import empires.lostworld.registry.ModEntities;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.minecraft.resources.ResourceLocation;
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
        CommandRegistrationCallback.EVENT.register((dispatcher, access, environment) -> EmpiresCommand.register(dispatcher));
        LOG.info("Loaded {} characters", CharacterRegistry.all().size());
    }
}
