package empires.lostworld.construction;

import com.mojang.brigadier.CommandDispatcher;
import com.mojang.brigadier.arguments.IntegerArgumentType;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.builder.ArgumentBuilder;
import com.mojang.brigadier.builder.RequiredArgumentBuilder;
import com.mojang.brigadier.context.CommandContext;
import java.util.List;
import java.util.function.Consumer;
import java.util.function.Predicate;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.SharedSuggestionProvider;
import net.minecraft.commands.arguments.coordinates.BlockPosArgument;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.level.block.Rotation;

/** /empires construct ..., for operators. Nothing is built without a survey, its code, and either a world that was named as a test world or the permit of the owner for the production world. */
public final class ConstructionCommand {
    private interface Action { int run(CommandContext<CommandSourceStack> c, ConstructionManager m) throws Exception; }
    private static Survey shown;

    private ConstructionCommand() {}

    public static void register(CommandDispatcher<CommandSourceStack> d) {
        d.register(Commands.literal("empires").requires(s -> s.hasPermission(2)).then(Commands.literal("construct").requires(s -> s.hasPermission(3))
                .then(Commands.literal("blueprints").executes(does((c, m) -> { for (String n : Blueprint.available()) { Blueprint b = m.blueprint(n); tell(c, "blueprint", n, b.blocks, b.structureFiles, b.units.size(), b.rooms.size(), b.anchors.size(), b.routes.size()); } return Blueprint.available().size(); })))
                .then(Commands.literal("testworld").then(Commands.argument("world_name", StringArgumentType.greedyString()).executes(does((c, m) -> { m.allowTestWorld(StringArgumentType.getString(c, "world_name")); tell(c, "test_world"); return 1; }))))
                .then(Commands.literal("preview").then(Commands.argument("blueprint", StringArgumentType.word()).suggests((c, b) -> SharedSuggestionProvider.suggest(Blueprint.available(), b))
                        .then(Commands.argument("corner", BlockPosArgument.blockPos()).executes(does((c, m) -> preview(c, m, 0)))
                                .then(Commands.argument("degrees", IntegerArgumentType.integer(0, 270)).suggests((c, b) -> SharedSuggestionProvider.suggest(List.of("0", "90", "180", "270"), b)).executes(does((c, m) -> preview(c, m, IntegerArgumentType.getInteger(c, "degrees"))))))))
                .then(Commands.literal("hide").executes(does((c, m) -> { if (shown == null) return 0; ServerPlayer p = c.getSource().getPlayerOrException(); GhostPreview.send(p, shown.blueprint, shown.site, false); shown = null; tell(c, "hidden"); return 1; })))
                .then(Commands.literal("start").then(selections(Commands.argument("code", StringArgumentType.word()), false)).then(Commands.literal("replacing").then(selections(Commands.argument("code", StringArgumentType.word()), true))))
                .then(Commands.literal("run").then(project((c, m, p) -> { m.run(p, "all", Project.everything(), out(c)); return 1; })
                        .then(Commands.literal("phase").then(Commands.argument("phase", IntegerArgumentType.integer(0, 7)).executes(on((c, m, p) -> { select(c, "phase", (w, s) -> m.run(p, w, s, out(c))); return 1; }))))
                        .then(Commands.literal("batch").then(Commands.argument("batch", StringArgumentType.word()).executes(on((c, m, p) -> { select(c, "batch", (w, s) -> m.run(p, w, s, out(c))); return 1; }))))
                        .then(Commands.literal("part").then(Commands.argument("part", StringArgumentType.word()).executes(on((c, m, p) -> { select(c, "part", (w, s) -> m.run(p, w, s, out(c))); return 1; }))))))
                .then(Commands.literal("pause").then(project((c, m, p) -> { m.pause(p); tell(c, "paused", p.id, p.percent()); return 1; })))
                .then(Commands.literal("resume").then(project((c, m, p) -> { if (p.state == Project.State.ROLLING_BACK) m.rollback(p, m.rollbackCode(p), true, out(c)); else m.run(p, "all", Project.everything(), out(c)); return 1; })))
                .then(Commands.literal("status").executes(does((c, m) -> { tell(c, m.standing()); if (m.busy()) tell(c, "busy", m.jobName()); for (Project p : m.projects.values()) tell(c, "status", p.id, p.state.name(), p.percent(), p.done.size(), p.blueprint.units.size(), p.note); return m.projects.size(); })))
                .then(Commands.literal("verify").then(project((c, m, p) -> { m.verify(p, out(c)); return 1; })))
                .then(Commands.literal("rollback").then(project((c, m, p) -> { tell(c, "rollback_ask", p.id, p.backup.entityCount(), m.rollbackCode(p)); return 0; })
                        .then(Commands.argument("code", StringArgumentType.word()).executes(on((c, m, p) -> { m.rollback(p, StringArgumentType.getString(c, "code"), false, out(c)); return 1; }))
                                .then(Commands.literal("force").executes(on((c, m, p) -> { m.rollback(p, StringArgumentType.getString(c, "code"), true, out(c)); return 1; }))))))
                .then(Commands.literal("npc")
                        .then(Commands.literal("place").then(project((c, m, p) -> { int n = m.placeCharacters(p); tell(c, "npc_placed", n); return n; })))
                        .then(Commands.literal("remove").then(project((c, m, p) -> { int n = m.removeCharacters(p); tell(c, "npc_removed", n); return n; })))
                        .then(Commands.literal("walk").then(project((c, m, p) -> { for (Blueprint.Route r : p.blueprint.routes) tell(c, "route", r.id(), r.name(), r.steps()); return p.blueprint.routes.size(); })
                                .then(Commands.argument("route", StringArgumentType.word()).executes(on((c, m, p) -> { m.walk(p, StringArgumentType.getString(c, "route"), out(c)); return 1; }))))))));
    }

    // ------------------------------------------------------------ helpers
    private interface OnProject { int run(CommandContext<CommandSourceStack> c, ConstructionManager m, Project p) throws Exception; }
    private interface Selected { void go(String what, Predicate<Blueprint.Unit> which) throws Exception; }

    private static com.mojang.brigadier.Command<CommandSourceStack> does(Action a) {
        return c -> {
            try { return a.run(c, ConstructionManager.get()); }
            catch (com.mojang.brigadier.exceptions.CommandSyntaxException e) { throw e; }
            catch (ConstructionManager.Refusal e) { c.getSource().sendFailure(e.text); return 0; }
            catch (Exception e) { empires.lostworld.EmpiresMod.LOG.error("Construction command failed", e); c.getSource().sendFailure(Component.translatable("commands.empires.construct.stopped", String.valueOf(e.getMessage()))); return 0; }
        };
    }

    private static com.mojang.brigadier.Command<CommandSourceStack> on(OnProject a) {
        return does((c, m) -> { String id = StringArgumentType.getString(c, "project"); Project p = m.projects.get(id); if (p == null) throw new ConstructionManager.Refusal("no_project", id); return a.run(c, m, p); });
    }

    private static RequiredArgumentBuilder<CommandSourceStack, String> project(OnProject a) {
        return Commands.argument("project", StringArgumentType.word()).suggests((c, b) -> SharedSuggestionProvider.suggest(ConstructionManager.get().projects.keySet(), b)).executes(on(a));
    }

    private static ArgumentBuilder<CommandSourceStack, ?> selections(RequiredArgumentBuilder<CommandSourceStack, String> code, boolean replace) {
        code.executes(does((c, m) -> { m.start(c.getSource().getLevel(), StringArgumentType.getString(c, "code"), replace, "all", Project.everything(), out(c)); hide(c); return 1; }));
        for (String kind : List.of("phase", "batch", "part")) code.then(Commands.literal(kind).then((kind.equals("phase") ? Commands.argument(kind, IntegerArgumentType.integer(0, 7)) : Commands.argument(kind, StringArgumentType.word()))
                .executes(does((c, m) -> { select(c, kind, (w, s) -> m.start(c.getSource().getLevel(), StringArgumentType.getString(c, "code"), replace, w, s, out(c))); hide(c); return 1; }))));
        return code;
    }

    /** The preview goes when the real blocks come, so that the client sees every change and computes its light and models from the real world. */
    private static void hide(CommandContext<CommandSourceStack> c) { ServerPlayer p = c.getSource().getPlayer(); if (shown != null && p != null) GhostPreview.send(p, shown.blueprint, shown.site, false); shown = null; }

    private static void select(CommandContext<CommandSourceStack> c, String kind, Selected then) throws Exception {
        if (kind.equals("phase")) { int n = IntegerArgumentType.getInteger(c, kind); then.go("phase " + n, u -> u.phase() == n); return; }
        String v = StringArgumentType.getString(c, kind); then.go(kind + " " + v, kind.equals("batch") ? u -> u.batch().equalsIgnoreCase(v) : u -> u.part().equals(v));
    }

    private static void tell(CommandContext<CommandSourceStack> c, String key, Object... args) { c.getSource().sendSuccess(() -> Component.translatable("commands.empires.construct." + key, args), false); }
    private static Consumer<Component> out(CommandContext<CommandSourceStack> c) { CommandSourceStack s = c.getSource(); return t -> { empires.lostworld.EmpiresMod.LOG.info("[construct] {}", t.getString()); s.sendSuccess(() -> t, true); }; }

    private static int preview(CommandContext<CommandSourceStack> c, ConstructionManager m, int degrees) throws Exception {
        if (degrees % 90 != 0) throw new ConstructionManager.Refusal("quarter_turns");
        Blueprint b = m.blueprint(StringArgumentType.getString(c, "blueprint")); BlockPos p = BlockPosArgument.getBlockPos(c, "corner"); Site site = new Site(p.getX(), p.getY(), p.getZ(), Rotation.values()[degrees / 90]); ServerPlayer player = c.getSource().getPlayer();
        hide(c);          // only one preview at a time: an older one would stay on the screen as if it stood there
        m.survey(c.getSource().getLevel(), b, site, out(c), v -> {
            tell(c, "survey", site.width(b), site.depth(b), v.same, v.free, v.ground, v.cut, v.conflicts); if (p.getY() != Blueprint.COURT) tell(c, "other_height", p.getY(), Blueprint.COURT);
            if (v.overlapping > 0) tell(c, "overlaps", v.overlapWith, v.overlapping, "");
            if (!v.even()) tell(c, "uneven", Blueprint.COURT, v.low, v.high, v.hollow, String.join(", ", v.unevenAt));
            if (v.conflicts > 0) tell(c, "conflicts", v.conflicts, String.join(", ", v.examples));
            if (player != null) { GhostPreview.send(player, b, site, true); shown = v; }
            tell(c, "code", v.code);
        });
        return 1;
    }
}
