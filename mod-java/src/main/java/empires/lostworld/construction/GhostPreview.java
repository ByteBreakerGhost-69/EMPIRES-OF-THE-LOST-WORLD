package empires.lostworld.construction;

import it.unimi.dsi.fastutil.shorts.ShortOpenHashSet;
import java.util.HashMap;
import java.util.Map;
import net.minecraft.core.BlockPos;
import net.minecraft.core.SectionPos;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.protocol.game.ClientboundSectionBlocksUpdatePacket;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.level.chunk.LevelChunk;
import net.minecraft.world.level.chunk.LevelChunkSection;

/** Shows the building to one player only. The blocks are sent as if they stood there; the world on the server is not changed. */
final class GhostPreview {
    private GhostPreview() {}

    /** Sends the blueprint (show) or the real blocks (hide) for every loaded section of the site. Returns the number of cells sent. */
    static int send(ServerPlayer player, Blueprint b, Site site, boolean show) {
        ServerLevel level = player.serverLevel(); Map<SectionPos, ShortOpenHashSet> cells = new HashMap<>(); Map<SectionPos, LevelChunkSection> ghosts = new HashMap<>(); BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos(); int sent = 0;
        for (Blueprint.Unit u : b.units) for (int i = 0; i < u.cells().length; i++) {
            site.at(b, u.cells()[i], p); if (!level.hasChunkAt(p)) continue;
            SectionPos s = SectionPos.of(p); cells.computeIfAbsent(s, q -> new ShortOpenHashSet()).add(SectionPos.sectionRelativePos(p)); sent++;
            if (show) ghosts.computeIfAbsent(s, q -> new LevelChunkSection(level.registryAccess().registryOrThrow(Registries.BIOME))).setBlockState(p.getX() & 15, p.getY() & 15, p.getZ() & 15, u.states()[i].rotate(site.rotation()), false);
        }
        cells.forEach((s, set) -> { LevelChunk c = level.getChunk(s.x(), s.z()); player.connection.send(new ClientboundSectionBlocksUpdatePacket(s, set, show ? ghosts.get(s) : c.getSection(c.getSectionIndexFromSectionY(s.y())))); });
        return sent;
    }
}
