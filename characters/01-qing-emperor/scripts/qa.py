"""blender -b qing_emperor.blend --python scripts/qa.py -- OUTDIR   -> measurements as JSON + rig stress render"""
import bpy,sys,json,math,os,numpy as np,bmesh
from mathutils import Matrix,Vector
from mathutils.bvhtree import BVHTree
out=sys.argv[-1]; rig=bpy.data.objects['Rig_QingEmperor']; ch=[o for o in bpy.data.objects if o.type=='MESH' and o.parent==rig]; r={}
r['objects']=len(ch); r['bones']=len(rig.data.bones); r['faces']=sum(len(o.data.polygons) for o in ch); r['tris']=sum(len(p.vertices)-2 for o in ch for p in o.data.polygons)
r['faces_by_object']=dict(sorted(((o.name,len(o.data.polygons)) for o in ch),key=lambda t:-t[1])[:10])
r['unweighted_verts']={o.name:n for o in ch if (n:=sum(1 for v in o.data.vertices if sum(g.weight for g in v.groups)<.98))}
r['missing_images']=[i.name for i in bpy.data.images if i.source=='FILE' and not os.path.exists(bpy.path.abspath(i.filepath))]
r['absolute_paths']=[i.filepath for i in bpy.data.images if i.source=='FILE' and not i.filepath.startswith('//')]
nm={}
for o in ch:
    b=bmesh.new(); b.from_mesh(o.data); e=sum(1 for e in b.edges if len(e.link_faces)>2); z=sum(1 for f in b.faces if f.calc_area()<1e-12); nm[o.name]=(e,z); b.free()
r['nonmanifold_edges_gt2']={k:v[0] for k,v in nm.items() if v[0]}; r['degenerate_faces']={k:v[1] for k,v in nm.items() if v[1]}
r['nan_verts']=[o.name for o in ch if not np.isfinite(np.array([v.co for v in o.data.vertices])).all()]
def ev(n): dg=bpy.context.evaluated_depsgraph_get(); o=bpy.data.objects[n].evaluated_get(dg); m=o.to_mesh(); V=[o.matrix_world@v.co for v in m.vertices]; F=[tuple(p.vertices) for p in m.polygons]; return V,F
def clip():
    c=BVHTree.FromPolygons(*ev('Piling_Collar')); V,_=ev('Robe_Upper'); up=0
    for v in V:                       # robe poking out above the cape
        h=c.ray_cast(v+Vector((0,0,.0)),Vector((0,0,-1)),.03)
        if h[0]: up+=1
    s=BVHTree.FromPolygons(*ev('Skirt_Pleated')); hp=0
    for n in 'LR':
        for v in ev('Hand_'+n)[0]:
            l,nrm,_,_=s.find_nearest(v); hp+= math.hypot(v.x/1,v.y-.012)<math.hypot(l.x,l.y-.012) and l.z<1.03 and v.z>.1
    return dict(robe_verts_above_cape=up,hand_verts_inside_skirt=hp)
r['clipping_presentation_pose']=clip()
zs=[(o.matrix_world@Vector(c)).z for o in ch for c in o.bound_box]; r['height_with_hat_m']=round(max(zs)-min(zs),3)
def rot(b,ax,d):
    p=rig.pose.bones[b]; m=p.matrix.copy(); h=m.translation.copy(); p.matrix=Matrix.Translation(h)@Matrix.Rotation(math.radians(d),4,ax)@Matrix.Translation(-h)@m; bpy.context.view_layer.update()
rot('upperarm.L','Y',-45); rot('forearm.L','X',-35); rot('forearm.R','X',-45); rot('head','Z',28); rot('spine','Z',8); rot('skirt.6','X',-14); rot('skirt.5','X',-10)
r['clipping_stress_pose']=clip(); json.dump(r,open(out+'/qa.json','w'),indent=1); print(json.dumps(r,indent=1))
S=bpy.context.scene; S.camera=bpy.data.objects['Cam_threequarter']; S.render.resolution_percentage=50; S.cycles.samples=16; S.render.filepath=out+'/rigtest.png'; bpy.ops.render.render(write_still=True)
