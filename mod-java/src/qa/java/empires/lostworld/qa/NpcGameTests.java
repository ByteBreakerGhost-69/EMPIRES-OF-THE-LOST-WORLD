package empires.lostworld.qa;

import com.mojang.brigadier.exceptions.CommandSyntaxException;
import empires.lostworld.character.CharacterDefinition;
import empires.lostworld.character.CharacterRegistry;
import empires.lostworld.entity.QingNpcEntity;
import empires.lostworld.registry.ModEntities;
import net.fabricmc.fabric.api.gametest.v1.FabricGameTest;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.core.BlockPos;
import net.minecraft.gametest.framework.GameTest;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.GameType;
import net.minecraft.world.phys.Vec3;

public class NpcGameTests implements FabricGameTest {
    private static int run(GameTestHelper t, String command) {
        CommandSourceStack source = t.getLevel().getServer().createCommandSourceStack().withLevel(t.getLevel()).withPosition(Vec3.atBottomCenterOf(t.absolutePos(new BlockPos(3, 2, 3)))).withSuppressedOutput();
        try {
            return t.getLevel().getServer().getCommands().getDispatcher().execute(command, source);
        } catch (CommandSyntaxException e) {
            return -1;
        }
    }

    private static QingNpcEntity spawn(GameTestHelper t, CharacterDefinition c) {
        QingNpcEntity npc = QingNpcEntity.spawn(t.getLevel(), c, Vec3.atBottomCenterOf(t.absolutePos(new BlockPos(3, 2, 3))), 0).orElseThrow();
        npc.setNoAi(true);
        return npc;
    }

    @GameTest(template = EMPTY_STRUCTURE)
    public void everyCharacterSpawnsWithItsOwnIdentity(GameTestHelper t) {
        for (CharacterDefinition c : CharacterRegistry.all()) {
            QingNpcEntity npc = spawn(t, c);
            t.assertTrue(npc.getCharacterId().equals(c.id()), "wrong id on " + c.id());
            t.assertTrue(npc.getDisplayName().getString().equals(c.name()), "wrong name on " + c.id());
            t.assertTrue(npc.isPersistenceRequired(), "would despawn: " + c.id());
            npc.discard();
        }
        t.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE)
    public void identitySurvivesSaveAndLoad(GameTestHelper t) {
        for (CharacterDefinition c : CharacterRegistry.all()) {
            QingNpcEntity npc = spawn(t, c);
            CompoundTag tag = new CompoundTag();
            t.assertTrue(npc.saveAsPassenger(tag), "not saved: " + c.id());
            npc.discard();
            Entity loaded = EntityType.loadEntityRecursive(tag, t.getLevel(), e -> e);
            t.assertTrue(loaded instanceof QingNpcEntity n && n.getCharacterId().equals(c.id()), "lost identity: " + c.id());
        }
        t.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE)
    public void unknownIdFromSaveIsKeptNotReplaced(GameTestHelper t) {
        QingNpcEntity npc = new QingNpcEntity(ModEntities.QING_NPC, t.getLevel());
        CompoundTag tag = new CompoundTag();
        tag.putString(QingNpcEntity.TAG_CHARACTER, "CHR-NOT-REAL");
        npc.readAdditionalSaveData(tag);
        t.assertTrue(npc.getCharacterId().equals("CHR-NOT-REAL") && npc.getCharacter().isEmpty(), "unknown id must stay unknown");
        t.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE)
    public void commandsSpawnKnownAndRejectUnknown(GameTestHelper t) {
        CharacterDefinition first = CharacterRegistry.all().iterator().next();
        t.assertTrue(run(t, "empires spawn " + first.id().toLowerCase()) == 1, "known id refused");
        t.assertTrue(run(t, "empires spawn NOT-A-CHARACTER") == -1, "unknown id accepted");
        t.assertTrue(run(t, "empires list") == CharacterRegistry.all().size(), "list is incomplete");
        t.assertTrue(run(t, "empires list nowhere") == -1, "unknown category accepted");
        t.assertTrue(t.getEntities(ModEntities.QING_NPC, new BlockPos(3, 2, 3), 4).size() == 1, "expected exactly one NPC");
        t.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE)
    public void onlyOwnActionsPlay(GameTestHelper t) {
        for (CharacterDefinition c : CharacterRegistry.all()) {
            QingNpcEntity npc = spawn(t, c);
            t.assertTrue(npc.playAction(c.greeting()), "greeting refused: " + c.id());
            t.assertFalse(npc.playAction("no_such_action"), "invented action accepted: " + c.id());
            npc.discard();
        }
        t.succeed();
    }

    /** A kowtow takes 3.3 seconds; the NPC once started walking after 2. */
    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 120)
    public void npcStaysPutUntilActionEnds(GameTestHelper t) {
        CharacterDefinition c = CharacterRegistry.all().stream().filter(d -> d.actions().contains("kowtow")).findFirst().orElseThrow();
        int length = c.actionTicks().get("kowtow");
        t.assertTrue(length > 60, "kowtow length not read: " + length);
        QingNpcEntity npc = QingNpcEntity.spawn(t.getLevel(), c, Vec3.atBottomCenterOf(t.absolutePos(new BlockPos(3, 2, 3))), 0).orElseThrow();
        t.assertTrue(npc.playAction("kowtow"), "kowtow refused");
        t.runAfterDelay(length, () -> t.assertTrue(npc.isBusy(), "released before the action ended"));
        t.runAfterDelay(length + 12, () -> {
            t.assertFalse(npc.isBusy(), "never released");
            t.succeed();
        });
    }

    /** An NPC placed with NoAI once answered a single greeting and then stayed busy for ever. */
    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 160)
    public void npcWithoutAiCanBeGreetedAgain(GameTestHelper t) {
        CharacterDefinition c = CharacterRegistry.all().iterator().next();
        QingNpcEntity npc = spawn(t, c);
        Player first = t.makeMockPlayer(GameType.SURVIVAL), second = t.makeMockPlayer(GameType.SURVIVAL);
        npc.interact(first, InteractionHand.MAIN_HAND);
        npc.interact(second, InteractionHand.MAIN_HAND);
        t.assertTrue(npc.isBusy(), "greeting did not start");
        t.runAfterDelay(c.actionTicks().get(c.greeting()) + 12, () -> {
            t.assertFalse(npc.isBusy(), "still busy after the greeting");
            npc.interact(second, InteractionHand.MAIN_HAND);
            t.assertTrue(npc.isBusy(), "second greeting refused");
            t.succeed();
        });
    }

    @GameTest(template = EMPTY_STRUCTURE)
    public void playerCanGreet(GameTestHelper t) {
        QingNpcEntity npc = spawn(t, CharacterRegistry.all().iterator().next());
        Player player = t.makeMockPlayer(GameType.SURVIVAL);
        t.assertTrue(npc.interact(player, InteractionHand.MAIN_HAND).consumesAction(), "interaction ignored");
        t.succeed();
    }

    @GameTest(template = EMPTY_STRUCTURE, timeoutTicks = 200)
    public void npcWalksToTarget(GameTestHelper t) {
        for (int x = 0; x < 8; x++) for (int z = 0; z < 8; z++) t.setBlock(x, 1, z, net.minecraft.world.level.block.Blocks.STONE);
        QingNpcEntity npc = QingNpcEntity.spawn(t.getLevel(), CharacterRegistry.all().iterator().next(), Vec3.atBottomCenterOf(t.absolutePos(new BlockPos(1, 2, 1))), 0).orElseThrow();
        Vec3 goal = Vec3.atBottomCenterOf(t.absolutePos(new BlockPos(6, 2, 6)));
        t.onEachTick(() -> npc.getNavigation().moveTo(goal.x, goal.y, goal.z, 1));
        t.succeedWhen(() -> t.assertTrue(npc.position().distanceTo(goal) < 1.5, "still walking"));
    }
}
