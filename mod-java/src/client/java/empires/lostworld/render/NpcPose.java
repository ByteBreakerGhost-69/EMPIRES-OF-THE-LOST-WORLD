package empires.lostworld.render;

import empires.lostworld.entity.QingNpcEntity;
import org.joml.Matrix4f;
import software.bernie.geckolib.constant.dataticket.DataTicket;

/** Rendering state of one NPC on this client: its last pose and whether that pose is due for an update. */
final class NpcPose {
    private static final DataTicket<NpcPose> TICKET = new DataTicket<>("empires_pose", NpcPose.class);
    /** Ticks between pose updates per detail level; 0 means every frame. */
    private static final int[] INTERVAL = {0, 1, 2};

    NpcMesh mesh;
    Matrix4f[] bones;
    int level;
    boolean cull;
    boolean due = true;
    private int lastTick = Integer.MIN_VALUE;

    static NpcPose of(QingNpcEntity npc) {
        var manager = npc.getAnimatableInstanceCache().getManagerForId(npc.getId());
        NpcPose pose = manager.getData(TICKET);
        if (pose == null) manager.setData(TICKET, pose = new NpcPose());
        return pose;
    }

    void prepare(NpcMesh current, int detail, boolean cullBackFaces, int tick) {
        boolean changed = mesh != current || detail < level;
        if (mesh != current) {
            mesh = current;
            bones = new Matrix4f[current.boneCount()];
        }
        level = detail;
        cull = cullBackFaces;
        int wait = INTERVAL[detail];
        due = changed || wait == 0 || tick < lastTick || tick / wait != lastTick / wait;
        if (due) lastTick = tick;
    }
}
