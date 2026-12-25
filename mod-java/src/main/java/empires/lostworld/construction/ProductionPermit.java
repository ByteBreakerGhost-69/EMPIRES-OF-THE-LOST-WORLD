package empires.lostworld.construction;

import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/**
 * The owner's permission to build one blueprint at one place in one production world.
 * It is a file in the folder of that world, written by tools/production_build.py after the owner's decision is on record. No command makes one, and it is read again before every piece of work: taking the file away locks the world at once.
 */
public final class ProductionPermit {
    public static final String FILE = "PRODUCTION_PERMIT.json", SCHEMA = "empires.production_permit/1";

    private ProductionPermit() {}

    /** The permit of this world, or null when there is none. A damaged file counts as a permit that fits nothing. */
    static JsonObject read(Path root) {
        Path f = root.resolve(FILE); if (!Files.exists(f)) return null;
        try { return JsonParser.parseString(Files.readString(f)).getAsJsonObject(); } catch (IOException | RuntimeException e) { return new JsonObject(); }
    }

    /** Identifies the folder of the world without naming it, so that the permit of a rehearsal copy is worthless in the real world. */
    public static String folder(Path world) throws IOException { return Blueprint.sha(world.toRealPath().toString().replace('\\', '/').toLowerCase(Locale.ROOT).getBytes(StandardCharsets.UTF_8)); }

    /** Everything in which the permit differs from the work that is asked for. Empty means that the work is allowed. */
    public static List<String> problems(JsonObject permit, String world, String folder, Blueprint b, Site site, String dimension) {
        List<String> bad = new ArrayList<>();
        same(bad, permit, "schema", SCHEMA); same(bad, permit, "world", world); same(bad, permit, "folder", folder); same(bad, permit, "blueprint", b.name); same(bad, permit, "blueprint_sha256", b.sha256); same(bad, permit, "dimension", dimension);
        same(bad, permit, "x", String.valueOf(site.x())); same(bad, permit, "court_y", String.valueOf(site.courtY())); same(bad, permit, "z", String.valueOf(site.z())); same(bad, permit, "rotation", site.rotation().name());
        for (String k : List.of("approved_by", "approved_on", "owner_words", "backup_sha256")) if (text(permit, k).isBlank()) bad.add(k);
        return bad;
    }

    private static String text(JsonObject o, String key) { return o.has(key) && o.get(key).isJsonPrimitive() ? o.get(key).getAsString() : ""; }
    private static void same(List<String> bad, JsonObject o, String key, String want) { if (!text(o, key).equals(want)) bad.add(key); }
    static String line(JsonObject o) { return text(o, "purpose") + ", approved by " + text(o, "approved_by") + " on " + text(o, "approved_on") + ", backup " + text(o, "backup_sha256"); }
}
