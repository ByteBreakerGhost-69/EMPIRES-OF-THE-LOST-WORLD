package empires.lostworld.qa;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import empires.lostworld.construction.ConstructionManager;
import empires.lostworld.construction.Survey;
import java.lang.reflect.Field;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents;
import net.minecraft.core.BlockPos;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;

/** Spoils the ground of the site in a copy of the world, one way after the other, and asks the tool by its commands to build there. Every attempt has to be refused and leave the ground as it is. */
final class QaTerrain {
    /** What is wrong, the box that is changed (corner of the site is 0, 0), the block put there, the word the refusal must contain, and whether to take a picture. */
    private record Bad(String name, int[] box, Block with, String reason, boolean picture) {}
    private final QaClient qa;
    private final QaConstruction site;
    private final List<String> heard = new ArrayList<>();
    private final JsonArray results = new JsonArray();

    QaTerrain(QaClient qa) { this.qa = qa; site = new QaConstruction(qa); }

    private Survey found() { try { Field f = ConstructionManager.class.getDeclaredField("surveys"); f.setAccessible(true); return ((Map<?, ?>) f.get(site.manager())).values().stream().map(v -> (Survey) v).reduce((a, b) -> b).orElseThrow(); } catch (ReflectiveOperationException e) { throw new IllegalStateException(e); } }
    private void forget() { try { Field f = ConstructionManager.class.getDeclaredField("surveys"); f.setAccessible(true); ((Map<?, ?>) f.get(site.manager())).clear(); } catch (ReflectiveOperationException e) { throw new IllegalStateException(e); } }

    void play() {
        site.create(); ClientReceiveMessageEvents.GAME.register((m, overlay) -> { if (!overlay) heard.add(m.getString()); });
        qa.step(20, () -> { site.before = site.digest(); site.type("empires construct testworld " + net.minecraft.client.Minecraft.getInstance().getSingleplayerServer().getWorldData().getLevelName()); site.need(site.manager().isTestWorld(), "this copy cannot be used for tests"); });
        List<Bad> cases = List.of(new Bad("one missing block", new int[] {40, 64, 40, 40, 64, 40}, Blocks.AIR, "too low", false), new Bad("a pit, 20 x 20, 4 deep", new int[] {30, 61, 60, 49, 64, 79}, Blocks.AIR, "too low", true), new Bad("a mound, 20 x 20, 3 high", new int[] {30, 65, 60, 49, 67, 79}, Blocks.DIRT, "too high", true),
                new Bad("a pond, 24 x 16", new int[] {28, 63, 62, 51, 64, 77}, Blocks.WATER, "under water", true), new Bad("a cave below the hall", new int[] {30, 59, 40, 45, 62, 52}, Blocks.AIR, "hollow", false), new Bad("half of the site one step higher", new int[] {40, 65, 0, 78, 65, 94}, Blocks.DIRT, "too high", false),
                new Bad("a ditch just outside the gate", new int[] {30, 64, 95, 48, 64, 95}, Blocks.AIR, "too low", false), new Bad("a house in the way", new int[] {34, 65, 66, 42, 69, 74}, Blocks.STONE_BRICKS, "", true));
        for (Bad b : cases) {
            List<BlockPos> cells = new ArrayList<>(); BlockPos.betweenClosed(site.x0 + b.box[0], b.box[1], site.z0 + b.box[2], site.x0 + b.box[3], b.box[4], site.z0 + b.box[5]).forEach(p -> cells.add(p.immutable())); List<BlockState> was = new ArrayList<>(); String[] spoiled = {null};
            qa.step(5, () -> site.server(() -> { for (BlockPos p : cells) was.add(qa.level().getBlockState(p)); for (BlockPos p : cells) qa.level().setBlock(p, b.with.defaultBlockState(), 2 | 16); })); qa.step(0, () -> { spoiled[0] = site.digest(); forget(); heard.clear(); site.type("empires construct preview jingren_gong " + site.x0 + " 64 " + site.z0); }); qa.until(2400, () -> !site.manager().busy()); qa.step(10, () -> {});
            if (b.picture) { qa.step(0, () -> site.type("empires construct hide")); site.picture("30_refused_" + b.name.split(",")[0].replace(' ', '_'), 39.5, 22, 110, 39.5, 0, 66); }
            qa.step(0, () -> heard.clear()); qa.step(10, () -> { String c = found().code; site.type("empires construct start " + c); site.type("empires construct start replacing " + (b.reason.isEmpty() ? "00000000" : c)); });
            qa.step(0, () -> {
                Survey v = found(); JsonObject o = new JsonObject(); o.addProperty("ground", b.name); o.addProperty("columns_too_low_or_wet", v.low); o.addProperty("columns_too_high", v.high); o.addProperty("columns_hollow", v.hollow); o.addProperty("conflicts", v.conflicts); JsonArray said = new JsonArray(); heard.forEach(said::add); o.add("answers", said); boolean stopped = !site.manager().busy() && site.manager().projects.isEmpty() && site.digest().equals(spoiled[0]); o.addProperty("refused_and_untouched", stopped); results.add(o);
                site.need(stopped && !heard.isEmpty() && (b.reason.isEmpty() ? v.conflicts > 0 && v.even() : !v.even()), "would build on " + b.name + ": " + heard);
                site.server(() -> { for (int i = 0; i < cells.size(); i++) qa.level().setBlock(cells.get(i), was.get(i), 2 | 16); });
            });
        }
        for (int y : new int[] {63, 65}) {
            qa.step(0, () -> { forget(); site.type("empires construct preview jingren_gong " + site.x0 + " " + y + " " + site.z0); }); qa.until(2400, () -> !site.manager().busy()); qa.step(10, () -> { heard.clear(); site.type("empires construct start " + found().code); });
            qa.step(0, () -> { JsonObject o = new JsonObject(); o.addProperty("ground", "level ground, but the court asked for at Y " + y); JsonArray said = new JsonArray(); heard.forEach(said::add); o.add("answers", said); boolean stopped = !site.manager().busy() && site.manager().projects.isEmpty(); o.addProperty("refused_and_untouched", stopped); results.add(o); site.need(stopped && !heard.isEmpty(), "would build with its court at Y " + y); });
        }
        qa.step(0, () -> { forget(); site.type("empires construct preview jingren_gong " + site.x0 + " 64 " + site.z0); }); qa.until(2400, () -> !site.manager().busy());
        qa.step(10, () -> { Survey v = found(); JsonObject o = new JsonObject(); o.addProperty("accepted", v.even() && v.conflicts == 0); o.addProperty("ground_as_before", site.digest().equals(site.before)); qa.report.add("refusals", results); qa.report.add("untouched_ground", o); site.need(v.even() && v.conflicts == 0 && site.digest().equals(site.before), "good ground is refused: " + v.unevenAt); site.type("empires construct hide"); });
    }
}
