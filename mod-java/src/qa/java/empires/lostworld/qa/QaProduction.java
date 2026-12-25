package empires.lostworld.qa;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import empires.lostworld.construction.ConstructionManager;
import empires.lostworld.construction.ProductionPermit;
import empires.lostworld.construction.Project;
import empires.lostworld.construction.Survey;
import java.io.IOException;
import java.lang.reflect.Field;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.TitleScreen;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.storage.LevelResource;
import net.minecraft.world.phys.Vec3;

/**
 * Builds with a permit in a world that carries the name of the production world, through the ordinary commands, and changes nothing else: no rule, no time, no weather, no character. The player is put back where it stood.
 * Other buildings may already stand there; they are read before and after, and never touched. It never goes on with a project that is already there.
 * In a rehearsal it first tries everything that must be refused, and it can make the work fail in several ways.
 */
final class QaProduction {
    private final QaClient qa;
    private final QaConstruction site;
    private final Minecraft mc = Minecraft.getInstance();
    private final JsonObject order;
    private final boolean rehearsal;
    private final JsonArray refusals = new JsonArray();
    private final List<String> heard = new ArrayList<>();
    private final Map<String, String> old = new TreeMap<>();
    private Vec3 stood;
    private float yaw, pitch;
    private CompoundTag rules;
    private String permit;
    private long began;

    QaProduction(QaClient qa) {
        this.qa = qa; site = new QaConstruction(qa); order = site.order; rehearsal = order.has("rehearsal") && order.get("rehearsal").getAsBoolean();
        ClientReceiveMessageEvents.GAME.register((m, overlay) -> { if (!overlay) heard.add(m.getString()); });
    }

    // ------------------------------------------------------------ in and out
    private void open(boolean first) {
        qa.step(0, () -> mc.createWorldOpenFlows().openWorld(order.get("world").getAsString(), () -> { throw new IllegalStateException("world did not open"); }));
        qa.until(2400, () -> mc.level != null && mc.player != null && mc.screen == null && mc.getSingleplayerServer() != null);
        qa.step(40, () -> {
            mc.options.hideGui = true; mc.options.fov().set(60); mc.options.enableVsync().set(false); mc.options.framerateLimit().set(260);
            site.server(() -> {
                ServerPlayer p = player();
                if (first) { JsonArray s = order.has("stand") ? order.getAsJsonArray("stand") : null; stood = s == null ? p.position() : new Vec3(s.get(0).getAsDouble(), s.get(1).getAsDouble(), s.get(2).getAsDouble()); yaw = s == null ? p.getYRot() : s.get(3).getAsFloat(); pitch = s == null ? p.getXRot() : s.get(4).getAsFloat(); rules = qa.level().getGameRules().createTag(); }
                p.setGameMode(GameType.SPECTATOR);
            });
            site.need(ConstructionManager.isProduction(name()), "this is not the production world: " + name());
        });
        if (first) qa.step(0, () -> site.others().forEach(p -> old.put(p.id, p.state + " " + seen(p)))); else neighbours("other_buildings_after_reopening");
        qa.step(20, () -> look(site.blueprint().sizeX + 21, 42, site.blueprint().sizeZ + 27, site.blueprint().sizeX / 2.0, 2, site.blueprint().sizeZ / 2.0)); if (first && order.has("at_once")) return;          // begins while the screen is still loading, the hardest moment for its light
        qa.until(4800, site::loaded); qa.until(2400, () -> mc.levelRenderer.hasRenderedAllSections());
    }

    /** Every cell of another building as it is now, read on the server: use of lamps and doors included. */
    private String seen(Project p) { var s = new empires.lostworld.construction.Snapshot(p.site.box(p.blueprint)); s.readFrom(p.level, Long.MAX_VALUE); return s.digest() + " " + p.worldDigest().equals(p.blueprint.sha256); }

    private void neighbours(String key) {
        qa.step(0, () -> {
            JsonArray a = new JsonArray(); Map<String, String> now = new TreeMap<>(); site.others().forEach(p -> now.put(p.id, p.state + " " + seen(p)));
            for (var e : old.entrySet()) { JsonObject o = new JsonObject(); o.addProperty("project", e.getKey()); o.addProperty("as_before", e.getValue().equals(now.get(e.getKey()))); o.addProperty("as_its_blueprint", String.valueOf(now.get(e.getKey())).endsWith("true")); a.add(o); }
            qa.report.add(key, a); if (!order.has("spoil")) site.need(old.equals(now), "another building changed: " + old.keySet());
        });
    }

    /** The world is left as a player would leave it: standing where it stood, in creative mode, with the same rules. */
    private void leave(boolean last) {
        qa.step(20, () -> { qa.aim(yaw, pitch); site.server(() -> { ServerPlayer p = player(); p.setGameMode(GameType.CREATIVE); p.getAbilities().flying = false; p.onUpdateAbilities(); p.teleportTo(qa.level(), stood.x, stood.y, stood.z, yaw, pitch); }); });
        if (last) qa.step(0, () -> { boolean same = qa.level().getGameRules().createTag().equals(rules); qa.report.addProperty("game_rules_unchanged", same); qa.report.addProperty("characters_placed", site.manager().projects.values().stream().mapToInt(p -> p.characters().size()).sum()); site.need(same, "a game rule changed"); });
        qa.step(0, () -> mc.level.disconnect()); qa.step(0, () -> { mc.disconnect(); mc.setScreen(new TitleScreen()); }); qa.until(2400, () -> mc.getSingleplayerServer() == null);
    }

    private void light(String key) { qa.until(4800, site::loaded); qa.step(100, () -> {}); qa.step(0, () -> { JsonObject o = site.light(); qa.report.add(key, o); site.need(o.get("black_on_the_screen_under_open_sky").getAsInt() == 0, key + ": " + o); }); }

    private ServerPlayer player() { return mc.getSingleplayerServer().getPlayerList().getPlayers().getFirst(); }
    private String name() { return mc.getSingleplayerServer().getWorldData().getLevelName(); }
    private Path folder() { return mc.getSingleplayerServer().getWorldPath(LevelResource.ROOT).resolve("empires_construction"); }
    private Path file() { return folder().resolve(ProductionPermit.FILE); }
    private void write(String text) { try { if (text == null) Files.deleteIfExists(file()); else Files.writeString(file(), text); } catch (IOException e) { throw new IllegalStateException(e); } }
    private void look(double x, double y, double z, double tx, double ty, double tz) { qa.camera(new Vec3(site.x0 + x, 65 + y, site.z0 + z), new Vec3(site.x0 + tx, 65 + ty, site.z0 + tz)); }

    /** Pictures that the order asks for: name, place of the camera and what it looks at, counted from the corner of the building. */
    private void pictures() { if (order.has("views")) for (JsonElement e : order.getAsJsonArray("views")) { JsonArray v = e.getAsJsonArray(); double[] q = new double[6]; for (int i = 0; i < 6; i++) q[i] = v.get(i + 1).getAsDouble(); site.picture(v.get(0).getAsString(), q[0], q[1], q[2], q[3], q[4], q[5]); } }

    // ------------------------------------------------------------ what must be refused
    /** Tries a command that has to be refused, and looks whether it was, and whether an unused permit is still there. */
    private void refused(String what, String text, String command) {
        write(text); heard.clear(); int before = site.manager().projects.size(); site.type(command); boolean no = !site.manager().busy() && site.manager().projects.size() == before && !site.manager().isTestWorld();
        JsonObject o = new JsonObject(); o.addProperty("case", what); o.addProperty("refused", no); o.addProperty("permit_left_alone", text == null || Files.exists(file())); refusals.add(o); site.need(no, "not refused: " + what);
    }

    private String changed(String... kv) { JsonObject o = JsonParser.parseString(permit).getAsJsonObject(); for (int i = 0; i < kv.length; i += 2) o.addProperty(kv[i], kv[i + 1]); return o.toString(); }
    private Survey survey(int x, int z) { try { Field f = ConstructionManager.class.getDeclaredField("surveys"); f.setAccessible(true); return ((Map<?, ?>) f.get(site.manager())).values().stream().map(v -> (Survey) v).filter(v -> v.site.x() == x && v.site.z() == z).reduce((a, b) -> b).orElseThrow(); } catch (ReflectiveOperationException e) { throw new IllegalStateException(e); } }

    private void refusals() {
        qa.step(0, () -> {
            try { permit = Files.readString(file()); } catch (IOException e) { throw new IllegalStateException(e); } String start = "empires construct start " + site.code(), none = "0".repeat(64);
            refused("no permit", null, start); refused("no permit, declared a test world", null, "empires construct testworld " + name()); refused("damaged permit", permit.substring(0, permit.length() / 2), start);
            refused("permit for a place one block away", changed("x", String.valueOf(site.x0 + 1)), start); refused("permit for another blueprint", changed("blueprint", "taihedian"), start); refused("permit for another revision", changed("blueprint_sha256", none), start); refused("permit from another folder", changed("folder", none), start);
            refused("permit of another run of the game", changed("session", none), start); refused("permit without the words of the owner", changed("owner_words", ""), start); refused("permit without a backup", changed("backup_sha256", ""), start); refused("replacing existing blocks", permit, "empires construct start replacing " + site.code());
            write(permit);
        });
        if (order.has("collisions")) for (JsonElement e : order.getAsJsonArray("collisions")) {                       // each with a permit that fits this very place: the building that stands there is what refuses it
            JsonObject c = e.getAsJsonObject(); int x = c.get("x").getAsInt(), z = c.get("z").getAsInt();
            qa.step(0, () -> site.type("empires construct preview " + site.name() + " " + x + " 64 " + z)); qa.until(2400, () -> !site.manager().busy());
            qa.step(20, () -> { Survey v = survey(x, z); refused(c.get("name").getAsString(), changed("x", String.valueOf(x), "z", String.valueOf(z)), "empires construct start " + v.code); JsonObject o = refusals.get(refusals.size() - 1).getAsJsonObject(); o.addProperty("columns_of_a_standing_building", v.overlapping); o.addProperty("conflicts", v.conflicts); site.need(v.overlapping > 0, "the tool does not see the building"); });
            qa.step(0, () -> { JsonObject o = refusals.get(refusals.size() - 1).getAsJsonObject(); JsonArray a = new JsonArray(); heard.forEach(a::add); o.add("answers", a); write(permit); });
        }
        qa.step(0, () -> { qa.report.add("refusals", refusals); site.need(site.digest().equals(site.before), "blocks changed"); }); neighbours("other_buildings_after_the_refusals");
        qa.step(20, () -> site.type("empires construct hide"));
    }

    // ------------------------------------------------------------ phases
    void build() {
        open(true);
        qa.step(0, () -> {
            site.need(!site.begun() || site.project().state == Project.State.ROLLED_BACK, "a project is already here; it is not continued"); JsonArray a = new JsonArray(); site.others().forEach(p -> a.add(p.id + " " + p.state)); qa.report.add("already_standing", a);
            site.before = site.digest(); site.type("empires construct preview " + site.name() + " " + site.x0 + " 64 " + site.z0);
        });
        qa.until(2400, () -> !site.manager().busy()); if (rehearsal && order.has("refusals")) refusals();
        qa.step(0, () -> { began = System.nanoTime(); site.type("empires construct start " + site.code()); site.need(site.manager().busy(), "did not start: " + heard); boolean gone = !Files.exists(file()) && Files.exists(folder().resolve(ProductionPermit.USED)); qa.report.addProperty("permit_gone_when_the_work_began", gone); site.need(gone, "the permit is still there"); });
        if (rehearsal && order.has("kill_at")) {
            qa.until(200, site::begun); qa.until(6000, () -> site.project().state == Project.State.BUILDING && site.project().percent() >= order.get("kill_at").getAsInt());
            qa.step(0, () -> { System.out.println("QA_CRASH at " + site.project().percent() + " percent, " + site.project().done.size() + " units"); System.out.flush(); Runtime.getRuntime().halt(137); });
        }
        JsonObject spoil = rehearsal && order.has("spoil") ? order.getAsJsonObject("spoil") : null; Runnable hit = () -> site.server(() -> qa.level().setBlock(new BlockPos(spoil.get("x").getAsInt(), spoil.get("y").getAsInt(), spoil.get("z").getAsInt()), BuiltInRegistries.BLOCK.get(ResourceLocation.parse(spoil.get("block").getAsString())).defaultBlockState(), 2 | 16));
        if (spoil != null && spoil.has("at")) { qa.until(200, site::begun); qa.until(6000, () -> site.project().percent() >= spoil.get("at").getAsInt()); qa.step(0, hit); }
        qa.until(12000, () -> !site.manager().busy()); if (spoil != null && !spoil.has("at")) qa.step(0, hit);
        qa.step(20, () -> {}); qa.step(0, () -> qa.shot("02_after_the_work"));
        qa.step(0, () -> { Project p = site.project(); JsonObject o = p.report(); o.addProperty("state", p.state.name()); o.addProperty("seconds", Math.round((System.nanoTime() - began) / 1e8) / 10.0); o.addProperty("same_as_blueprint", p.worldDigest().equals(site.blueprint().sha256)); qa.report.add("placement", o); site.need(p.state == Project.State.COMPLETE && p.worldDigest().equals(site.blueprint().sha256), p.state + " " + p.note); });
        neighbours("other_buildings"); light("light_after_the_work"); pictures();
        leave(false); open(false);
        qa.step(0, () -> { Project p = site.project(); JsonObject o = new JsonObject(); o.addProperty("state", p.state.name()); o.addProperty("same_as_blueprint", p.worldDigest().equals(site.blueprint().sha256)); qa.report.add("after_reopening", o); site.need(p.state == Project.State.COMPLETE && p.worldDigest().equals(site.blueprint().sha256), "changed after reopening"); });
        leave(true);
    }

    /** After a crash: the world opens locked, whatever permit still lies in it, and nothing goes on. Nothing is repaired here. */
    void locked() {
        open(true);
        qa.step(0, () -> {
            Project p = site.project(); JsonObject o = new JsonObject(); o.addProperty("state", p.state.name()); o.addProperty("note", p.note); o.addProperty("units", p.done.size()); o.addProperty("standing", site.manager().standing());
            o.addProperty("old_permit_set_aside", !Files.exists(file()) && Files.exists(folder().resolve(ProductionPermit.STALE))); o.addProperty("busy_by_itself", site.manager().busy()); qa.report.add("found", o); site.before = site.digest(); qa.shot("80_found_after_the_crash");
            site.need(p.state == Project.State.PAUSED && !site.manager().busy() && site.manager().standing().equals("is_production_locked") && o.get("old_permit_set_aside").getAsBoolean(), "not locked: " + o);
            try { permit = Files.readString(folder().resolve(ProductionPermit.STALE)); } catch (IOException e) { throw new IllegalStateException(e); }
            refused("resume after the crash", null, "empires construct resume " + p.id); refused("run after the crash", null, "empires construct run " + p.id); refused("resume with the old permit put back", permit, "empires construct resume " + p.id); refused("characters after the crash", null, "empires construct npc place " + p.id); refused("declared a test world", null, "empires construct testworld " + name());
            qa.report.add("refusals", refusals); site.need(site.digest().equals(site.before) && p.state == Project.State.PAUSED, "something went on");
        });
        neighbours("other_buildings"); leave(true);
    }

    /** The way back for this one building. It has to work without any permit, and it leaves every other building alone. */
    void rollback() {
        open(true);
        qa.step(0, () -> { qa.report.addProperty("permit_present", Files.exists(file())); began = System.nanoTime(); site.type("empires construct rollback " + site.project().id + " " + site.manager().rollbackCode(site.project())); site.need(site.manager().busy(), "the rollback did not start"); }); qa.until(12000, () -> !site.manager().busy());
        qa.step(0, () -> { Project p = site.project(); JsonObject o = p.report(); o.addProperty("state", p.state.name()); o.addProperty("note", p.note); o.addProperty("seconds", Math.round((System.nanoTime() - began) / 1e8) / 10.0); boolean same = site.digest().equals(p.backup.digest()); o.addProperty("site_exactly_as_in_the_backup_of_the_tool", same); qa.report.add("rollback", o); site.need(p.state == Project.State.ROLLED_BACK && same && p.cellsDifferent == 0, p.state + " " + p.note); });
        neighbours("other_buildings"); qa.step(100, () -> look(site.blueprint().sizeX + 21, 42, site.blueprint().sizeZ + 27, site.blueprint().sizeX / 2.0, 2, site.blueprint().sizeZ / 2.0)); light("light_after_the_rollback"); qa.until(2400, () -> mc.levelRenderer.hasRenderedAllSections()); qa.step(20, () -> {}); qa.step(0, () -> qa.shot("70_after_rollback")); leave(true);
    }
}
