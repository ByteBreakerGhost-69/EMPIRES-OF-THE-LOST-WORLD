package empires.lostworld.construction;

import java.nio.charset.StandardCharsets;
import java.io.InputStreamReader;
import java.io.InputStream;
import com.google.gson.JsonParser;
import empires.lostworld.EmpiresMod;
import empires.lostworld.character.CharacterRegistry;
import empires.lostworld.entity.QingNpcEntity;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.function.Consumer;
import java.util.function.Predicate;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.storage.LevelResource;
import net.minecraft.world.phys.Vec3;

/** Runs the construction work of one server, a few milliseconds per tick, one job at a time. */
public final class ConstructionManager {
    /** A refusal with a translated explanation. */
    public static final class Refusal extends Exception {
        public final Component text;
        Refusal(String key, Object... args) { super(key + " " + List.of(args)); text = Component.translatable("commands.empires.construct." + key, args); }
    }

    /** Work that is done in small steps. step returns true when finished. */
    private interface Job { boolean step(long deadline) throws Exception; }
    private static ConstructionManager current;

    private final MinecraftServer server;
    private final Path root;
    public final Map<String, Project> projects = new LinkedHashMap<>();
    private final Map<String, Survey> surveys = new HashMap<>();
    private final Map<String, Blueprint> blueprints = new HashMap<>();
    private final List<Walk> walks = new ArrayList<>();
    private Job job;
    private String jobName = "";
    private Consumer<Component> listener = c -> {};
    private Project working;
    /** Milliseconds of work per server tick. A tick has 50; the game needs the rest. */
    public int budgetMillis = 25;

    private ConstructionManager(MinecraftServer server) { this.server = server; root = server.getWorldPath(LevelResource.ROOT).resolve("empires_construction").normalize(); }

    public static void register() {
        ServerLifecycleEvents.SERVER_STARTED.register(s -> { current = new ConstructionManager(s); current.open(); });
        ServerLifecycleEvents.SERVER_STOPPING.register(s -> { if (current != null) current.shutDown(); });
        ServerLifecycleEvents.SERVER_STOPPED.register(s -> current = null);
        ServerTickEvents.END_SERVER_TICK.register(s -> { if (current != null) current.tick(); });
    }

    public static ConstructionManager get() { if (current == null) throw new IllegalStateException("No server is running"); return current; }

    // ------------------------------------------------------------ permission for this world
    /** Names of worlds in which nothing is built without a permit of the owner, whatever anybody types. A copy for tests needs another name. */
    private static final Set<String> PRODUCTION = productionWorlds();

    private static Set<String> productionWorlds() {
        try (InputStream in = ConstructionManager.class.getResourceAsStream("/data/empires/production_worlds.json")) {
            if (in == null) throw new IllegalStateException("production_worlds.json is missing"); Set<String> s = new HashSet<>();
            JsonParser.parseReader(new InputStreamReader(in, StandardCharsets.UTF_8)).getAsJsonObject().getAsJsonArray("names").forEach(e -> s.add(plain(e.getAsString()))); return s;
        } catch (IOException e) { throw new IllegalStateException(e); }
    }

    private static String plain(String name) { return name.strip().toUpperCase(java.util.Locale.ROOT); }
    public static boolean isProduction(String worldName) { return PRODUCTION.contains(plain(worldName)); }
    private boolean production() { return isProduction(server.getWorldData().getLevelName()); }
    public boolean isTestWorld() { return !production() && Files.exists(root.resolve("TEST_WORLD")); }

    /** The owner of a world has to type its name before anything can be built in it. */
    public void allowTestWorld(String typed) throws Refusal, IOException {
        String name = server.getWorldData().getLevelName(); if (production()) throw new Refusal("production_world", name); if (!typed.equals(name)) throw new Refusal("wrong_world_name", name);
        Files.createDirectories(root); Project.write(root.resolve("TEST_WORLD"), "Construction is allowed in this world only because it was named as a test world: " + name);
    }

    /** Refuses at once where nothing at all may be built. */
    private void needWorld() throws Refusal { if (production()) { if (ProductionPermit.read(root) == null) throw new Refusal("production_world", server.getWorldData().getLevelName()); } else if (!isTestWorld()) throw new Refusal("not_test_world"); }

    /** A test world allows everything; the production world only the one building, at the one place, that its permit names. Rollback never asks: the way back is always open. */
    private void needPermission(Blueprint b, Site site, ServerLevel level) throws Refusal {
        needWorld(); if (!production()) return; List<String> bad;
        try { bad = ProductionPermit.problems(ProductionPermit.read(root), server.getWorldData().getLevelName(), ProductionPermit.folder(server.getWorldPath(LevelResource.ROOT)), b, site, level.dimension().location().toString()); } catch (IOException e) { throw new Refusal("permit_wrong", String.valueOf(e.getMessage())); }
        if (!bad.isEmpty()) throw new Refusal("permit_wrong", String.join(", ", bad));
    }

    /** What a player is told about this world: locked, a test world, or under a permit. */
    public String standing() { return production() ? ProductionPermit.read(root) == null ? "is_production_locked" : "is_production_permitted" : isTestWorld() ? "is_test_world" : "not_test_world"; }

    // ------------------------------------------------------------ life of the server
    private void open() {
        if (!Files.isDirectory(root)) return;
        try (var dirs = Files.list(root)) {
            for (Path d : dirs.filter(p -> Files.exists(p.resolve("project.json")) && !p.getFileName().toString().contains(".old")).sorted().toList()) {
                try { Project p = Project.open(d, server); projects.put(p.id, p); EmpiresMod.LOG.info("Construction project {} is {} ({} of {} units) {}", p.id, p.state, p.done.size(), p.blueprint.units.size(), p.note); } catch (IOException | Blueprint.Refused | RuntimeException e) { EmpiresMod.LOG.error("Construction project in {} cannot be opened; its files are left as they are", d.getFileName(), e); }
            }
        } catch (IOException e) { EmpiresMod.LOG.error("Construction projects cannot be listed", e); }
    }

    private void shutDown() {
        try { if (working != null && working.state == Project.State.BUILDING) working.set(Project.State.PAUSED, "the game was closed"); } catch (IOException e) { EmpiresMod.LOG.error("Project not saved", e); }
        job = null;
    }

    private void tick() {
        walks.removeIf(Walk::step);
        if (job == null) return;
        long t = System.nanoTime(); Project p = working;
        try {
            if (job.step(t + budgetMillis * 1_000_000L)) { job = null; }
        } catch (Exception e) {
            EmpiresMod.LOG.error("Construction job '{}' stopped", jobName, e); job = null; String why = e.getMessage() == null ? e.toString() : e.getMessage();
            try { if (p != null && p.state == Project.State.BUILDING) p.set(Project.State.PAUSED, why); } catch (IOException x) { EmpiresMod.LOG.error("Project not saved", x); }
            say("stopped", why);
        }
        if (p != null) { long d = System.nanoTime() - t; p.busyNanos += d; p.steps++; p.longestStep = Math.max(p.longestStep, d); }
    }

    public boolean busy() { return job != null; }
    public String jobName() { return jobName; }
    private void say(String key, Object... args) { listener.accept(Component.translatable("commands.empires.construct." + key, args)); }
    private void begin(String name, Project p, Consumer<Component> l, Job j) throws Refusal { if (job != null) throw new Refusal("busy", jobName); jobName = name; working = p; listener = l; job = j; }

    public Blueprint blueprint(String name) throws Refusal {
        Blueprint b = blueprints.get(name); if (b != null) return b;
        try { b = Blueprint.load(name); } catch (Blueprint.Refused e) { throw new Refusal("blueprint_refused", name, e.problems.size(), e.getMessage()); }
        blueprints.put(name, b); return b;
    }

    // ------------------------------------------------------------ survey, start, run
    /** Reads the site without changing it and hands over the result. The code in it is needed to start. */
    public void survey(ServerLevel level, Blueprint b, Site site, Consumer<Component> l, Consumer<Survey> then) throws Refusal {
        var box = site.box(b);
        if (box.minY() < level.getMinBuildHeight() || box.maxY() >= level.getMaxBuildHeight()) throw new Refusal("outside_height", box.minY(), box.maxY());
        if (!level.getWorldBorder().isWithinBounds(new BlockPos(box.minX(), 0, box.minZ())) || !level.getWorldBorder().isWithinBounds(new BlockPos(box.maxX(), 0, box.maxZ()))) throw new Refusal("outside_border");
        Snapshot s = new Snapshot(box);
        begin("survey", null, l, d -> { if (!s.readFrom(level, d)) return false; Survey v = new Survey(b, site, s, level); surveys.put(v.code, v); then.accept(v); return true; });
    }

    /** Starts a surveyed project. The site is read again; if anything changed since the survey the code no longer fits and nothing happens. */
    public void start(ServerLevel level, String code, boolean replace, String what, Predicate<Blueprint.Unit> which, Consumer<Component> l) throws Refusal {
        needWorld(); Survey old = surveys.get(code); if (old == null) throw new Refusal("unknown_code", code);
        Blueprint b = old.blueprint; Site site = old.site; needPermission(b, site, level); if (production() && replace) throw new Refusal("production_replacing"); String id = Project.id(b, site, level); Project same = projects.get(id);
        if (same != null && same.state != Project.State.ROLLED_BACK) throw new Refusal("already_exists", id, same.state.name());
        for (Project p : projects.values()) if (p.state != Project.State.ROLLED_BACK && p.level == level && p.site.box(p.blueprint).intersects(site.box(b))) throw new Refusal("overlaps", p.id);
        if (site.courtY() != Blueprint.COURT) throw new Refusal("court_height", site.courtY(), Blueprint.COURT);
        if (!old.even()) throw new Refusal("uneven", Blueprint.COURT, old.low, old.high, old.hollow, String.join(", ", old.unevenAt));
        if (old.conflicts > 0 && !replace) throw new Refusal("conflicts", old.conflicts, String.join(", ", old.examples));
        Snapshot s = new Snapshot(site.box(b));
        begin("backup", null, l, d -> {
            if (!s.readFrom(level, d)) return false;
            Survey now = new Survey(b, site, s, level); surveys.remove(code);
            if (!now.code.equals(code) || !now.even()) { say("site_changed"); return true; }
            Project p = Project.create(root, now, level); projects.put(id, p); if (production()) p.journal("PERMIT", ProductionPermit.line(ProductionPermit.read(root))); say("backup_ready", p.id, s.size());
            job = null; run(p, what, which, l); return false;
        });
    }

    /** Builds every unfinished unit that the selection names, lower phases first. A unit already standing is recognised and not placed again. */
    public void run(Project p, String what, Predicate<Blueprint.Unit> which, Consumer<Component> l) throws Refusal, IOException {
        needPermission(p.blueprint, p.site, p.level);
        if (p.state == Project.State.ROLLING_BACK || p.state == Project.State.ROLLED_BACK) throw new Refusal("wrong_state", p.id, p.state.name());
        List<Blueprint.Unit> todo = p.blueprint.units.stream().filter(which).toList(); if (todo.isEmpty()) throw new Refusal("nothing_selected", what);
        if (job != null) throw new Refusal("busy", jobName);
        List<Blueprint.Unit> queue = new ArrayList<>(); List<String> foreign = new ArrayList<>(); int[] at = {0, 0}; int[] phase = {-1}; Project.Checksum[] sum = {null};
        p.started = System.nanoTime(); p.set(Project.State.BUILDING, what);
        begin("build", p, l, d -> {
            while (at[0] < p.blueprint.units.size()) {                            // first look at the world: a crash may have lost blocks that the journal calls finished
                if (System.nanoTime() > d) return false;
                Blueprint.Unit u = p.blueprint.units.get(at[0]++); int c = p.compare(u, foreign);
                if (c == 1) { if (which.test(u) && p.done.add(u.id())) p.journal("COMMITTED", u.id()); } else { if (p.done.remove(u.id())) { p.redone++; p.journal("LOST", u.id()); } if (which.test(u)) queue.add(u); }
            }
            if (!foreign.isEmpty()) { p.set(Project.State.PAUSED, "foreign blocks: " + String.join(", ", foreign)); p.writeReport("last_run"); say("foreign", foreign.size(), String.join(", ", foreign.subList(0, Math.min(5, foreign.size())))); return true; }
            if (at[1] == 0) for (Blueprint.Unit u : queue) for (Blueprint.Unit low : p.blueprint.units) if (low.phase() < u.phase() && low.batch().equals(u.batch()) && !p.done.contains(low.id()) && !which.test(low)) { p.set(Project.State.PAUSED, "earlier phases are missing"); say("order", u.phase(), low.phase(), low.batch()); return true; }
            while (at[1] < queue.size()) {
                Blueprint.Unit u = queue.get(at[1]);
                if (phase[0] != u.phase()) { boolean first = phase[0] < 0; if (!first) p.checkpoint("after phase " + phase[0]); phase[0] = u.phase(); p.save(); say("phase", u.phase(), p.blueprint.phases.getOrDefault(u.phase(), "Pembersihan lahan"), p.percent()); if (!first) return false; }
                String bad = p.build(u); at[1]++;
                if (bad != null) { p.set(Project.State.PAUSED, bad); p.writeReport("last_run"); say("failed", bad); return true; }
                if (System.nanoTime() > d) return false;
            }
            if (sum[0] == null) { p.checkpoint("after " + what); sum[0] = p.new Checksum(); return false; }
            boolean all = p.done.size() == p.blueprint.units.size();
            if (all) { if (!sum[0].step(d)) return false; String h = sum[0].result; if (!h.equals(p.blueprint.sha256)) { p.set(Project.State.PAUSED, "the finished building does not match the blueprint: " + h); say("failed", p.note); return true; } }
            p.set(all ? Project.State.COMPLETE : Project.State.PAUSED, all ? "matches the blueprint" : "finished: " + what); p.writeReport(all ? "build_report" : "last_run"); if (all) say("complete", p.id, p.blueprint.blocks, p.blocksPlaced); else say("selection_done", p.id, p.blocksPlaced, p.percent()); return true;
        });
    }

    public void pause(Project p) throws Refusal, IOException { if (job == null || working != p || p.state != Project.State.BUILDING) throw new Refusal("not_running", p.id); job = null; p.set(Project.State.PAUSED, "paused by an operator"); }

    /** Compares the whole site with the blueprint and changes nothing. */
    public void verify(Project p, Consumer<Component> l) throws Refusal {
        int[] n = {0, 0, 0}; int[] at = {0}; List<String> foreign = new ArrayList<>(); Project.Checksum sum = p.new Checksum();
        begin("verify", null, l, d -> { while (at[0] < p.blueprint.units.size()) { if (System.nanoTime() > d) return false; int c = p.compare(p.blueprint.units.get(at[0]++), foreign); n[c == 1 ? 0 : c == 0 ? 1 : 2]++; } if (!sum.step(d)) return false; boolean equal = sum.result.equals(p.blueprint.sha256); say(equal ? "verified" : "differs", n[0], n[1], n[2], String.join(", ", foreign.subList(0, Math.min(5, foreign.size())))); return true; });
    }

    // ------------------------------------------------------------ rollback
    public String rollbackCode(Project p) { return Blueprint.sha((p.id + p.backup.digest()).getBytes(java.nio.charset.StandardCharsets.UTF_8)).substring(0, 8); }

    /** Puts the old blocks back. Later changes by players stop it, unless force is given; then the present state is saved first. */
    public void rollback(Project p, String code, boolean force, Consumer<Component> l) throws Refusal {
        if (!code.equals(rollbackCode(p))) throw new Refusal("unknown_code", code);
        if (p.state == Project.State.ROLLED_BACK) throw new Refusal("wrong_state", p.id, p.state.name());
        if (p.state == Project.State.BUILDING) throw new Refusal("busy", "build");
        int[] at = {0, p.blueprint.units.size() - 1}; List<String> changes = new ArrayList<>(); Snapshot before = new Snapshot(p.site.box(p.blueprint)); boolean[] ready = {p.state == Project.State.ROLLING_BACK};
        begin("rollback", p, l, d -> {
            if (!ready[0]) {
                while (at[0] < p.blueprint.units.size()) { if (System.nanoTime() > d) return false; changes.addAll(p.laterChanges(p.blueprint.units.get(at[0]++))); }
                if (!changes.isEmpty() && !force) { say("later_changes", changes.size(), String.join(", ", changes.subList(0, Math.min(5, changes.size())))); return true; }
                if (!before.readFrom(p.level, d)) return false;
                before.write(p.dir.resolve("before_rollback.nbt")); p.blocksPlaced = 0; p.started = System.nanoTime(); p.set(Project.State.ROLLING_BACK, "started"); ready[0] = true;
            }
            p.characters().forEach(Entity::discard);
            while (at[1] >= 0) { String bad = p.restore(p.blueprint.units.get(at[1])); if (bad != null) { p.journal("FAILED_RETRYABLE", bad); say("failed", bad); return true; } at[1]--; if (System.nanoTime() > d) return false; }
            p.done.clear(); p.checkpoint("after rollback"); p.set(Project.State.ROLLED_BACK, "the original blocks are back"); p.writeReport("rollback_report"); say("rolled_back", p.id, p.blocksPlaced); return true;
        });
    }

    // ------------------------------------------------------------ characters
    /** Feet of a character on the floor of a blueprint cell. */
    static Vec3 feet(Project p, int x, int footY, int z) { BlockPos.MutableBlockPos q = p.site.at(p.blueprint, x, footY, z, new BlockPos.MutableBlockPos()); return new Vec3(q.getX() + .5, q.getY(), q.getZ() + .5); }

    /** One of each character, at its first place of the day. Characters already there are not doubled. */
    public int placeCharacters(Project p) throws Refusal {
        needPermission(p.blueprint, p.site, p.level); if (p.state != Project.State.COMPLETE) throw new Refusal("wrong_state", p.id, p.state.name());
        Set<String> have = new HashSet<>(); p.characters().forEach(e -> { if (e instanceof QingNpcEntity n) have.add(n.getCharacterId()); }); int n = 0;
        for (Blueprint.Anchor a : p.blueprint.anchors) if (have.add(a.character())) { spawn(p, a); n++; }
        return n;
    }

    public QingNpcEntity spawn(Project p, Blueprint.Anchor a) throws Refusal {
        var c = CharacterRegistry.get(a.character()).orElseThrow(() -> new Refusal("no_character", a.character()));
        QingNpcEntity e = QingNpcEntity.spawn(p.level, c, feet(p, a.x(), a.footY(), a.z()), p.site.facing(a.facing()).toYRot()).orElseThrow(() -> new Refusal("no_character", a.character())); e.addTag(p.tag()); return e;
    }

    public int removeCharacters(Project p) { List<Entity> all = p.characters(); all.forEach(Entity::discard); return all.size(); }

    /** Sends the character at the start of a route along it. The result is told when it arrives or gets stuck. */
    public Walk walk(Project p, String route, Consumer<Component> l) throws Refusal {
        needPermission(p.blueprint, p.site, p.level); if (p.state != Project.State.COMPLETE) throw new Refusal("wrong_state", p.id, p.state.name());
        Blueprint.Route r = p.blueprint.routes.stream().filter(q -> q.id().equalsIgnoreCase(route)).findFirst().orElseThrow(() -> new Refusal("no_route", route));
        Blueprint.Anchor a = p.blueprint.anchors.stream().filter(q -> q.id().equals(r.from())).findFirst().orElse(null); int[] s = r.waypoints().getFirst();
        if (a == null) a = new Blueprint.Anchor("GATE", p.blueprint.anchors.getFirst().character(), "GB", s[0], s[2] + 1, s[1], "north");
        for (int[] q : r.waypoints()) if (!p.level.isPositionEntityTicking(BlockPos.containing(feet(p, q[0], q[2] + 1, q[1])))) throw new Refusal("too_far");      // characters stand still where no player is near
        Walk w = new Walk(p, r, spawn(p, a), l); walks.add(w); return w;
    }

    /** One character on one route. It uses the normal path finding of the game from corner to corner. */
    public static final class Walk {
        private static final double SPEED = 1.0;
        public final Blueprint.Route route; public final QingNpcEntity npc; private final Project p; private final Consumer<Component> l; private int next = 1, waited; public int ticks; public double farthestJump; public Boolean arrived;
        Walk(Project p, Blueprint.Route r, QingNpcEntity npc, Consumer<Component> l) { this.p = p; route = r; this.npc = npc; this.l = l; }
        private boolean step() {
            ticks++; if (npc.isRemoved()) return end(false);
            int[] w = route.waypoints().get(next); Vec3 goal = feet(p, w[0], w[2] + 1, w[1]); double dx = npc.getX() - goal.x, dz = npc.getZ() - goal.z;
            if (dx * dx + dz * dz < .5 && Math.abs(npc.getY() - goal.y) < 1.1) { waited = 0; if (++next == route.waypoints().size()) return end(true); return false; }
            if (waited++ > 600) return end(false);
            if (waited % 10 == 1) npc.getNavigation().moveTo(npc.getNavigation().createPath(goal.x, goal.y, goal.z, 0), SPEED);
            return false;
        }
        private boolean end(boolean ok) { arrived = ok; npc.getNavigation().stop(); int[] w = route.waypoints().get(Math.min(next, route.waypoints().size() - 1)); l.accept(Component.translatable("commands.empires.construct." + (ok ? "arrived" : "stuck"), route.id(), route.name(), ticks / 20, w[0] + " " + w[1], npc.blockPosition().toShortString())); npc.discard(); return true; }
    }
}
