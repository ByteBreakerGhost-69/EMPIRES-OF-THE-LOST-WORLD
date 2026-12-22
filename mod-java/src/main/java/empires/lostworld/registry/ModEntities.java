package empires.lostworld.registry;

import empires.lostworld.EmpiresMod;
import empires.lostworld.entity.QingNpcEntity;
import net.fabricmc.fabric.api.object.builder.v1.entity.FabricDefaultAttributeRegistry;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;

public final class ModEntities {
    /** One entity type for the whole collection; the character id decides model, texture and animations. */
    public static final EntityType<QingNpcEntity> QING_NPC = Registry.register(BuiltInRegistries.ENTITY_TYPE, EmpiresMod.id("qing_npc"),
            EntityType.Builder.of(QingNpcEntity::new, MobCategory.MISC).sized(0.6F, 1.95F).eyeHeight(1.6F)
                    .clientTrackingRange(8).updateInterval(3).build());

    private ModEntities() {}

    public static void register() {
        FabricDefaultAttributeRegistry.register(QING_NPC, QingNpcEntity.createAttributes());
    }
}
