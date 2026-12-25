package empires.lostworld.qa;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import empires.lostworld.construction.ConstructionManager;
import empires.lostworld.construction.ProductionPermit;
import empires.lostworld.construction.Project;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.core.BlockPos;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.storage.LevelResource;
import net.minecraft.world.phys.Vec3;

/**
 * Builds with a permit in a world that carries the name of the production world, through the ordinary commands, and changes nothing else: no rule, no time, no weather, no character. The player is put back where it stood.
 * It never goes on with a project that is already there. In a rehearsal it first tries everything that must be refused, and it can make the work fail in three ways.
 */
final class QaProduction {
    private final QaClient qa;
    private final QaConstruction site;
    private final Minecraft mc = Minecraft.getInstance();
    private final JsonObject order;
    private final boolean rehearsal;
    private final JsonArray refusals = new JsonArray();
    private Vec3 stood;
    private float yaw, pitch;
    private CompoundTag rules;
    private String permit;
    private long began;

    QaProduction(QaClient qa) { this.qa = qa; site = new QaConstruction(qa); order = site.order; rehearsal = order.has("rehearsal") && order.get("rehearsal").getAsBoolean(); }

    // ------------------------------------------------------------ in and out
    private void open(boolean first) {
        qa.step(0, () -> mc.createWorldOpenFlows().openWorld(order.get("world").getAsString(), () -> { throw new IllegalStateException("world did not open"); }));
        qa.until(2400, () -> mc.level != null && mc.player != null && mc.screen == null && mc.getSingleplayerServer() != null);
        qa.step(40, () -> {
            mc.options.hideGui = true; mc.options.fov().set(60); mc.options.enableVsync().set(false); mc.options.framerateLimit().set(260);
            site.server(() -> { ServerPlayer p = player(); if (first) { JsonArray s = order.has("stand") ? order.getAsJsonArray("stand") : null; stood = s == null ? p.position() : new Vec3(s.get(0).getAsDouble(), s.get(1).getAsDouble(), s.get(2).getAsDouble()); yaw = s == null ? p.getYRot() : s.get(3).getAsFloat(); pitch = s == null ? p.getXRot() : s.get(4).getAsFloat(); rules = qa.level().getGameRules().createTag(); } p.setGameMode(GameType.SPECTATOR); });
            site.need(ConstructionManager.isProduction(name()), "this is not the production world: " + name());
        });
    }

    /** The world is left as a player would leave it: standing where it stood, in creative mode, with the same rules. */
    private void leave(boolean last) {
        qa.step(20, () -> { qa.aim(yaw, pitch); site.server(() -> { ServerPlayer p = player(); p.setGameMode(GameType.CREATIVE); p.getAbilities().flying = false; p.onUpdateAbilities(); p.teleportTo(qa.level(), stood.x, stood.y, stood.z, yaw, pitch); }); });
        if (last) qa.step(0, () -> { boolean same = qa.level().getGameRules().createTag().equals(rules); qa.report.addProperty("game_rules_unchanged", same); qa.report.addProperty("characters_placed", site.manager().projects.values().stream().mapToInt(p -> p.characters().size()).sum()); site.need(same, "a game rule changed"); });
        qa.step(0, () -> mc.level.disconnect()); qa.step(0, () -> { mc.disconnect(); mc.setScreen(new TitleScreen()); }); qa.until(2400, () -> mc.getSingleplayerServer() == null);
    }

    private ServerPlayer player() { return mc.getSingleplayerServer().getPlayerList().getPlayers().getFirst(); }
    private String name() { return mc.getSingleplayerServer().getWorldData().getLevelName(); }
    private Path file() { return mc.getSingleplayerServer().getWorldPath(LevelResource.ROOT).resolve("empires_construction").resolve(ProductionPermit.FILE); }
    private void write(String text) { try { if (text == null) Files.deleteIfExists(file()); else Files.writeString(file(), text); } catch (IOException e) { throw new IllegalStateException(e); } }
    private void picture(String n, double x, double y, double z, double tx, double ty, double tz) { site.picture(n, x, y, z, tx, ty, tz); }

    // ------------------------------------------------------------ what must be refused
    /** Tries a command that has to be refused, and looks whether it was. */
    private void refused(String what, String text, String command) {
        write(text); int before = site.manager().projects.size(); site.type(command); boolean no = !site.manager().busy() && site.manager().projects.size() == before && !site.manager().isTestWorld();
        JsonObject o = new JsonObject(); o.addProperty("case", what); o.addProperty("refused", no); refusals.add(o); site.need(no, "not refused: " + what);
    }

    private String changed(String key, String value) { JsonObject o = JsonParser.parseString(permit).getAsJsonObject(); o.addProperty(key, value); return o.toString(); }

    private void refusals() {
        qa.step(0, () -> {
            try { permit = Files.readString(file()); } catch (IOException e) { throw new IllegalStateException(e); } String start = "empires construct start " + site.code(), x = JsonParser.parseString(permit).getAsJsonObject().get("x").getAsString();
            refused("no permit", null, start); refused("no permit, declared a test world", null, "empires construct testworld " + name()); refused("damaged permit", permit.substring(0, permit.length() / 2), start);
            refused("permit for a place one block away", changed("x", String.valueOf(Integer.parseInt(x) + 1)), start); refused("permit for another blueprint", changed("blueprint", "taihedian"), start); refused("permit for another revision", changed("blueprint_sha256", "0".repeat(64)), start); refused("permit from another folder", changed("folder", "0".repeat(64)), start);
            refused("permit without the words of the owner", changed("owner_words", ""), start); refused("permit without a backup", changed("backup_sha256", ""), start); refused("replacing existing blocks", permit, "empires construct start replacing " + site.code());
            qa.report.add("refusals", refusals); site.need(site.digest().equals(site.before), "blocks changed"); write(permit);
        });
    }

    // ------------------------------------------------------------ phases
    void build() {
        open(true); qa.step(40, () -> qa.camera(new Vec3(site.x0 + 100, 107, site.z0 + 122), new Vec3(site.x0 + 39, 67, site.z0 + 50))); qa.until(2400, () -> mc.levelRenderer.hasRenderedAllSections());
        qa.step(0, () -> { site.need(site.manager().projects.values().stream().allMatch(p -> p.state == Project.State.ROLLED_BACK), "a project is already here; it is not continued"); site.before = site.digest(); site.type("empires construct preview jingren_gong " + site.x0 + " 64 " + site.z0); });
        qa.until(2400, () -> !site.manager().busy()); if (rehearsal && order.has("refusals")) refusals();
        qa.step(0, () -> { began = System.nanoTime(); site.type("empires construct start " + site.code()); site.need(site.manager().busy(), "did not start"); });
        if (rehearsal && order.has("kill_at")) {
            qa.until(200, () -> !site.manager().projects.isEmpty()); qa.until(6000, () -> site.project().state == Project.State.BUILDING && site.project().percent() >= order.get("kill_at").getAsInt());
            qa.step(0, () -> { System.out.println("QA_CRASH at " + site.project().percent() + " percent, " + site.project().done.size() + " units"); System.out.flush(); Runtime.getRuntime().halt(137); });
        }
        BlockPos ridge = new BlockPos(site.x0 + 39, 84, site.z0 + 48);
        if (rehearsal && order.has("foreign_at")) { qa.until(200, () -> !site.manager().projects.isEmpty()); qa.until(6000, () -> site.project().percent() >= order.get("foreign_at").getAsInt()); qa.step(0, () -> { site.need(qa.level().getBlockState(ridge).isAir(), "the roof is already there"); site.server(() -> qa.level().setBlock(ridge, net.minecraft.world.level.block.Blocks.DIAMOND_BLOCK.defaultBlockState(), 2 | 16)); }); }
        qa.until(12000, () -> !site.manager().busy()); if (rehearsal && order.has("break_at_end")) qa.step(0, () -> site.server(() -> qa.level().setBlock(ridge, net.minecraft.world.level.block.Blocks.AIR.defaultBlockState(), 2 | 16)));
        qa.step(20, () -> {}); qa.step(0, () -> qa.shot("02_after_the_work"));
        qa.step(0, () -> { Project p = site.project(); JsonObject o = p.report(); o.addProperty("state", p.state.name()); o.addProperty("seconds", Math.round((System.nanoTime() - began) / 1e8) / 10.0); o.addProperty("same_as_blueprint", p.worldDigest().equals(site.blueprint().sha256)); qa.report.add("placement", o); site.need(p.state == Project.State.COMPLETE && p.worldDigest().equals(site.blueprint().sha256), p.state + " " + p.note); });
        picture("10_compound_southeast", 100, 42, 122, 39, 2, 50); picture("11_compound_southwest", -24, 34, 120, 40, 2, 48); picture("12_top", 39, 95, 47.6, 39, 0, 47.5); picture("20_gate", 39.5, 2.4, 106, 39.5, 5, 92); picture("21_front_court", 23, 3, 88, 44, 8, 56);
        picture("22_main_hall_front", 39.5, 4, 78, 39.5, 8.5, 56); picture("24_roof", 68, 24, 52, 54, 16, 49); picture("30_throne", 39.5, 4.4, 55, 39.5, 4.6, 44); picture("34_bedroom", 33.5, 4.8, 19.5, 21, 2.8, 12); picture("50_rear_court", 44, 6, 36, 20, 3, 30);
        leave(false); open(false); qa.step(40, () -> qa.camera(new Vec3(site.x0 + 39, 95, site.z0 + 130), new Vec3(site.x0 + 39, 67, site.z0 + 50)));
        qa.step(0, () -> { Project p = site.project(); JsonObject o = new JsonObject(); o.addProperty("state", p.state.name()); o.addProperty("same_as_blueprint", p.worldDigest().equals(site.blueprint().sha256)); qa.report.add("after_reopening", o); site.need(p.state == Project.State.COMPLETE && p.worldDigest().equals(site.blueprint().sha256), "changed after reopening"); });
        leave(true);
    }

    /** The way back. It has to work without any permit. */
    void rollback() {
        open(true); qa.step(40, () -> qa.camera(new Vec3(site.x0 + 100, 107, site.z0 + 122), new Vec3(site.x0 + 39, 67, site.z0 + 50)));
        qa.step(0, () -> { qa.report.addProperty("permit_present", Files.exists(file())); began = System.nanoTime(); site.type("empires construct rollback " + site.project().id + " " + site.manager().rollbackCode(site.project())); site.need(site.manager().busy(), "the rollback did not start"); }); qa.until(12000, () -> !site.manager().busy());
        qa.step(0, () -> { Project p = site.project(); JsonObject o = p.report(); o.addProperty("state", p.state.name()); o.addProperty("seconds", Math.round((System.nanoTime() - began) / 1e8) / 10.0); boolean same = site.digest().equals(p.backup.digest()); o.addProperty("site_exactly_as_in_the_backup_of_the_tool", same); qa.report.add("rollback", o); site.need(p.state == Project.State.ROLLED_BACK && same, p.state + " " + p.note); });
        qa.step(100, () -> {}); picture("70_after_rollback", 100, 42, 122, 39, 2, 50); qa.step(0, () -> site.need(qa.level().getBlockState(new BlockPos(site.x0 + 39, 84, site.z0 + 48)).isAir(), "a roof is left")); leave(true);
    }
}
