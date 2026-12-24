package empires.lostworld;

import empires.lostworld.character.CharacterRegistry;
import empires.lostworld.command.EmpiresCommand;
import empires.lostworld.construction.ConstructionCommand;
import empires.lostworld.construction.ConstructionManager;
import empires.lostworld.registry.GlazedRoofBlocks;
import empires.lostworld.registry.ModEntities;
import empires.lostworld.palace.PalaceBlocks;
import empires.lostworld.palace.PalaceEntities;
import empires.lostworld.palace.PalaceUse;
import empires.lostworld.palace.ReadPayload;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.fabricmc.fabric.api.itemgroup.v1.FabricItemGroup;
import net.fabricmc.fabric.api.networking.v1.PayloadTypeRegistry;
import net.fabricmc.fabric.api.registry.LandPathNodeTypesRegistry;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.pathfinder.PathType;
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
        PalaceBlocks.register(); PalaceBlocks.registerDoors();
        PalaceEntities.register();
        PayloadTypeRegistry.playS2C().register(ReadPayload.TYPE, ReadPayload.CODEC);
        // An NPC neither walks through furniture nor climbs on it: the game treats the place above such a block as dangerous, and characters refuse that.
        PalaceBlocks.ALL.values().stream().filter(b -> !PalaceBlocks.info(b).full() && !PalaceBlocks.info(b).soft()).forEach(b -> LandPathNodeTypesRegistry.register(b, PalaceBlocks.info(b).is("door") ? (s, neighbour) -> neighbour ? null : PalaceUse.closedDoor(s) ? PathType.DOOR_WOOD_CLOSED : null : (s, neighbour) -> neighbour ? null : PathType.TRAPDOOR));
        Registry.register(BuiltInRegistries.CREATIVE_MODE_TAB, id("palace"), FabricItemGroup.builder().title(Component.translatable("itemGroup.empires.palace")).icon(() -> new ItemStack(PalaceBlocks.ALL.get("dragon_throne"))).displayItems((c, tab) -> { GlazedRoofBlocks.all().forEach(tab::accept); PalaceBlocks.ALL.values().forEach(tab::accept); tab.accept(PalaceEntities.DRAGON_ROBE); }).build());
        ConstructionManager.register();
        CommandRegistrationCallback.EVENT.register((dispatcher, access, environment) -> {
            EmpiresCommand.register(dispatcher);
            ConstructionCommand.register(dispatcher);
        });
        LOG.info("Loaded {} characters", CharacterRegistry.all().size());
    }
}
