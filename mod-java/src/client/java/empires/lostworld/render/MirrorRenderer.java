package empires.lostworld.render;

import com.mojang.blaze3d.pipeline.RenderTarget;
import com.mojang.blaze3d.pipeline.TextureTarget;
import com.mojang.blaze3d.systems.RenderSystem;
import com.mojang.blaze3d.vertex.BufferBuilder;
import com.mojang.blaze3d.vertex.BufferUploader;
import com.mojang.blaze3d.vertex.ByteBufferBuilder;
import com.mojang.blaze3d.vertex.DefaultVertexFormat;
import com.mojang.blaze3d.vertex.MeshData;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.Tesselator;
import com.mojang.blaze3d.vertex.VertexBuffer;
import com.mojang.blaze3d.vertex.VertexFormat;
import empires.lostworld.palace.PalaceBlock;
import empires.lostworld.palace.PalaceBlocks;
import empires.lostworld.palace.PalaceEntities;
import empires.lostworld.palace.SeatEntity;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientBlockEntityEvents;
import net.fabricmc.fabric.api.client.rendering.v1.CoreShaderRegistrationCallback;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderContext;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderEvents;
import net.minecraft.client.Minecraft;
import net.minecraft.client.multiplayer.ClientLevel;
import net.minecraft.client.renderer.ItemBlockRenderTypes;
import net.minecraft.client.renderer.LevelRenderer;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.ShaderInstance;
import net.minecraft.client.renderer.entity.EntityRenderDispatcher;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import net.minecraft.util.RandomSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.block.RenderShape;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;
import org.joml.Matrix4f;
import org.lwjgl.opengl.GL11;

/**
 * True reflections in the palace mirrors. For the nearest mirrors in view, the blocks, people and animals in front of the glass are drawn once more,
 * turned over at the plane of the glass, into a picture of their own; the glass then shows that picture. What lies farther than {@link #DEPTH} blocks is not in it.
 */
public final class MirrorRenderer {
    private static final int SIDE = 16, DEPTH = 30, BELOW = 3, ABOVE = 8, MIRRORS = 2;
    private static final double SEEN = 24;
    private static final Set<BlockPos> KNOWN = new HashSet<>();
    private static final Map<BlockPos, Room> ROOMS = new HashMap<>();
    private static RenderTarget picture;
    private static ShaderInstance shader;
    /** Mirrors drawn in the last frame, and entities in them; for the tests. */
    public static int drawn, reflected;

    /** The blocks in front of one mirror, ready for the graphics card. */
    private static final class Room { VertexBuffer buffer; int blocks, contents; long seen; boolean empty = true; }
    /** Glass of one mirror: centre, half width along the wall, lower and upper edge, plane, and the direction it looks. */
    private record Glass(BlockPos pos, Direction front, double plane, double from, double to, double low, double high) {}

    private MirrorRenderer() {}

    public static void register() {
        ClientBlockEntityEvents.BLOCK_ENTITY_LOAD.register((e, l) -> { if (e.getType() == PalaceEntities.MIRROR) KNOWN.add(e.getBlockPos().immutable()); });
        ClientBlockEntityEvents.BLOCK_ENTITY_UNLOAD.register((e, l) -> { if (e.getType() == PalaceEntities.MIRROR) forget(e.getBlockPos()); });
        CoreShaderRegistrationCallback.EVENT.register(c -> c.register(ResourceLocation.fromNamespaceAndPath("empires", "mirror"), DefaultVertexFormat.POSITION, s -> shader = s));
        WorldRenderEvents.AFTER_ENTITIES.register(MirrorRenderer::frame);
    }

    private static void forget(BlockPos p) { KNOWN.remove(p); Room r = ROOMS.remove(p); if (r != null && r.buffer != null) r.buffer.close(); }

    /** Where the glass is, or null for the ornaments that belong to a mirror. */
    private static Glass glass(ClientLevel l, BlockPos p) {
        BlockState s = l.getBlockState(p); PalaceBlocks.Info i = PalaceBlocks.info(s.getBlock()); if (i == null || !i.is("mirror")) return null;
        double x0, x1, y0, y1; double z = 9 / 16.0;
        if (i.name().equals("palace_mirror")) { x0 = -3 / 16.0; x1 = 19 / 16.0; y0 = 5 / 16.0; y1 = PalaceBlocks.is(l.getBlockState(p.above(2)), "mirror") ? 36 / 16.0 : 2; }
        else if (i.name().equals("mirror_stand")) { x0 = 4 / 16.0; x1 = 12 / 16.0; y0 = 4 / 16.0; y1 = 13 / 16.0; } else return null;
        Direction f = s.getValue(PalaceBlock.FACING); boolean alongX = f.getAxis() == Direction.Axis.Z; double base = alongX ? p.getX() : p.getZ(); boolean turned = f == Direction.SOUTH || f == Direction.WEST;
        double plane = (alongX ? p.getZ() : p.getX()) + (f == Direction.NORTH || f == Direction.WEST ? z : 1 - z);
        return new Glass(p, f, plane, base + (turned ? 1 - x1 : x0), base + (turned ? 1 - x0 : x1), p.getY() + y0, p.getY() + y1);
    }

    private static void frame(WorldRenderContext c) {
        drawn = 0; reflected = 0; Minecraft mc = Minecraft.getInstance(); if (shader == null || KNOWN.isEmpty() || mc.level == null) return;
        Vec3 eye = c.camera().getPosition(); List<Glass> near = new ArrayList<>();
        for (BlockPos p : List.copyOf(KNOWN)) {
            if (p.distToCenterSqr(eye) > SEEN * SEEN) continue; Glass g = glass(mc.level, p); if (g == null) continue; boolean z = g.front.getAxis() == Direction.Axis.Z; double ahead = ((z ? eye.z : eye.x) - g.plane) * (z ? g.front.getStepZ() : g.front.getStepX()); if (ahead < .05) continue;
            AABB box = z ? new AABB(g.from, g.low, g.plane - .05, g.to, g.high, g.plane + .05) : new AABB(g.plane - .05, g.low, g.from, g.plane + .05, g.high, g.to); if (c.frustum() == null || c.frustum().isVisible(box)) near.add(g);
        }
        near.sort(Comparator.comparingDouble(g -> g.pos.distToCenterSqr(eye) / (g.high - g.low)));
        for (Glass g : near.subList(0, Math.min(MIRRORS, near.size()))) draw(mc, c, g, eye);
    }

    private static void draw(Minecraft mc, WorldRenderContext c, Glass g, Vec3 eye) {
        RenderTarget main = mc.getMainRenderTarget(); if (picture == null) picture = new TextureTarget(main.width, main.height, true, Minecraft.ON_OSX); else if (picture.width != main.width || picture.height != main.height) picture.resize(main.width, main.height, Minecraft.ON_OSX);
        boolean z = g.front.getAxis() == Direction.Axis.Z; Matrix4f view = new Matrix4f(RenderSystem.getModelViewMatrix()), projection = new Matrix4f(RenderSystem.getProjectionMatrix()); double plane = g.plane - (z ? eye.z : eye.x);
        Matrix4f over = new Matrix4f().translate(z ? 0 : (float) (2 * plane), 0, z ? (float) (2 * plane) : 0).scale(z ? 1 : -1, 1, z ? -1 : 1);
        if (mc.renderBuffers().bufferSource() instanceof MultiBufferSource.BufferSource b) b.endBatch();                    // what was waiting belongs to the ordinary picture
        float[] fog = RenderSystem.getShaderFogColor(); picture.setClearColor(fog[0], fog[1], fog[2], 1); picture.clear(Minecraft.ON_OSX); picture.bindWrite(true);
        RenderSystem.enableDepthTest(); RenderSystem.depthMask(true); GL11.glFrontFace(GL11.GL_CW);                          // a mirror image turns every surface inside out
        try { room(mc.level, g, eye, view, projection, over); people(mc, c, g, eye, over, z); } finally { GL11.glFrontFace(GL11.GL_CCW); main.bindWrite(true); }
        glass(g, eye, view, projection, z); drawn++;
    }

    /** The blocks. They are collected again only when something in front of the mirror has changed. */
    private static void room(ClientLevel l, Glass g, Vec3 eye, Matrix4f view, Matrix4f projection, Matrix4f over) {
        Room r = ROOMS.computeIfAbsent(g.pos, p -> new Room()); if (l.getGameTime() - r.seen >= 20 || r.seen > l.getGameTime() || r.buffer == null && r.seen == 0) collect(l, g, r); if (r.empty) return;
        RenderType t = RenderType.cutoutMipped(); t.setupRenderState(); RenderSystem.disableBlend(); ShaderInstance s = RenderSystem.getShader();
        if (s != null) { if (s.CHUNK_OFFSET != null) s.CHUNK_OFFSET.set(0F, 0F, 0F); Matrix4f m = new Matrix4f(view).mul(over).translate((float) (g.pos.getX() - eye.x), (float) (g.pos.getY() - eye.y), (float) (g.pos.getZ() - eye.z)); r.buffer.bind(); r.buffer.drawWithShader(m, projection, s); VertexBuffer.unbind(); }
        t.clearRenderState();
    }

    private static void collect(ClientLevel l, Glass g, Room r) {
        r.seen = l.getGameTime(); Direction side = g.front.getClockWise(); BlockPos a = g.pos.relative(side, -SIDE).below(BELOW), b = g.pos.relative(side, SIDE).relative(g.front, DEPTH).above(ABOVE); int sum = 1, n = 0;
        for (BlockPos p : BlockPos.betweenClosed(a, b)) { BlockState s = l.getBlockState(p); if (!s.isAir()) { n++; sum = sum * 31 + System.identityHashCode(s) + p.hashCode(); if ((n & 15) == 0) sum = sum * 31 + LevelRenderer.getLightColor(l, p.above()); } }
        if (r.buffer != null && sum == r.contents) return; r.contents = sum; r.blocks = n; Minecraft mc = Minecraft.getInstance(); RandomSource random = RandomSource.create(); PoseStack at = new PoseStack();
        try (ByteBufferBuilder memory = new ByteBufferBuilder(RenderType.cutoutMipped().bufferSize())) {
            BufferBuilder out = new BufferBuilder(memory, VertexFormat.Mode.QUADS, DefaultVertexFormat.BLOCK);
            for (BlockPos p : BlockPos.betweenClosed(a, b)) {
                BlockState s = l.getBlockState(p); if (s.getRenderShape() != RenderShape.MODEL || ItemBlockRenderTypes.getChunkRenderType(s) == RenderType.translucent() || p.equals(g.pos) || p.equals(g.pos.above(2)) && PalaceBlocks.is(s, "mirror")) continue;
                at.pushPose(); at.translate(p.getX() - g.pos.getX(), p.getY() - g.pos.getY(), p.getZ() - g.pos.getZ()); mc.getBlockRenderer().renderBatched(s, p, l, at, out, true, random); at.popPose();
            }
            MeshData mesh = out.build(); r.empty = mesh == null; if (mesh == null) return; if (r.buffer == null) r.buffer = new VertexBuffer(VertexBuffer.Usage.DYNAMIC); r.buffer.bind(); r.buffer.upload(mesh); VertexBuffer.unbind();
        }
    }

    /** Everybody in front of the glass, the viewer included. */
    private static void people(Minecraft mc, WorldRenderContext c, Glass g, Vec3 eye, Matrix4f over, boolean z) {
        float part = c.tickCounter().getGameTimeDeltaPartialTick(false); EntityRenderDispatcher d = mc.getEntityRenderDispatcher(); MultiBufferSource.BufferSource buffers = mc.renderBuffers().bufferSource(); PoseStack at = new PoseStack(); at.last().pose().mul(over); at.last().normal().scale(z ? 1 : -1, 1, z ? -1 : 1);
        AABB box = new AABB(g.pos).inflate(SIDE, ABOVE, SIDE).expandTowards(Vec3.atLowerCornerOf(g.front.getNormal()).scale(DEPTH)); d.setRenderShadow(false);
        try {
            for (Entity e : mc.level.getEntities((Entity) null, box, e -> !e.isSpectator() && !(e instanceof SeatEntity))) {
                double x = Mth.lerp(part, e.xOld, e.getX()), y = Mth.lerp(part, e.yOld, e.getY()), w = Mth.lerp(part, e.zOld, e.getZ()); if (((z ? w : x) - g.plane) * (z ? g.front.getStepZ() : g.front.getStepX()) < .1) continue;
                d.render(e, x - eye.x, y - eye.y, w - eye.z, Mth.lerp(part, e.yRotO, e.getYRot()), part, at, buffers, d.getPackedLightCoords(e, part)); reflected++;
            }
            buffers.endBatch();
        } finally { d.setRenderShadow(mc.options.entityShadows().get()); }
    }

    /** The glass itself, a hair in front of the model, showing the picture at the same place on the screen. */
    private static void glass(Glass g, Vec3 eye, Matrix4f view, Matrix4f projection, boolean z) {
        float p = (float) (g.plane + (z ? g.front.getStepZ() : g.front.getStepX()) * .004 - (z ? eye.z : eye.x)), a = (float) (g.from - (z ? eye.x : eye.z)), b = (float) (g.to - (z ? eye.x : eye.z)), y0 = (float) (g.low - eye.y), y1 = (float) (g.high - eye.y);
        RenderSystem.setShader(() -> shader); RenderSystem.setShaderTexture(0, picture.getColorTextureId()); RenderSystem.enableDepthTest(); RenderSystem.depthMask(true); RenderSystem.disableBlend(); RenderSystem.disableCull();
        BufferBuilder out = Tesselator.getInstance().begin(VertexFormat.Mode.QUADS, DefaultVertexFormat.POSITION);
        for (float[] v : new float[][] {{a, y0}, {b, y0}, {b, y1}, {a, y1}}) { if (z) out.addVertex(v[0], v[1], p); else out.addVertex(p, v[1], v[0]); }
        BufferUploader.drawWithShader(out.buildOrThrow()); RenderSystem.enableCull();
    }
}
