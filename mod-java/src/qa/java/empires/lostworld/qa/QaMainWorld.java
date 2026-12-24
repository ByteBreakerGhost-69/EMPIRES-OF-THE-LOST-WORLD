package empires.lostworld.qa;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.mojang.serialization.JsonOps;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.Optional;
import net.minecraft.SharedConstants;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.core.BlockPos;
import net.minecraft.core.HolderSet;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.RegistryOps;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.Difficulty;
import net.minecraft.world.level.GameRules;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.LevelSettings;
import net.minecraft.world.level.WorldDataConfiguration;
import net.minecraft.world.level.chunk.ChunkGenerator;
import net.minecraft.world.level.levelgen.FlatLevelSource;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.level.levelgen.WorldOptions;
import net.minecraft.world.level.levelgen.flat.FlatLayerInfo;
import net.minecraft.world.level.levelgen.flat.FlatLevelGeneratorSettings;
import net.minecraft.world.level.levelgen.presets.WorldPresets;

/** Creates the world of the project from WORLD-CONFIG.json, reads back what Minecraft made of it, saves and closes. It places no block. */
final class QaMainWorld {
    private final QaClient qa;
    private final Minecraft mc = Minecraft.getInstance();
    private final JsonObject c;

    QaMainWorld(QaClient qa) { this.qa = qa; try { c = JsonParser.parseString(Files.readString(Path.of(System.getProperty("empires.qa.site")))).getAsJsonObject(); } catch (IOException e) { throw new IllegalStateException(e); } }

    void create() {
        JsonObject g = c.getAsJsonObject("generator"), at = c.getAsJsonObject("spawn"); String folder = c.get("folder").getAsString(); int x = at.get("x").getAsInt(), y = at.get("y").getAsInt(), z = at.get("z").getAsInt();
        qa.step(0, () -> {
            if (!SharedConstants.getCurrentVersion().getName().equals(c.get("minecraft").getAsString())) throw new IllegalStateException("wrong Minecraft version");
            GameRules rules = new GameRules(); LevelSettings s = new LevelSettings(c.get("level_name").getAsString(), GameType.byName(c.get("game_mode").getAsString()), false, Difficulty.byName(c.get("difficulty").getAsString()), c.get("commands_allowed").getAsBoolean(), rules, WorldDataConfiguration.DEFAULT);
            mc.createWorldOpenFlows().createFreshLevel(folder, s, new WorldOptions(c.get("seed").getAsLong(), g.get("structures").getAsBoolean(), false), r -> {
                FlatLevelGeneratorSettings f = new FlatLevelGeneratorSettings(Optional.of(HolderSet.direct()), r.registryOrThrow(Registries.BIOME).getHolderOrThrow(ResourceKey.create(Registries.BIOME, ResourceLocation.parse(g.get("biome").getAsString()))), List.of()); List<FlatLayerInfo> layers = new ArrayList<>();
                for (JsonElement e : g.getAsJsonArray("layers_bottom_to_top")) layers.add(new FlatLayerInfo(e.getAsJsonObject().get("height").getAsInt(), BuiltInRegistries.BLOCK.getOptional(ResourceLocation.parse(e.getAsJsonObject().get("block").getAsString())).orElseThrow()));
                f.getLayersInfo().addAll(layers); f.updateLayers(); return r.registryOrThrow(Registries.WORLD_PRESET).getHolderOrThrow(WorldPresets.FLAT).value().createWorldDimensions().replaceOverworldGenerator(r, new FlatLevelSource(f));
            }, mc.screen);
        });
        qa.until(2400, () -> mc.level != null && mc.player != null && mc.screen == null && mc.getSingleplayerServer() != null);
        qa.step(40, () -> { c.getAsJsonObject("game_rules").entrySet().forEach(e -> qa.command("gamerule " + e.getKey() + " " + e.getValue().getAsString())); qa.command("setworldspawn " + x + " " + y + " " + z); qa.command("tp @a " + (x + .5) + " " + y + " " + (z + .5) + " 0 0"); });
        qa.step(0, () -> { MinecraftServer s = Objects.requireNonNull(mc.getSingleplayerServer()); s.executeBlocking(() -> qa.report.add("made", read(s, x, z))); });
        qa.step(0, () -> mc.level.disconnect()); qa.step(0, () -> { mc.disconnect(); mc.setScreen(new TitleScreen()); }); qa.until(2400, () -> mc.getSingleplayerServer() == null);
    }

    private JsonObject read(MinecraftServer s, int x, int z) {
        ServerLevel l = s.overworld(); JsonObject o = new JsonObject(); o.addProperty("minecraft", SharedConstants.getCurrentVersion().getName()); o.addProperty("data_version", SharedConstants.getCurrentVersion().getDataVersion().getVersion()); o.addProperty("level_name", s.getWorldData().getLevelName()); o.addProperty("seed", l.getSeed()); o.addProperty("structures", s.getWorldData().worldGenOptions().generateStructures());
        o.add("generator", ChunkGenerator.CODEC.encodeStart(RegistryOps.create(JsonOps.INSTANCE, s.registryAccess()), l.getChunkSource().getGenerator()).getOrThrow());
        o.addProperty("min_y", l.getMinBuildHeight()); o.addProperty("max_y_exclusive", l.getMaxBuildHeight()); o.addProperty("surface_block_y_at_spawn", l.getHeight(Heightmap.Types.WORLD_SURFACE, x, z) - 1); o.addProperty("surface_block_at_spawn", BuiltInRegistries.BLOCK.getKey(l.getBlockState(new BlockPos(x, l.getHeight(Heightmap.Types.WORLD_SURFACE, x, z) - 1, z)).getBlock()).toString());
        o.addProperty("spawn", l.getSharedSpawnPos().toShortString()); o.addProperty("game_mode", s.getWorldData().getGameType().getName()); o.addProperty("difficulty", l.getDifficulty().getKey()); o.addProperty("commands_allowed", s.getWorldData().isAllowCommands()); o.addProperty("world_border", l.getWorldBorder().getSize());
        JsonObject rules = new JsonObject(); c.getAsJsonObject("game_rules").keySet().forEach(k -> rules.addProperty(k, l.getGameRules().createTag().getString(k))); o.add("game_rules", rules); return o;
    }
}
