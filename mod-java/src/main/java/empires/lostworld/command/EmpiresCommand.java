package empires.lostworld.command;

import com.mojang.brigadier.CommandDispatcher;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.context.CommandContext;
import com.mojang.brigadier.exceptions.CommandSyntaxException;
import com.mojang.brigadier.exceptions.DynamicCommandExceptionType;
import com.mojang.brigadier.exceptions.SimpleCommandExceptionType;
import empires.lostworld.character.CharacterDefinition;
import empires.lostworld.character.CharacterRegistry;
import empires.lostworld.entity.QingNpcEntity;
import java.util.List;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.SharedSuggestionProvider;
import net.minecraft.commands.arguments.EntityArgument;
import net.minecraft.commands.arguments.coordinates.Vec3Argument;
import net.minecraft.network.chat.Component;
import net.minecraft.world.phys.Vec3;

/** /empires spawn|list|info|action, for operators. */
public final class EmpiresCommand {
    private static final DynamicCommandExceptionType UNKNOWN = new DynamicCommandExceptionType(id -> Component.translatable("commands.empires.unknown", id));
    private static final DynamicCommandExceptionType NO_CATEGORY = new DynamicCommandExceptionType(id -> Component.translatable("commands.empires.no_category", id));
    private static final SimpleCommandExceptionType NOT_NPC = new SimpleCommandExceptionType(Component.translatable("commands.empires.not_npc"));
    private static final SimpleCommandExceptionType FAILED = new SimpleCommandExceptionType(Component.translatable("commands.empires.failed"));

    private EmpiresCommand() {}

    public static void register(CommandDispatcher<CommandSourceStack> dispatcher) {
        dispatcher.register(Commands.literal("empires").requires(s -> s.hasPermission(2))
                .then(Commands.literal("spawn").then(Commands.argument("character", StringArgumentType.word())
                        .suggests((c, b) -> SharedSuggestionProvider.suggest(CharacterRegistry.all().stream().map(CharacterDefinition::id), b))
                        .executes(c -> spawn(c, c.getSource().getPosition()))
                        .then(Commands.argument("pos", Vec3Argument.vec3()).executes(c -> spawn(c, Vec3Argument.getVec3(c, "pos"))))))
                .then(Commands.literal("list").executes(c -> list(c, null))
                        .then(Commands.argument("category", StringArgumentType.word())
                                .suggests((c, b) -> SharedSuggestionProvider.suggest(CharacterRegistry.categories(), b))
                                .executes(c -> list(c, StringArgumentType.getString(c, "category")))))
                .then(Commands.literal("info").then(Commands.argument("target", EntityArgument.entity()).executes(EmpiresCommand::info)))
                .then(Commands.literal("action").then(Commands.argument("target", EntityArgument.entity())
                        .then(Commands.argument("action", StringArgumentType.word())
                                .suggests((c, b) -> SharedSuggestionProvider.suggest(CharacterRegistry.all().stream().flatMap(d -> d.actions().stream()).distinct(), b))
                                .executes(EmpiresCommand::action)))));
    }

    private static int spawn(CommandContext<CommandSourceStack> c, Vec3 pos) throws CommandSyntaxException {
        String typed = StringArgumentType.getString(c, "character");
        CharacterDefinition character = CharacterRegistry.find(typed).orElseThrow(() -> UNKNOWN.create(typed));
        // Face whoever asked for the character.
        float yaw = c.getSource().getRotation().y + 180;
        QingNpcEntity.spawn(c.getSource().getLevel(), character, pos, yaw).orElseThrow(FAILED::create);
        c.getSource().sendSuccess(() -> Component.translatable("commands.empires.spawned", character.name(), character.id()), true);
        return 1;
    }

    private static int list(CommandContext<CommandSourceStack> c, String category) throws CommandSyntaxException {
        List<CharacterDefinition> found = CharacterRegistry.all().stream().filter(d -> category == null || d.category().equals(category)).toList();
        if (found.isEmpty()) throw NO_CATEGORY.create(category);
        for (CharacterDefinition d : found) c.getSource().sendSuccess(() -> Component.literal(d.id() + "  " + d.name() + " (" + d.nameZh() + ")"), false);
        return found.size();
    }

    private static QingNpcEntity target(CommandContext<CommandSourceStack> c) throws CommandSyntaxException {
        if (EntityArgument.getEntity(c, "target") instanceof QingNpcEntity npc) return npc;
        throw NOT_NPC.create();
    }

    private static int info(CommandContext<CommandSourceStack> c) throws CommandSyntaxException {
        String id = target(c).getCharacterId();
        CharacterDefinition d = CharacterRegistry.get(id).orElseThrow(() -> UNKNOWN.create(id));
        c.getSource().sendSuccess(() -> Component.translatable("commands.empires.info", d.id(), d.name(), d.nameZh(), d.pinyin(), d.role(), d.category(), d.identity(), String.join(", ", d.actions())), false);
        return 1;
    }

    private static int action(CommandContext<CommandSourceStack> c) throws CommandSyntaxException {
        QingNpcEntity npc = target(c);
        String action = StringArgumentType.getString(c, "action");
        if (!npc.playAction(action)) {
            String known = npc.getCharacter().map(d -> String.join(", ", d.actions())).orElse("-");
            c.getSource().sendFailure(Component.translatable("commands.empires.no_action", action, known));
            return 0;
        }
        return 1;
    }
}
