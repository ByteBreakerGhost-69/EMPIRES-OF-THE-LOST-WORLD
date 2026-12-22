package empires.lostworld.character;

import java.util.Map;
import java.util.Set;
import net.minecraft.resources.ResourceLocation;

/** One character of the collection. Loaded from data/empires/character_registry.json; the JSON is the only place identities live. */
public record CharacterDefinition(
        String id, String name, String nameZh, String pinyin, String identity, String category, String role,
        ResourceLocation model, ResourceLocation texture, ResourceLocation animation,
        float scale, Map<String, Integer> actionTicks, String greeting) {

    /** The character's own actions, besides idle and walk. */
    public Set<String> actions() {
        return actionTicks.keySet();
    }
}
