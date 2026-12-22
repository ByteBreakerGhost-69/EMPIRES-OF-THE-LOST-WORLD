package empires.lostworld.character;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.Collection;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;
import net.minecraft.resources.ResourceLocation;

/** Read-only lookup shared by server and client. Both sides ship the same mod jar, so only the character id is synchronised. */
public final class CharacterRegistry {
    private static final String FILE = "/data/empires/character_registry.json";
    private static Map<String, CharacterDefinition> characters = Map.of();

    private CharacterRegistry() {}

    public static void load() {
        try (InputStream in = CharacterRegistry.class.getResourceAsStream(FILE)) {
            if (in == null) throw new IllegalStateException("Missing " + FILE);
            characters = parse(JsonParser.parseReader(new InputStreamReader(in, StandardCharsets.UTF_8)).getAsJsonObject());
        } catch (IOException e) {
            throw new IllegalStateException("Cannot read " + FILE, e);
        }
    }

    public static Map<String, CharacterDefinition> parse(JsonObject root) {
        Map<String, CharacterDefinition> map = new LinkedHashMap<>();
        for (JsonElement element : root.getAsJsonArray("characters")) {
            JsonObject o = element.getAsJsonObject();
            String id = o.get("character_id").getAsString();
            Map<String, Integer> actions = new LinkedHashMap<>();
            JsonObject seconds = o.getAsJsonObject("action_seconds");
            for (JsonElement a : o.getAsJsonArray("actions")) actions.put(a.getAsString(), (int) Math.ceil(seconds.get(a.getAsString()).getAsDouble() * 20));
            CharacterDefinition definition = new CharacterDefinition(id, text(o, "name"), text(o, "name_zh"), text(o, "pinyin"),
                    text(o, "identity"), text(o, "category"), text(o, "role"),
                    ResourceLocation.parse(text(o, "model")), ResourceLocation.parse(text(o, "texture")), ResourceLocation.parse(text(o, "animation")),
                    o.get("scale").getAsFloat(), Collections.unmodifiableMap(actions), text(o, "greeting"));
            if (map.put(id, definition) != null) throw new IllegalStateException("Duplicate character id " + id);
        }
        return Collections.unmodifiableMap(map);
    }

    private static String text(JsonObject o, String key) {
        return o.has(key) && !o.get(key).isJsonNull() ? o.get(key).getAsString() : "";
    }

    /** Exact lookup used for saved and synchronised ids. */
    public static Optional<CharacterDefinition> get(String id) {
        return Optional.ofNullable(characters.get(id));
    }

    /** Case-insensitive lookup for typed ids. */
    public static Optional<CharacterDefinition> find(String typed) {
        return get(typed.toUpperCase(Locale.ROOT));
    }

    public static Collection<CharacterDefinition> all() {
        return characters.values();
    }

    public static List<String> categories() {
        return characters.values().stream().map(CharacterDefinition::category).distinct().toList();
    }

}
