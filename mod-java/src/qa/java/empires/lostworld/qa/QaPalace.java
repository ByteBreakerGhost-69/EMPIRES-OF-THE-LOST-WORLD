package empires.lostworld.qa;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import empires.lostworld.character.CharacterRegistry;
import empires.lostworld.construction.Blueprint;
import empires.lostworld.construction.Project;
import empires.lostworld.entity.QingNpcEntity;
import empires.lostworld.palace.PalaceBlocks;
import empires.lostworld.palace.PalaceEntities;
import empires.lostworld.palace.PalaceUse;
import empires.lostworld.render.MirrorRenderer;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;
import java.util.function.Consumer;
import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents;
import net.minecraft.client.CameraType;
import net.minecraft.client.KeyMapping;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.screens.inventory.BookViewScreen;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.ClipContext;
import net.minecraft.world.level.LightLayer;
import net.minecraft.world.level.block.BedBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BedPart;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;

/** A survival player in the finished palace who really presses the use button: on one piece of every kind, and then the scenes for the pictures. */
final class QaPalace {
    private static final double EYE = 1.62;
    private record Spot(BlockPos piece, Vec3 feet, Vec3 aim) {}
    private final QaClient qa;
    private final QaConstruction site;
    private final Minecraft mc = Minecraft.getInstance();
    private final Map<BlockPos, BlockState> built = new LinkedHashMap<>();
    private final Map<String, List<BlockPos>> kinds = new LinkedHashMap<>();
    private final JsonObject answers = new JsonObject();
    private final TreeSet<String> silent = new TreeSet<>(), unreachable = new TreeSet<>(), high = new TreeSet<>();
    private Spot spot;
    private String said;
    private boolean rang;
    private QingNpcEntity guest;

    QaPalace(QaClient qa) { this.qa = qa; site = new QaConstruction(qa); }

    // ------------------------------------------------------------ the player
    private void server(Consumer<ServerPlayer> r) { site.server(() -> r.accept(mc.getSingleplayerServer().getPlayerList().getPlayers().getFirst())); }
    private void press() { KeyMapping.click(mc.options.keyUse.getDefaultKey()); }
    private void stand(Vec3 feet, Vec3 aim) { Vec3 eye = feet.add(0, EYE, 0), d = aim.subtract(eye); float yaw = (float) Math.toDegrees(Math.atan2(-d.x, d.z)), pitch = (float) -Math.toDegrees(Math.atan2(d.y, Math.hypot(d.x, d.z))); qa.aim(yaw, pitch); server(p -> p.teleportTo(qa.level(), feet.x, feet.y, feet.z, yaw, pitch)); }
    private static Vec3 middleOf(BlockPos p) { return Vec3.atCenterOf(p); }
    private Vec3 middle(BlockPos p) { AABB b = mc.level.getBlockState(p).getShape(mc.level, p).bounds(); return b.getCenter().add(p.getX(), p.getY(), p.getZ()); }

    /** A place to stand from which this piece can be seen and reached, or null. */
    private Spot reach(BlockPos p) {
        if (mc.level.getBlockState(p).getShape(mc.level, p).isEmpty()) return null; Vec3 aim = middle(p); List<Spot> all = new ArrayList<>();
        for (BlockPos q : BlockPos.betweenClosed(p.offset(-3, -5, -3), p.offset(3, 1, 3))) {
            BlockPos under = q.below(); if (mc.level.getBlockState(under).getCollisionShape(mc.level, under).isEmpty() || mc.level.getBlockState(under).getCollisionShape(mc.level, under).max(Direction.Axis.Y) != 1) continue;
            Vec3 feet = Vec3.atBottomCenterOf(q), eye = feet.add(0, EYE, 0); AABB body = EntityType.PLAYER.getDimensions().makeBoundingBox(feet); if (!mc.level.noCollision(body) || mc.level.noCollision(body.move(0, -.05, 0)) || eye.distanceTo(aim) > 4.2) continue;
            BlockHitResult h = mc.level.clip(new ClipContext(eye, aim.add(aim.subtract(eye).normalize().scale(.4)), ClipContext.Block.OUTLINE, ClipContext.Fluid.NONE, mc.player)); if (h.getType() == HitResult.Type.BLOCK && h.getBlockPos().equals(p)) all.add(new Spot(p, feet, aim));
        }
        return all.stream().min(java.util.Comparator.comparingDouble(s -> Math.abs(s.feet.distanceTo(aim) - 2.2))).orElse(null);
    }

    private Spot reach(String kind) { return kinds.get(kind).stream().map(this::reach).filter(java.util.Objects::nonNull).findFirst().orElse(null); }

    /** Everything as it was built, the player on their feet, hungry, with empty hands. */
    private void tidy() {
        if (mc.screen != null && !mc.player.isSleeping()) mc.player.closeContainer(); mc.setScreen(null); mc.options.setCameraType(CameraType.FIRST_PERSON);
        server(p -> {
            p.closeContainer(); p.stopRiding(); p.getInventory().clearContent(); p.removeAllEffects(); p.getFoodData().setFoodLevel(6); p.setHealth(20);
            BlockPos c = p.blockPosition(); built.forEach((q, s) -> { if (q.closerThan(c, 14) && PalaceBlocks.info(s.getBlock()) != null && qa.level().getBlockState(q) != s) qa.level().setBlock(q, s, 2 | 16); });
        });
    }

    // ------------------------------------------------------------ the script
    void play() {
        site.create(); site.survey(); site.begin(); qa.until(200, () -> site.begun()); qa.until(12000, () -> !site.manager().busy());
        qa.step(20, () -> {
            Project p = site.project(); site.need(p.state == Project.State.COMPLETE, p.state + " " + p.note); BlockPos.MutableBlockPos at = new BlockPos.MutableBlockPos();
            for (Blueprint.Unit u : p.blueprint.units) for (int i = 0; i < u.cells().length; i++) { BlockPos q = p.site.at(p.blueprint, u.cells()[i], at).immutable(); BlockState s = u.states()[i]; built.put(q, s); if (PalaceBlocks.info(s.getBlock()) != null) kinds.computeIfAbsent(PalaceBlocks.info(s.getBlock()).name(), k -> new ArrayList<>()).add(q); }
            stand(new Vec3(site.x0 + 39.5, 65, site.z0 + 82.5), new Vec3(site.x0 + 39.5, 68, site.z0 + 60)); ClientReceiveMessageEvents.GAME.register((m, overlay) -> { if (overlay) said = m.getString(); });
            mc.getSoundManager().addListener((s, set, range) -> { if (spot != null && s.getX() == spot.piece.getX() + .5 && s.getZ() == spot.piece.getZ() + .5 && Math.abs(s.getY() - spot.piece.getY()) < 1.5) rang = true; });
        });
        qa.step(20, () -> qa.command("gamemode survival @a"));                                    // on the ground, not in the air
        light("after_building");
        for (String kind : PalaceBlocks.ALL.keySet()) if (!PalaceBlocks.info(PalaceBlocks.ALL.get(kind)).use().isEmpty()) use(kind);
        qa.step(0, () -> {
            JsonObject o = new JsonObject(); o.add("answers", answers); JsonArray a = new JsonArray(), b = new JsonArray(), c = new JsonArray(); silent.forEach(a::add); unreachable.forEach(b::add); PalaceBlocks.ALL.keySet().stream().filter(k -> !kinds.containsKey(k)).forEach(c::add);
            o.addProperty("kinds_used", answers.size()); o.add("no_answer", a); o.add("no_place_to_stand", b); o.add("not_in_this_building", c); JsonArray h = new JsonArray(); high.forEach(h::add); o.add("too_high_for_a_hand", h); o.addProperty("building_still_as_in_the_blueprint", site.project().worldDigest().equals(site.blueprint().sha256)); qa.report.add("one_click_on_every_kind", o);
        });
        qa.step(0, () -> site.need(mc.player.isAlive() && !mc.player.isSpectator(), "the player did not survive the furniture"));
        mirrors(); beds(); seats(); screens(); if (site.order != null) characters(); doors(); if (site.order != null) undo();
        qa.step(0, () -> site.need(dim.isEmpty(), "light: " + dim)); qa.step(0, () -> site.need(silent.isEmpty() && unreachable.isEmpty(), "no answer: " + silent + ", no place to stand: " + unreachable));
    }

    /** Block light as this player sees it against the light of the server; a difference means dark lamps on the screen. */
    private void light(String name) {
        qa.step(40, () -> {}); qa.step(0, () -> {
            int cells = 0, wrong = 0, lit = 0; for (BlockPos p : BlockPos.betweenClosed(site.x0, 65, site.z0 + 3, site.x0 + 78, 84, site.z0 + 94)) { int a = mc.level.getBrightness(LightLayer.BLOCK, p), b = qa.level().getBrightness(LightLayer.BLOCK, p); cells++; if (a != b) wrong++; if (b > 0) lit++; }
            JsonObject o = new JsonObject(); o.addProperty("cells", cells); o.addProperty("lit_on_the_server", lit); o.addProperty("different_on_the_screen", wrong); qa.report.add("light_" + name, o); if (wrong > 0 || lit < 5000) dim.add(name + ": " + wrong + " cells differ, " + lit + " lit");
        });
    }

    /** The floor below a piece that hangs high up. */
    private int floor(BlockPos p) { BlockPos q = p.below(); while (mc.level.getBlockState(q).getCollisionShape(mc.level, q).isEmpty() || PalaceBlocks.is(mc.level.getBlockState(q), "say")) q = q.below(); return q.getY(); }
    private final TreeSet<String> dim = new TreeSet<>();

    private void use(String kind) {
        boolean panel = List.of("palace_door", "palace_door_lower", "gate_door").contains(kind); if (panel) { qa.step(5, () -> { tidy(); stand(Vec3.atBottomCenterOf(kinds.get(kind).getFirst()).add(0, 0, 4), middleOf(kinds.get(kind).getFirst())); }); qa.step(8, () -> server(p -> PalaceUse.toggle(qa.level(), kinds.get(kind).getFirst(), false))); }
        qa.step(0, () -> { spot = kinds.containsKey(kind) ? reach(kind) : null; if (spot == null) { if (kinds.containsKey(kind)) (kinds.get(kind).stream().allMatch(p -> p.getY() - floor(p) > 5) ? high : unreachable).add(kind); return; } if (!panel) tidy(); stand(spot.feet, spot.aim); });
        qa.step(5, () -> {}); qa.step(5, () -> { if (spot == null) return; if (!(mc.hitResult instanceof BlockHitResult h) || !h.getBlockPos().equals(spot.piece)) { unreachable.add(kind + " at " + spot.piece.toShortString() + " from " + spot.feet + " to " + spot.aim + ", eye " + mc.player.getEyePosition() + " turn " + mc.player.getYRot() + "/" + mc.player.getXRot() + ", sees " + mc.hitResult.getType() + " " + mc.hitResult.getLocation()); spot = null; return; } said = null; rang = false; before = mc.level.getBlockState(spot.piece); press(); });
        int[] waited = {0}; qa.until(100, () -> spot == null || ++waited[0] >= 40 || mc.level.getBlockState(spot.piece) != before || mc.screen != null || mc.player.isPassenger() || said != null || rang); qa.step(3, () -> {});          // two seconds for an answer; a busy computer needs more than a moment
        qa.step(0, () -> {
            if (spot == null) return; List<String> got = new ArrayList<>(); if (mc.level.getBlockState(spot.piece) != before) got.add("changes"); if (mc.screen != null) got.add("screen " + (mc.screen instanceof BookViewScreen ? "book" : mc.screen.getTitle().getString())); if (mc.player.isPassenger()) got.add("sits"); if (said != null) got.add("\"" + said + "\""); if (got.isEmpty() && rang) got.add("sound");
            if (got.isEmpty()) silent.add(kind); else answers.addProperty(kind, String.join(", ", got)); tidy(); spot = null;
        });
    }

    private BlockState before;

    private void shot(String name) { qa.until(1200, () -> mc.levelRenderer.hasRenderedAllSections()); qa.step(25, () -> {}); qa.step(0, () -> qa.shot(name)); }
    private Direction front(BlockPos p) { return mc.level.getBlockState(p).getValue(net.minecraft.world.level.block.state.properties.BlockStateProperties.HORIZONTAL_FACING); }
    /** In front of a piece: so far away, so far to its right, looking at a point so high above the piece. */
    private void face(BlockPos p, double far, double aside, double high) { Direction f = front(p), r = f.getClockWise(); stand(Vec3.atBottomCenterOf(p).add(f.getStepX() * far + r.getStepX() * aside, 0, f.getStepZ() * far + r.getStepZ() * aside), Vec3.atBottomCenterOf(p).add(0, high, 0)); }
    private void click(int wait) { qa.step(6, () -> {}); qa.step(wait, this::press); }

    private void mirrors() {
        qa.step(20, () -> { tidy(); server(p -> p.setItemSlot(EquipmentSlot.CHEST, new ItemStack(PalaceEntities.DRAGON_ROBE))); mc.options.fov().set(70); face(kinds.get("palace_mirror").getFirst(), 2.5, 0, 1.4); }); shot("90_mirror_dragon_robe");
        qa.step(0, () -> { JsonObject o = new JsonObject(); o.addProperty("mirrors_drawn", MirrorRenderer.drawn); o.addProperty("people_in_the_mirror", MirrorRenderer.reflected); qa.report.add("mirror", o); site.need(MirrorRenderer.drawn > 0 && MirrorRenderer.reflected > 0, "nobody in the mirror"); });
        site.measure("fps_in_front_of_the_mirror", 5);
        qa.step(10, () -> server(p -> qa.level().setBlock(kinds.get("palace_mirror").getFirst(), net.minecraft.world.level.block.Blocks.AIR.defaultBlockState(), 2 | 16))); site.measure("fps_same_view_without_the_mirror", 5);
        qa.step(20, () -> server(p -> qa.level().setBlock(kinds.get("palace_mirror").getFirst(), built.get(kinds.get("palace_mirror").getFirst()), 2 | 16)));
        qa.step(20, () -> { BlockPos m = kinds.get("palace_mirror").getFirst(); Direction f = front(m), r = f.getClockWise(); server(p -> { guest = QingNpcEntity.spawn(qa.level(), CharacterRegistry.all().iterator().next(), Vec3.atBottomCenterOf(m).add(f.getStepX() * 2.2 - r.getStepX() * .9, 0, f.getStepZ() * 2.2 - r.getStepZ() * .9), f.getOpposite().toYRot()).orElseThrow(); guest.setNoAi(true); }); face(m, 3, .7, 1.2); }); shot("91_mirror_with_a_guest");
        qa.step(20, () -> face(kinds.get("palace_mirror").getFirst(), 2, 1.6, 1.3)); shot("92_mirror_from_the_side");
        qa.step(10, () -> server(p -> guest.discard()));
        qa.step(20, () -> { BlockPos m = kinds.get("palace_mirror").getLast(); if (!m.equals(kinds.get("palace_mirror").getFirst())) face(m, 2.4, .3, 1.3); }); shot("93_mirror_wardrobe");
    }

    private void beds() {
        BlockPos[] foot = {null};
        qa.step(20, () -> { tidy(); foot[0] = kinds.get("imperial_bed_middle").stream().filter(p -> mc.level.getBlockState(p).getValue(BedBlock.PART) == BedPart.FOOT).findFirst().orElseThrow(); Direction out = front(foot[0]).getOpposite(); Vec3 v = Vec3.atBottomCenterOf(foot[0]); stand(v.add(out.getStepX() * 4.5 + 1.2, 0, out.getStepZ() * 4.5), v.add(0, 1.2, 0)); }); shot("94_great_bed");
        qa.step(20, () -> { spot = reach(foot[0]); site.need(spot != null, "the great bed cannot be reached"); stand(spot.feet, spot.aim); }); click(10);
        qa.step(0, () -> { JsonObject o = new JsonObject(); o.addProperty("by_day_sits", mc.player.isPassenger() && !mc.player.isSleeping()); qa.report.add("great_bed", o); site.need(mc.player.isPassenger(), "does not sit on the bed"); });
        for (CameraType c : new CameraType[] {CameraType.THIRD_PERSON_BACK, CameraType.THIRD_PERSON_FRONT}) { qa.step(10, () -> { mc.options.setCameraType(c); qa.aim(front(foot[0]).getOpposite().toYRot() + 35, 18); }); shot("95_sitting_on_the_bed_" + (c == CameraType.THIRD_PERSON_BACK ? "back" : "front")); }
        qa.step(20, () -> { tidy(); qa.command("time set 15000"); stand(spot.feet, spot.aim); }); click(30);
        qa.step(0, () -> { JsonObject o = qa.report.getAsJsonObject("great_bed"); o.addProperty("at_night_sleeps", mc.player.isSleeping()); site.need(mc.player.isSleeping(), "does not sleep, says " + said); mc.options.setCameraType(CameraType.THIRD_PERSON_BACK); qa.aim(front(foot[0]).toYRot() + 20, 40); });
        qa.step(12, () -> {}); qa.step(0, () -> qa.shot("96_sleeping")); qa.step(0, () -> qa.command("gamerule doDaylightCycle true")); qa.until(300, () -> !mc.player.isSleeping());
        qa.step(10, () -> {}); qa.step(0, () -> { long t = qa.level().getDayTime() % 24000; JsonObject o = qa.report.getAsJsonObject("great_bed"); o.addProperty("time_after_waking", t); server(p -> o.addProperty("spawn_point_at_the_bed", p.getRespawnPosition() != null && p.getRespawnPosition().closerThan(foot[0], 3))); qa.command("gamerule doDaylightCycle false"); qa.command("time set noon"); site.need(t < 1000 && o.get("spawn_point_at_the_bed").getAsBoolean(), "the night did not pass: " + t); });
        qa.step(20, () -> { tidy(); server(p -> PalaceUse.toggle(qa.level(), kinds.get("bed_canopy_middle").getFirst(), null)); Direction out = front(foot[0]).getOpposite(); Vec3 v = Vec3.atBottomCenterOf(foot[0]); stand(v.add(out.getStepX() * 4.5 + 1.2, 0, out.getStepZ() * 4.5), v.add(0, 1.2, 0)); }); shot("97_curtains_drawn");
    }

    private void seats() {
        qa.step(20, () -> { tidy(); server(p -> { p.setItemSlot(EquipmentSlot.CHEST, new ItemStack(PalaceEntities.DRAGON_ROBE)); int n = 0; for (String id : List.of("0", "1")) { BlockPos t = kinds.get("dragon_throne").getFirst(); QingNpcEntity.spawn(qa.level(), CharacterRegistry.all().stream().skip(3 + n).findFirst().orElseThrow(), Vec3.atBottomCenterOf(t).add(n++ == 0 ? -2 : 2, -1, 6), 180).ifPresent(qa.placed::add); } }); spot = reach("dragon_throne"); site.need(spot != null, "the throne cannot be reached"); stand(spot.feet, spot.aim); }); click(12);
        qa.step(12, () -> { site.need(mc.player.isPassenger(), "does not sit on the throne"); mc.options.setCameraType(CameraType.THIRD_PERSON_FRONT); qa.aim(front(spot.piece).toYRot(), 8); }); shot("98_on_the_throne"); qa.step(10, () -> mc.options.setCameraType(CameraType.FIRST_PERSON)); shot("99_seen_from_the_throne");
        qa.step(10, () -> server(p -> qa.placed.forEach(net.minecraft.world.entity.Entity::discard)));
    }

    private void screens() {
        String[][] s = {{"lacquer_chest", "100_chest"}, {"clay_stove", "101_stove"}, {"open_scroll", "102_book"}};
        for (String[] k : s) { qa.step(15, () -> { tidy(); String kind = kinds.containsKey(k[0]) ? k[0] : kinds.keySet().stream().filter(x -> PalaceBlocks.info(PalaceBlocks.ALL.get(x)).is("read")).findFirst().orElseThrow(); spot = reach(kind); site.need(spot != null, kind + " cannot be reached"); stand(spot.feet, spot.aim); }); click(15); qa.step(0, () -> { site.need(mc.screen != null, "no screen for " + k[0]); qa.shot(k[1]); }); }
        qa.step(15, () -> { tidy(); server(p -> p.getInventory().setItem(p.getInventory().selected, new ItemStack(Items.GOLDEN_APPLE, 2))); spot = kinds.entrySet().stream().filter(e -> PalaceBlocks.info(PalaceBlocks.ALL.get(e.getKey())).is("table")).flatMap(e -> e.getValue().stream()).filter(p -> mc.level.getBlockState(p.above()).isAir()).map(this::reach).filter(java.util.Objects::nonNull).findFirst().orElseThrow(); stand(spot.feet, spot.aim); }); click(10);
        qa.step(0, () -> site.need(mc.level.getBlockEntity(spot.piece) instanceof PalaceEntities.Table t && t.getTheItem().is(Items.GOLDEN_APPLE), "nothing lies on the table")); shot("103_item_on_the_table"); qa.step(5, () -> server(p -> ((PalaceEntities.Table) qa.level().getBlockEntity(spot.piece)).setTheItem(ItemStack.EMPTY)));
    }

    /** The eight characters of the palace: a real click on each, then all ten routes with every door closed. */
    private void characters() {
        List<QingNpcEntity> all = new ArrayList<>(); JsonObject greeted = new JsonObject(), routes = new JsonObject(); List<empires.lostworld.construction.ConstructionManager.Walk> walks = new ArrayList<>();
        qa.step(60, () -> { tidy(); stand(new Vec3(site.x0 + 39.5, 65, site.z0 + 64.5), new Vec3(site.x0 + 39.5, 68, site.z0 + 50)); site.type("empires construct npc place " + site.project().id); });
        qa.step(20, () -> server(p -> { site.project().characters().forEach(e -> { QingNpcEntity n = (QingNpcEntity) e; n.setNoAi(true); all.add(n); }); site.need(all.size() == 8, "characters " + all.size()); }));
        for (int i = 0; i < 8; i++) {
            int k = i; boolean[] seen = {false}; String[] last = {"nowhere to stand"};
            for (int attempt = 0; attempt < 8; attempt++) {                                    // step aside until nothing hides the face, as anybody would
                int a = attempt; qa.step(0, () -> { if (seen[0]) return; QingNpcEntity n = all.get(k); Vec3 aim = n.position().add(0, 1.3, 0); List<Vec3> free = beside(n.position(), aim); if (free.isEmpty()) return; stand(free.get(a * free.size() / 8), aim); });
                qa.until(14, () -> seen[0] || wait(14)); qa.step(0, () -> { if (seen[0]) return; seen[0] = mc.hitResult instanceof net.minecraft.world.phys.EntityHitResult h && h.getEntity().getId() == all.get(k).getId(); last[0] = "from " + mc.player.position() + " sees " + mc.hitResult.getType() + " at " + mc.hitResult.getLocation(); });
            }
            qa.step(8, () -> { said = null; site.need(seen[0], "cannot see " + all.get(k).getName().getString() + ": " + last[0]); press(); });
            qa.step(0, () -> { QingNpcEntity n = all.get(k); site.need(said != null && n.isBusy(), n.getName().getString() + " does not answer"); greeted.addProperty(n.getCharacterId(), said); if (k < 2) qa.shot("11" + (6 + k) + "_greeting"); });
        }
        qa.step(20, () -> { qa.report.add("characters_greeted", greeted); server(p -> { all.forEach(net.minecraft.world.entity.Entity::discard); for (var e : built.entrySet()) if (PalaceBlocks.is(e.getValue(), "door")) PalaceUse.toggle(qa.level(), e.getKey(), false); }); stand(new Vec3(site.x0 + 30.5, 65, site.z0 + 80.5), new Vec3(site.x0 + 41, 67, site.z0 + 60)); });
        qa.step(100, () -> site.server(() -> { for (Blueprint.Route r : site.project().blueprint.routes) try { walks.add(site.manager().walk(site.project(), r.id(), m -> {})); } catch (empires.lostworld.construction.ConstructionManager.Refusal e) { throw new IllegalStateException(e.text.getString()); } }));
        for (int i = 1; i <= 4; i++) { int n = i; qa.step(40, () -> {}); qa.step(0, () -> qa.shot("118_characters_on_their_way_" + n)); }
        qa.until(9000, () -> walks.stream().allMatch(w -> w.arrived != null)); qa.step(100, () -> {});
        qa.step(0, () -> { walks.forEach(w -> routes.addProperty(w.route.id(), (w.arrived ? "arrived after " : "stuck after ") + w.ticks / 20 + " s")); int[] open = {0}; server(p -> { for (var e : built.entrySet()) { BlockState w = qa.level().getBlockState(e.getKey()); if (PalaceBlocks.is(w, "door") && w.getValue(empires.lostworld.palace.PalaceBlock.OPEN)) open[0]++; } }); JsonObject o = new JsonObject(); o.add("routes", routes); o.addProperty("door_pieces_left_open", open[0]); qa.report.add("characters_walked", o); site.need(walks.size() == 10 && walks.stream().allMatch(w -> w.arrived), "stuck: " + routes); site.need(open[0] == 0, open[0] + " door pieces were left open"); });
    }

    private int waited;
    /** True once so many ticks have passed. */
    private boolean wait(int ticks) { if (++waited < ticks) return false; waited = 0; return true; }

    /** Free places about two blocks from somebody, from which this person can be seen. */
    private List<Vec3> beside(Vec3 who, Vec3 aim) {
        List<Vec3> out = new ArrayList<>();
        for (double far : new double[] {1.6, 2, 2.4}) for (double up : new double[] {0, .0625}) for (int i = 0; i < 16; i++) { double a = Math.PI * i / 8; Vec3 f = new Vec3(who.x + Math.sin(a) * far, who.y + up, who.z + Math.cos(a) * far), eye = f.add(0, EYE, 0); AABB body = EntityType.PLAYER.getDimensions().makeBoundingBox(f); if (!mc.level.noCollision(body) || mc.level.noCollision(body.move(0, -.05, 0))) continue; if (mc.level.clip(new ClipContext(eye, aim, ClipContext.Block.OUTLINE, ClipContext.Fluid.NONE, mc.player)).getType() == HitResult.Type.MISS) out.add(f); }
        return out;
    }

    /** The used building goes again: doors closed, lamps out, as the visitors left it. */
    private void undo() {
        qa.step(20, () -> { qa.command("time set noon"); server(p -> { for (var e : built.entrySet()) if (qa.level().getBlockEntity(e.getKey()) instanceof net.minecraft.world.Container c) c.clearContent(); }); site.type("empires construct rollback " + site.project().id + " " + site.manager().rollbackCode(site.project())); }); qa.until(12000, () -> !site.manager().busy());
        qa.step(20, () -> { JsonObject o = new JsonObject(); o.addProperty("state", site.project().state.name()); o.addProperty("site_exactly_as_before", site.digest().equals(site.before)); qa.report.add("rollback_after_use", o); site.need(site.project().state == Project.State.ROLLED_BACK && o.get("site_exactly_as_before").getAsBoolean(), "a used building does not go completely: " + site.project().state + " " + site.project().note); }); site.picture("119_after_rollback", 100, 42, 122, 39, 2, 50); qa.step(100, () -> {}); qa.step(0, () -> qa.shot("120_after_rollback_five_seconds_later"));
    }

    /** From the air again: all doors, windows and lamps the other way round. */
    private void doors() {
        qa.step(20, () -> { tidy(); qa.command("gamemode spectator @a"); server(p -> { for (var e : built.entrySet()) if (PalaceBlocks.is(e.getValue(), "door") || PalaceBlocks.is(e.getValue(), "screen")) PalaceUse.toggle(qa.level(), e.getKey(), false); }); mc.options.fov().set(60); });
        site.picture("110_gate_closed", 39.5, 2.4, 106, 39.5, 5, 92); site.picture("111_hall_doors_closed", 39.5, 4, 72, 39.5, 6.5, 56); site.picture("112_hall_closed_inside", 39.5, 4.4, 46, 39.5, 4.4, 56);
        qa.step(20, () -> { server(p -> { for (var e : built.entrySet()) { BlockState w = qa.level().getBlockState(e.getKey()); if (PalaceBlocks.is(w, "window")) qa.level().setBlock(e.getKey(), w.cycle(empires.lostworld.palace.PalaceBlock.OPEN), 2 | 16); } }); }); site.picture("113_windows_other_way", 23, 3, 88, 44, 8, 56);
        qa.step(20, () -> qa.command("time set midnight")); light("at_night"); site.picture("114_hall_night_lamps_on", 39.5, 4.4, 55, 39.5, 4.6, 44);
        qa.step(20, () -> server(p -> { for (var e : built.entrySet()) if (PalaceBlocks.is(e.getValue(), "light")) { BlockState w = qa.level().getBlockState(e.getKey()); qa.level().setBlock(e.getKey(), w.setValue(empires.lostworld.palace.PalaceBlock.LIT, false), 3); } })); site.picture("115_hall_night_lamps_off", 39.5, 4.4, 55, 39.5, 4.6, 44);
        qa.step(0, () -> { boolean same = site.project().worldDigest().equals(site.blueprint().sha256); qa.report.addProperty("still_the_building_of_the_blueprint", same); site.need(same, "use counts as damage"); });
    }
}
