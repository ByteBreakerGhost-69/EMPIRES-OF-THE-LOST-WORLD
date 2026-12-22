package empires.lostworld.render;

import com.mojang.blaze3d.vertex.VertexConsumer;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import net.minecraft.world.phys.Vec3;
import org.joml.Matrix4f;
import org.joml.Vector3f;
import software.bernie.geckolib.cache.object.BakedGeoModel;
import software.bernie.geckolib.cache.object.GeoBone;
import software.bernie.geckolib.cache.object.GeoCube;
import software.bernie.geckolib.cache.object.GeoQuad;
import software.bernie.geckolib.cache.object.GeoVertex;

/**
 * A GeckoLib model flattened into arrays. GeckoLib builds matrices per cube and objects per vertex on every frame; here cube rotations are
 * applied once, so a frame costs one matrix per bone. The picture at full detail is the same.
 */
final class NpcMesh {
    /** Cubes whose largest side is smaller than this (square model pixels) are left out at each detail level. */
    private static final double[] MIN_AREA = {0, 0.3, 0.7};
    static final int LEVELS = MIN_AREA.length;
    private static final int QUAD = 3 + 4 * 5;
    private static final float HIDDEN_SCALE = 0.01F;

    final BakedGeoModel source;
    private final GeoBone[] bones;
    private final int[] parents;
    /** Per bone, quads from large to small: normal xyz, then x y z u v for the four corners. */
    private final float[][] quads;
    /** Per quad: 0 for a face of a solid block, otherwise the axes on which a flat face may turn its normal around, plus 8. */
    private final byte[][] flat;
    /** Per detail level and bone: how many quads to draw. */
    private final int[][] counts;

    private record Face(GeoQuad quad, GeoCube cube, double area) {}

    NpcMesh(BakedGeoModel model) {
        source = model;
        List<GeoBone> order = new ArrayList<>();
        List<Integer> parentOf = new ArrayList<>();
        for (GeoBone bone : model.topLevelBones()) collect(bone, -1, order, parentOf);
        bones = order.toArray(GeoBone[]::new);
        parents = parentOf.stream().mapToInt(i -> i).toArray();
        quads = new float[bones.length][];
        flat = new byte[bones.length][];
        counts = new int[LEVELS][bones.length];
        for (int b = 0; b < bones.length; b++) bake(b);
    }

    private static void collect(GeoBone bone, int parent, List<GeoBone> order, List<Integer> parentOf) {
        int index = order.size();
        order.add(bone);
        parentOf.add(parent);
        for (GeoBone child : bone.getChildBones()) collect(child, index, order, parentOf);
    }

    private static double largestSide(Vec3 s) {
        return Math.max(s.x * s.y, Math.max(s.y * s.z, s.x * s.z));
    }

    private void bake(int b) {
        List<Face> faces = new ArrayList<>();
        for (GeoCube cube : bones[b].getCubes()) for (GeoQuad quad : cube.quads()) if (quad != null) faces.add(new Face(quad, cube, largestSide(cube.size())));
        faces.sort(Comparator.comparingDouble(Face::area).reversed());
        float[] data = quads[b] = new float[faces.size() * QUAD];
        flat[b] = new byte[faces.size()];
        int i = 0;
        for (int f = 0; f < faces.size(); f++) {
            Face face = faces.get(f);
            Vec3 pivot = face.cube.pivot().scale(1 / 16d);
            Vec3 turn = face.cube.rotation();
            Vec3 size = face.cube.size();
            Matrix4f m = new Matrix4f().translate((float) pivot.x, (float) pivot.y, (float) pivot.z).rotateZ((float) turn.z).rotateY((float) turn.y).rotateX((float) turn.x)
                    .translate((float) -pivot.x, (float) -pivot.y, (float) -pivot.z);
            Vector3f n = m.transformDirection(new Vector3f(face.quad.normal()));
            data[i++] = n.x; data[i++] = n.y; data[i++] = n.z;
            for (GeoVertex vertex : face.quad.vertices()) {
                Vector3f p = m.transformPosition(new Vector3f(vertex.position()));
                data[i++] = p.x; data[i++] = p.y; data[i++] = p.z; data[i++] = vertex.texU(); data[i++] = vertex.texV();
            }
            if (size.x == 0 || size.y == 0 || size.z == 0)
                flat[b][f] = (byte) (8 | (size.y == 0 || size.z == 0 ? 1 : 0) | (size.x == 0 || size.z == 0 ? 2 : 0) | (size.x == 0 || size.y == 0 ? 4 : 0));
            for (int level = 0; level < LEVELS; level++) if (face.area >= MIN_AREA[level]) counts[level][b] = f + 1;
        }
    }

    int boneCount() {
        return bones.length;
    }

    int quadCount(int level) {
        int sum = 0;
        for (int n : counts[level]) sum += n;
        return sum;
    }

    /** Copies the pose GeckoLib has just animated into matrices that belong to one NPC. Bones scaled to nothing become null. */
    void capture(Matrix4f[] out) {
        for (int b = 0; b < bones.length; b++) {
            GeoBone bone = bones[b];
            Matrix4f parent = parents[b] < 0 ? null : out[parents[b]];
            if (parents[b] >= 0 && parent == null || bone.isHidden() || bone.getScaleX() < HIDDEN_SCALE) {
                out[b] = null;
                continue;
            }
            Matrix4f m = out[b] == null ? out[b] = new Matrix4f() : out[b];
            if (parent == null) m.identity(); else m.set(parent);
            float px = bone.getPivotX() / 16F, py = bone.getPivotY() / 16F, pz = bone.getPivotZ() / 16F;
            m.translate(px - bone.getPosX() / 16F, py + bone.getPosY() / 16F, pz + bone.getPosZ() / 16F)
                    .rotateZ(bone.getRotZ()).rotateY(bone.getRotY()).rotateX(bone.getRotX())
                    .scale(bone.getScaleX(), bone.getScaleY(), bone.getScaleZ()).translate(-px, -py, -pz);
        }
    }

    /**
     * @param cull skip faces that point away from the camera; only valid when the camera is the origin of {@code view}
     */
    void draw(Matrix4f view, Matrix4f[] pose, int level, boolean cull, VertexConsumer out, int light, int overlay, int colour) {
        Matrix4f m = new Matrix4f();
        for (int b = 0; b < bones.length; b++) {
            int count = counts[level][b];
            if (count == 0 || pose[b] == null) continue;
            view.mul(pose[b], m);
            float xx = m.m00(), xy = m.m01(), xz = m.m02(), yx = m.m10(), yy = m.m11(), yz = m.m12(), zx = m.m20(), zy = m.m21(), zz = m.m22(), tx = m.m30(), ty = m.m31(), tz = m.m32();
            float[] d = quads[b];
            byte[] f = flat[b];
            for (int q = 0, i = 0; q < count; q++, i += QUAD) {
                float a = d[i], e = d[i + 1], c = d[i + 2];
                float nx = xx * a + yx * e + zx * c, ny = xy * a + yy * e + zy * c, nz = xz * a + yz * e + zz * c;
                if (f[q] == 0) {
                    if (cull) {
                        float x = d[i + 3], y = d[i + 4], z = d[i + 5];
                        if (nx * (xx * x + yx * y + zx * z + tx) + ny * (xy * x + yy * y + zy * z + ty) + nz * (xz * x + yz * y + zz * z + tz) > 0) continue;
                    }
                }
                float length = (float) (1 / Math.sqrt(nx * nx + ny * ny + nz * nz));
                nx *= length; ny *= length; nz *= length;
                if (f[q] != 0) {
                    if (nx < 0 && (f[q] & 1) != 0) nx = -nx;
                    if (ny < 0 && (f[q] & 2) != 0) ny = -ny;
                    if (nz < 0 && (f[q] & 4) != 0) nz = -nz;
                }
                for (int v = i + 3; v < i + QUAD; v += 5) {
                    float x = d[v], y = d[v + 1], z = d[v + 2];
                    out.addVertex(xx * x + yx * y + zx * z + tx, xy * x + yy * y + zy * z + ty, xz * x + yz * y + zz * z + tz, colour, d[v + 3], d[v + 4], overlay, light, nx, ny, nz);
                }
            }
        }
    }
}
