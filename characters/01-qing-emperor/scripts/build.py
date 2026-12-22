"""Builds qing_emperor.blend from nothing.  blender -b --factory-startup --python build.py
Metres, Z up, character faces -Y, character's left = +X. Rest pose = A-pose; presentation pose is on the armature."""
import bpy, os, math, time, numpy as np, openvdb as vdb
from mathutils import Vector, Matrix, Quaternion
from mathutils.bvhtree import BVHTree
T0=time.time(); HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); TEX=ROOT+'/textures/'
bpy.ops.wm.read_factory_settings(use_empty=True); SC=bpy.context.scene; rng=np.random.default_rng(7)
A=np.array; COLS={}
def coll(n):
    if n not in COLS: COLS[n]=bpy.data.collections.new(n); SC.collection.children.link(COLS[n])
    return COLS[n]
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
# ---------- materials ----------
def srgb(c): c=A(c)/255; return tuple(np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4))
def mat(name,col=(1,1,1),rough=.5,metal=0,sheen=0,**kw):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*srgb(col),1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Sheen Weight'].default_value=sheen
    for k,v in kw.items(): b.inputs[k.replace('_',' ')].default_value=v
    return m
def img(m,f,data=False,ext='REPEAT'):
    n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(TEX+f,check_existing=True); n.extension=ext
    if data: n.image.colorspace_settings.name='Non-Color'
    return n
def bump(m,src,dist,strength=.6,weave=1400):
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; u=nt.nodes.new('ShaderNodeTexCoord'); w=nt.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=weave
    nt.links.new(u.outputs['Object'],w.inputs['Vector'])
    b1=nt.nodes.new('ShaderNodeBump'); b1.inputs['Distance'].default_value=.0003; b1.inputs['Strength'].default_value=.35; nt.links.new(w.outputs['Fac'],b1.inputs['Height'])
    b2=nt.nodes.new('ShaderNodeBump'); b2.inputs['Distance'].default_value=dist; b2.inputs['Strength'].default_value=strength
    nt.links.new(src,b2.inputs['Height']); nt.links.new(b1.outputs[0],b2.inputs['Normal']); nt.links.new(b2.outputs[0],b.inputs['Normal'])
def embroid(name,f,alpha=False,rough=.5):
    m=mat(name,rough=rough,sheen=.15); nt=m.node_tree; b=nt.nodes['Principled BSDF']; ex='CLIP' if alpha else 'REPEAT'
    c=img(m,f+'_col.png',ext=ex); g=img(m,f+'_gold.png',True,ex); nt.links.new(c.outputs[0],b.inputs['Base Color'])
    if alpha: nt.links.new(c.outputs[1],b.inputs['Alpha'])
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Max'].default_value=.55; nt.links.new(g.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Metallic'])
    r=nt.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=rough; r.inputs['To Max'].default_value=.33; nt.links.new(g.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Roughness'])
    bump(m,g.outputs[0],.0009); return m
def silk(name,col,col2,rough=.42):
    m=mat(name,rough=rough,sheen=.25); nt=m.node_tree; b=nt.nodes['Principled BSDF']; d=img(m,'damask.png',True)
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*srgb(col),1); mx.inputs[7].default_value=(*srgb(col2),1)
    nt.links.new(d.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],b.inputs['Base Color']); bump(m,d.outputs[0],.0003,.4); return m
def vcol(name,rough,**kw):
    m=mat(name,rough=rough,**kw); a=m.node_tree.nodes.new('ShaderNodeAttribute'); a.attribute_name='Col'
    m.node_tree.links.new(a.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']); return m
M=dict(skin=vcol('Skin',.48,Subsurface_Weight=.12,Subsurface_Scale=.006),eye=vcol('Eye',.08,Coat_Weight=1.0),
 yellow=silk('Silk_ImperialYellow',(226,160,22),(240,184,54)),blue=silk('Silk_StoneBlue',(19,27,64),(30,42,92)),
 skirt=embroid('Emb_Skirt','skirt'),waist=embroid('Emb_Waist','waist'),piling=embroid('Emb_Piling','piling'),cuff=embroid('Emb_Cuff','cuff'),trim=embroid('Emb_Trim','trim'),
 roundel=embroid('Emb_Roundel','roundel',True),gold=mat('Gold',(232,178,74),.26,1),pearl=mat('Pearl',(238,232,216),.18,0,Coat_Weight=.6),
 lapis=mat('Lapis',(24,48,130),.2,0,Coat_Weight=.5),coral=mat('Coral',(196,46,30),.25,0,Coat_Weight=.4),turq=mat('Turquoise',(54,160,160),.35),ruby=mat('Ruby',(150,10,24),.06,0,Coat_Weight=1.0),
 fur=mat('Fur_Dark',(38,26,20),.62,0,.2),hair=mat('Hair',(20,16,14),.42),floss=mat('Silk_RedFloss',(176,18,16),.4,0,.3),
 boot=mat('Boot_BlackSatin',(16,15,18),.38,0,.3),sole=mat('Boot_WhiteSole',(226,220,204),.75),ltblue=mat('Silk_PaleBlue',(120,160,196),.45,0,.3),belt=mat('Belt_YellowSilk',(214,150,20),.5,0,.2))
_n=M['skin'].node_tree.nodes.new('ShaderNodeTexNoise'); _n.inputs['Scale'].default_value=420; bump(M['skin'],_n.outputs[0],.00035,.5,1600)
# ---------- mesh helpers ----------
OBJ={}
def mk(name,V,F,m,group,uv=None,col=None,smooth=True):
    me=bpy.data.meshes.new(name); V=np.asarray(V,np.float32); F=np.asarray(F,np.int32)
    me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); k=F.shape[1]
    me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32))
    me.update(calc_edges=True); me.validate()
    me.polygons.foreach_set('use_smooth',np.full(len(me.polygons),smooth))
    if uv is not None: l=me.uv_layers.new(name='UV'); l.data.foreach_set('uv',np.asarray(uv,np.float32)[F.ravel()].ravel())
    if col is not None: a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[col,np.ones(len(V))].astype(np.float32).ravel())
    o=bpy.data.objects.new(name,me); coll(group).objects.link(o); me.materials.append(M[m]); OBJ[name]=o; return o
def grid_faces(m,n):
    i=np.arange(m-1)[:,None]*n+np.arange(n-1)[None]; return np.stack([i,i+1,i+n+1,i+n],-1).reshape(-1,4)
def loft(name,R,m,group,uvs=(1,1),uv=None,flip=False):
    """R (rings, segs, 3), closed; a seam column is duplicated so the UVs are continuous"""
    R=np.concatenate([R,R[:,:1]],1); a,b=R.shape[:2]; F=grid_faces(a,b); F=F[:,::-1] if flip else F
    if uv is None: uv=np.stack(np.meshgrid(np.linspace(0,uvs[0],b),np.linspace(uvs[1],0,a)),-1).reshape(-1,2)
    return mk(name,R.reshape(-1,3),F,m,group,uv)
def tubes(name,P,r0,r1,m,group,sides=3,taper=1.0):
    """P (N,k,3) polylines -> tapered tubes in one mesh"""
    P=np.asarray(P,float); N,k,_=P.shape; T=np.gradient(P,axis=1); T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9
    mt=np.abs(T).mean(1); ref=np.eye(3)[mt.argmin(1)][:,None]; U=np.cross(T,ref); U/=np.linalg.norm(U,axis=2,keepdims=True)+1e-9; W=np.cross(T,U)
    r=(r0+(r1-r0)*np.linspace(0,1,k)**taper)[None,:,None,None]; a=np.linspace(0,2*np.pi,sides,endpoint=False)
    V=P[:,:,None]+r*(U[:,:,None]*np.cos(a)[None,None,:,None]+W[:,:,None]*np.sin(a)[None,None,:,None])
    i=np.arange(k-1)[:,None]*sides; j=np.arange(sides)[None]; j2=(j+1)%sides
    f=np.stack([i+j,i+sides+j,i+sides+j2,i+j2],-1).reshape(-1,4); F=(f[None]+(np.arange(N)*k*sides)[:,None,None]).reshape(-1,4)
    return mk(name,V.reshape(-1,3),F,m,group)
def sph(n=16,h=10):
    t=np.linspace(0,np.pi,h); p=np.linspace(0,2*np.pi,n,endpoint=False)
    V=np.stack([np.outer(np.sin(t),np.cos(p)),np.outer(np.sin(t),np.sin(p)),np.outer(np.cos(t),np.ones(n))],-1); V[0]*=[1e-3,1e-3,1]; V[-1]*=[1e-3,1e-3,1]
    i=np.arange(h-1)[:,None]*n; j=np.arange(n)[None]; return V.reshape(-1,3),np.stack([i+j,i+n+j,i+n+(j+1)%n,i+(j+1)%n],-1).reshape(-1,4)
def balls(name,C,r,m,group,n=16,h=10,scale=(1,1,1)):
    S,F=sph(n,h); C=np.atleast_2d(C); r=np.broadcast_to(np.asarray(r,float),len(C))
    return mk(name,(C[:,None]+S[None]*A(scale)*r[:,None,None]).reshape(-1,3),(F[None]+(np.arange(len(C))*len(S))[:,None,None]).reshape(-1,4),m,group)
def smooth_line(P,n):
    P=A(P,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; P2=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for s in np.linspace(0,t[-1],n):
        i=min(np.searchsorted(t,s,'right')-1,len(P)-2); u=(s-t[i])/(t[i+1]-t[i]); a,b,c,d=P2[i:i+4]
        o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return A(o)
# ---------- signed distance sculpting ----------
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def ell(P,c,r):
    q=[(P[i]-c[i]) for i in range(3)]; k0=np.sqrt(sum((q[i]/r[i])**2 for i in range(3))); k1=np.sqrt(sum((q[i]/r[i]**2)**2 for i in range(3)))+1e-9; return k0*(k0-1)/k1
def cap(P,a,b,ra,rb=None):
    rb=ra if rb is None else rb; a,b=A(a,float),A(b,float); d=b-a; t=np.clip(sum((P[i]-a[i])*d[i] for i in range(3))/(d@d),0,1)
    return np.sqrt(sum((P[i]-a[i]-t*d[i])**2 for i in range(3)))-(ra+(rb-ra)*t)
def space(lo,hi,dx): return np.meshgrid(*[np.arange(l,h,dx,dtype=np.float32) for l,h in zip(lo,hi)],indexing='ij')
def surf(D,lo,dx,relax=2):
    D=np.asarray(D,np.float32).copy()
    for ax in range(3): s=[slice(None)]*3; s[ax]=[0,-1]; D[tuple(s)]=np.maximum(D[tuple(s)],dx)
    g=vdb.FloatGrid(1.0); g.copyFromArray(D); V,F=g.convertToQuads(isovalue=0.0); V=np.asarray(V,float)*dx+A(lo); F=np.asarray(F,np.int64)
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]
    if np.einsum('ij,ij->i',a-V.mean(0),np.cross(b-a,c-a)).sum()<0: F=F[:,::-1]
    for _ in range(relax): V=V+.5*(nbmean(V,F)-V)
    return V,F
def nbmean(X,F):
    s=np.zeros_like(X); n=np.zeros(len(X))
    for a,b in((0,1),(1,2),(2,3),(3,0)):
        for p,q in((a,b),(b,a)): np.add.at(s,F[:,p],X[F[:,q]]); np.add.at(n,F[:,p],1)
    return s/np.maximum(n,1).reshape(-1,*[1]*(X.ndim-1))
# ---------- skeleton landmarks ----------
SH=A([.170,.012,1.392]); ang=math.radians(40); AD=A([math.sin(ang),0,-math.cos(ang)]); AN=A([math.cos(ang),0,math.sin(ang)]); EL=SH+.285*AD; WR=EL+.255*AD
mir=lambda p,s: A(p)*[s,1,1]
HC=A([0,0,1.605])
# ================= HEAD =================
lo,hi,dx=(-.098,-.128,-.215),(.098,.122,.14),.00145
P=space(lo,hi,dx); X,Y,Z=P; Q=[np.abs(X),Y,Z]        # symmetric: evaluate with |x|
D=ell(P,(0,.016,.038),(.0745,.093,.088))
D=smin(D,ell(P,(0,-.026,-.030),(.0600,.060,.078)),.030)
D=smin(D,cap(Q,(.054,.004,-.046),(.018,-.060,-.094),.0175,.0165),.024)
D=smin(D,ell(P,(0,-.073,-.099),(.019,.0145,.0145)),.016)
D=smin(D,ell(Q,(.043,-.056,-.020),(.021,.018,.017)),.020)
D=smin(D,cap(P,(0,.022,-.05),(0,.034,-.23),.054,.058),.022)
D=smin(D,cap(Q,(.012,-.0795,.0245),(.046,-.068,.0275),.0085,.007),.013)
D=smax(D,-ell(Q,(.0315,-.0905,.0035),(.0175,.0125,.0105)),.012)       # orbit
D=smin(D,cap(P,(0,-.080,.018),(0,-.0995,-.0255),.0062,.0088),.011)   # nose
D=smin(D,ell(P,(0,-.1015,-.030),(.0100,.0098,.0090)),.007)
D=smin(D,ell(Q,(.0122,-.0915,-.0335),(.0072,.0098,.0070)),.0055)
D=smax(D,-ell(Q,(.0062,-.0975,-.0405),(.0032,.0050,.0042)),.0022)
D=smin(D,cap(P,(0,-.080,-.050),(0,-.082,-.080),.014),.016)
D=smax(D,-cap(P,(0,-.0985,-.044),(0,-.0965,-.055),.0022),.004)
D=smin(D,cap(Q,(.0030,-.0905,-.0615),(.0205,-.0800,-.0665),.0050,.0028),.004)    # lips
D=smin(D,cap(Q,(0,-.0900,-.0730),(.0185,-.0805,-.0695),.0058,.0030),.004)
D=smax(D,-cap(Q,(0,-.0985,-.0672),(.0250,-.0835,-.0680),.0020,.0014),.0025)
D=smax(D,-cap(P,(-.010,-.0965,-.0835),(.010,-.0965,-.0835),.0050),.008)
D=smax(D,-cap(Q,(.0185,-.0965,-.0360),(.0315,-.0865,-.0640),.0026),.007)          # nasolabial
EY=A([.0315,-.0690,.0035]); R=.0128
lid=ell(Q,EY,(R+.0021,)*3); ex=(Q[0]-EY[0]); hz=.0048*np.clip(1-(ex/.0150)**2,0,1)**.6
slit=np.maximum(np.abs(Z-(EY[2]+ex*.10-.0004))-hz,Y+.060)
D=smin(D,lid,.0045); D=smax(D,-slit*.8,.0016)
D=smin(D,cap(Q,(.020,-.0800,.0118),(.0445,-.0725,.0125),.0022,.0020),.006)        # upper lid fold
eq=[Q[0]-.0765-.42*(Y+.001),Y-.15*(Z+.004),Z]; ear=ell(eq,(0,.014,-.002),(.0036,.0165,.0290)); ear=smin(ear,ell(eq,(.0005,.004,-.030),(.0042,.0085,.0090)),.006)
arc=[(.001,.001,.002),(.002,.004,.018),(.0025,.013,.0275),(.0028,.024,.024),(.0025,.0295,.010),(.0020,.0270,-.008),(.0015,.0185,-.022),(.001,.0090,-.031)]
for p_,q_ in zip(arc,arc[1:]): ear=smin(ear,cap(eq,p_,q_,.0030),.0025)
ear=smin(ear,cap(eq,(.0015,.017,-.014),(.0015,.0185,.012),.0024),.003); ear=smax(ear,-ell(eq,(.0045,.0105,-.003),(.0048,.0062,.0115)),.003); ear=smin(ear,ell(eq,(.002,.0015,-.004),(.0035,.0035,.0055)),.003)
D=smin(D,ear,.006); D=np.maximum(D,-(Z+.20)); D[0]+=0
V,F=surf(D,lo,dx,1); x,y,z=V.T; ax_=np.abs(x)
C=np.tile(A([.50,.268,.158]),(len(V),1))
def tint(C,w,c): return C*(1-w[:,None])+A(c)*w[:,None]
g=lambda cx,cy,cz,s:np.exp(-((ax_-cx)**2+(y-cy)**2+(z-cz)**2)/(2*s*s))
C=tint(C,.35*g(.044,-.07,-.026,.014)+.35*g(0,-.107,-.03,.009)+.3*g(.08,.014,0,.02),(.56,.21,.13))
lipw=ss(.0002,-.0010,(np.abs(z+.0672-ax_*.02)-.0088*np.clip(1-(ax_/.0215)**2,0,1)**.55))*(y<-.076)
C=tint(C,lipw*.75,(.40,.115,.085)); C=tint(C,.55*g(.0315,-.083,-.007,.008),(.40,.19,.115))
C=tint(C,.55*ss(.0165,.0145,np.abs(ax_-.0315))*ss(.0022,.0006,np.abs(np.abs(z-.0035-(ax_-.0315)*.1)-.0050*np.sqrt(np.clip(1-((ax_-.0315)/.0152)**2,0,1))))*(y<-.066),(.05,.022,.015))
C=tint(C,.75*ss(.030,.060,y)*ss(-.055,-.02,z),(.05,.035,.03)); C*= (1+rng.normal(0,.02,len(V)))[:,None]
mk('Head',V+HC,F,'skin','01_Body',col=C); HEADV=V+HC; HB=BVHTree.FromPolygons([tuple(v) for v in HEADV],[tuple(f) for f in F.tolist()])
for s,n in((1,'L'),(-1,'R')):                        # eyeballs, pole forward
    S,Fs=sph(40,40); q=np.stack([S[:,0],-S[:,2],S[:,1]],1); a=np.arccos(np.clip(S[:,2],-1,1)); 
    c=np.tile(A([.72,.66,.58]),(len(S),1)); c=tint(c,ss(.50,.46,a),(.055,.022,.010)); c=tint(c,ss(.225,.20,a),(.002,.002,.002)); c=tint(c,.7*ss(.40,.46,a)*ss(.52,.47,a),(.01,.005,.004))
    mk('Eye_'+n,q*R*1.0+HC+mir(EY,s),Fs[:,::-1],'eye','01_Body',col=c)
def onhead(p,off=.0004):
    l,nm,_,_=HB.find_nearest(Vector(p)); n=(Vector(p)-l); return A(l)+A(nm)*off,A(nm)
def strands(name,roots,dirs,L,r,sag,m='hair',k=5,group='01_Body',jit=.12):
    N=len(roots); t=np.linspace(0,1,k)[None,:,None]; d=A(dirs)+rng.normal(0,jit,(N,3)); d/=np.linalg.norm(d,axis=1)[:,None]; L=np.broadcast_to(L,N)*rng.uniform(.75,1.1,N)
    return tubes(name,A(roots)[:,None]+d[:,None]*L[:,None,None]*t+A(sag)[None,None]*t**2*L[:,None,None],r,r*.12,m,group)
ro,di=[],[]
for s in(1,-1):
    for _ in range(330):
        u=rng.random(); p=HC+A([s*(.0125+.036*u),-.10,.0245+.0095*math.sin(u*2.3)+rng.uniform(-.0028,.0028)*(1.1-u*.7)]); q,n=onhead(p); ro.append(q); di.append(A([s*1,.25,.32-.75*u])+n*.28)
strands('Eyebrows',ro,di,.0085,.00026,(0,0,-.1))
ro,di,L=[],[],[]
for s in(1,-1):
    for _ in range(230):
        u=rng.random()**.8; p=HC+A([s*(.0045+.0205*u),-.11,-.0545-.0045*u+rng.uniform(-.0014,.0014)]); q,n=onhead(p); ro.append(q); di.append(A([s*1.0,.22,-.22-.35*u])+n*.10); L.append(.009+.020*u**2)
strands('Moustache',ro,di,A(L),.00028,(0,.15,-.75),k=7,jit=.06)
ro,di,L=[],[],[]
for _ in range(330):
    p=HC+A([rng.normal(0,.0075),-.10,-.099+rng.uniform(-.010,.006)]); q,n=onhead(p); ro.append(q); di.append(A([-q[0]*16,-.22,-1])+n*.10); L.append(.058*math.exp(-(q[0]/.008)**2)+.012)
strands('Goatee',ro,di,A(L),.0003,(0,.12,-.15),k=6,jit=.07)
# back hair shell + queue (three-strand plait)
sel=(V[:,1]>.030)&(V[:,2]>-.062); fk=F[sel[F].all(1)]; idx=np.unique(fk); re=-np.ones(len(V),int); re[idx]=np.arange(len(idx))
mk('BackHair',(V[idx]-A([0,.02,.03]))*1.022+A([0,.02,.03])+HC,re[fk],'hair','01_Body')
ql=smooth_line([(0,.090,1.560),(0,.112,1.50),(0,.150,1.44),(0,.178,1.34),(0,.176,1.2),(0,.176,1.06),(0,.210,.86)],150); tq=np.linspace(0,1,150); wq=.0125*(1-.5*tq)
tubes('Queue',[ql+np.stack([wq*np.sin(2*np.pi*(tq*15+k/3)),.45*wq*np.sin(4*np.pi*(tq*15+k/3)),0*tq],1) for k in range(3)],.0098,.0048,'hair','01_Body',10)
tubes('QueueTassel',[smooth_line([ql[-1],ql[-1]+[a*.4,.006,-.05],ql[-1]+[a,.012,-.12]],5) for a in np.linspace(-.012,.012,26)],.0022,.0014,'floss','01_Body',5)
print('head',len(F),round(time.time()-T0,1))
# ================= HANDS (left built, right mirrored) =================
lo,hi,dx=(-.03,-.075,-.045),(.205,.060,.045),.0014; P=space(lo,hi,dx); X,Y,Z=P   # x=finger dir, -y=thumb side, -z=palm
D=smin(cap(P,(-.03,0,0),(.02,0,0),.0235,.0245),ell(P,(.052,0,.001),(.050,.0400,.0145)),.022)
for i,(yy,l) in enumerate(((-.0290,.071),(-.0098,.079),(.0095,.074),(.0275,.058))):
    c=[0,.12,.38,.66]; p=A([.088-.005*abs(i-1),yy,.001]); r=.0084-.0007*(i==3)
    D=smin(D,cap(P,p-[.03,yy*.0,0],p,.0080,r+.0006),.008)
    for k,f in enumerate((.45,.30,.25)): q=p+l*f*A([math.cos(c[k+1]),(yy*.6+.004)*.9,-math.sin(c[k+1])]); D=smin(D,cap(P,p,q,r-.0006*k,r-.0006*(k+1)),.0035); p=q
D=smin(D,cap(P,(.022,-.020,-.005),(.058,-.049,-.012),.0135,.0105),.012); D=smin(D,cap(P,(.058,-.049,-.012),(.098,-.056,-.017),.0100,.0078),.004)
V,F=surf(D,lo,dx,2)
C=np.tile(A([.50,.268,.158]),(len(V),1)); C=tint(C,.35*ss(.12,.16,V[:,0]),(.55,.22,.14)); C*=(1+rng.normal(0,.02,len(V)))[:,None]
def handmap(q,s):                                    # palm faces the thigh
    return mir(WR+.018*AD+q[...,:1]*AD+q[...,1:2]*A([0,1,0])+q[...,2:3]*AN,s) if s>0 else (WR+.018*AD+q[...,:1]*AD+q[...,1:2]*A([0,1,0])+q[...,2:3]*AN)*[-1,1,1]
mk('Hand_L',handmap(V,1),F[:,::-1] if np.linalg.det(np.stack([AD,[0,1,0],AN]))<0 else F,'skin','01_Body',col=C)
mk('Hand_R',handmap(V,-1),F if np.linalg.det(np.stack([AD,[0,1,0],AN]))<0 else F[:,::-1],'skin','01_Body',col=C)
# ================= JACKET =================
lo,hi,dx=(-.62,-.24,1.03),(.62,.26,1.50),.0052; P=space(lo,hi,dx); X,Y,Z=P; Q=[np.abs(X),Y,Z]
zk=[1.02,1.12,1.25,1.35,1.42,1.465,1.5]; ha=np.interp(Z,zk,[.176,.168,.188,.186,.140,.072,.060]); hb=np.interp(Z,zk,[.138,.130,.142,.128,.098,.072,.060])
D=(np.sqrt((X/ha)**2+((Y-.012)/hb)**2)-1)*np.minimum(ha,hb)
t=sum((Q[i]-SH[i])*AD[i] for i in range(3)); q=sum((Q[i]-SH[i])*AN[i] for i in range(3)); END=SH+.40*AD
D=smin(D,cap(Q,SH-.02*AD-A([.004,0,.018]),END,.070,.078),.045); D=np.maximum(D,t-.392)
an=np.arctan2(q,Y); sv=ss(.02,.12,t)
D+=.0042*np.sin(t*62+1.7*np.sin(an*2+1)+an)*np.exp(-((t-.27)/.085)**2)*sv+.0030*np.sin(t*41+an*3+2)*sv
D+=.0032*np.sin(Q[0]*70+Z*48+1.2*np.sin(Z*20))*np.exp(-((Q[0]-.15)/.05)**2-((Z-1.2)/.08)**2)+.0022*np.sin(X*38+Y*9+.8*np.sin(Z*17))*ss(1.28,1.08,Z)
D=np.maximum(np.maximum(D,1.045-Z),Z-1.438); JV,JF=surf(D,lo,dx,3)
mk('Robe_Upper',JV,JF,'yellow','02_Garments',uv=np.stack([JV[:,0]*5+JV[:,1]*2,JV[:,2]*5],1)); JB=BVHTree.FromPolygons([tuple(v) for v in JV],[tuple(f) for f in JF.tolist()])
def armring(t0,r,s,n=48,sq=1.0):
    a=np.linspace(0,2*np.pi,n,endpoint=False); return (SH+t0*AD+r*(np.cos(a)[:,None]*AN+np.sin(a)[:,None]*A([0,-sq,0])))*[s,1,1]
for s,n in((1,'L'),(-1,'R')):
    fl=s<0
    loft('SleeveBand_'+n,A([armring(t0,r,s) for t0,r in((.365,.0740),(.366,.0850),(.372,.0865),(.392,.0850),(.398,.0835),(.400,.060))]),'trim','02_Garments',(2,1),flip=fl)
    tt=np.linspace(.385,.548,66); loft('SleeveRibbed_'+n,A([armring(u,.0640-.0170*(i/65)+.0016*math.sin(i*2*math.pi/5),s) for i,u in enumerate(tt)]),'blue','02_Garments',(3,3),flip=fl)
    a=np.linspace(0,2*np.pi,48,endpoint=False); lob=.022+.070*np.clip(np.cos(a),0,1)**1.3; Rg=[]     # horse-hoof cuff, long over the back of the hand
    for u in np.linspace(0,1,22): Rg.append((SH+(.512+(.022+lob)*u)[:,None]*AD+(.050+.016*u**1.6)*(np.cos(a)[:,None]*AN+np.sin(a)[:,None]*A([0,-1.,0])))*[s,1,1])
    o=loft('HorseHoofCuff_'+n,A(Rg),'cuff','02_Garments',(1,1),flip=fl); md=o.modifiers.new('Thickness','SOLIDIFY'); md.thickness=.003
# ================= SKIRT, WAIST =================
n=396; a=np.linspace(0,2*np.pi,n,endpoint=False)+np.pi/2; Rg=[]    # seam at the back
for u in np.linspace(0,1,60):
    zz=1.052-.962*u; rx=.172+.150*u**.85+.022*u**3; ry=.136+.150*u**.85+.022*u**3; w=np.sin(36*a+.5*np.sin(3*a)); pl=(np.sign(w)*np.abs(w)**.7)*(.0020+.0085*u**.8)+.010*u*np.sin(5*a+.6)
    Rg.append(np.stack([(rx+pl)*np.cos(a),.012+(ry+pl)*np.sin(a),np.full(n,zz)+.006*u*np.sin(5*a+1)],1))
Rg=A(Rg); inner=Rg[::-1][:14]*1.0; c0=A([0,.012,0]); inn=(inner-c0)*[.975,.975,1]+c0; inn[0,:,2]+=.002
o=loft('Skirt_Pleated',Rg[:,::-1],'skirt','02_Garments'); loft('Skirt_Lining',inn[:,::-1],'blue','02_Garments',(8,2),flip=False)
def ring(z,a_,b_,n=128): t=np.linspace(0,2*np.pi,n,endpoint=False)-np.pi/2+np.pi; return np.stack([-a_*np.cos(t),.012+b_*np.sin(t),np.full(n,z)],1)
loft('Waistband_Dragons',A([ring(z,a_,b_) for z,a_,b_ in((1.112,.166,.128),(1.112,.176,.138),(1.105,.1785,.1405),(1.075,.180,.142),(1.045,.181,.143),(1.038,.179,.141),(1.038,.166,.13))]),'waist','02_Garments')
loft('CourtBelt',A([ring(z,a_,b_) for z,a_,b_ in((1.137,.166,.128),(1.137,.1755,.1375),(1.134,.1775,.1395),(1.110,.1785,.1405),(1.107,.1765,.1385),(1.107,.166,.128))]),'belt','03_Regalia')
gd,rb,pr=[],[],[]
for th in(-90,0,90,180):                              # four round gold plaques
    c,s=math.cos(math.radians(th)),math.sin(math.radians(th)); p=A([.1795*c,.012+.1415*s,1.122]); nn=A([c/.1795,s/.1415,0]); nn/=np.linalg.norm(nn); tn=A([-nn[1],nn[0],0]); up=A([0,0,1.])
    aa=np.linspace(0,2*np.pi,32,endpoint=False); disk=[p+nn*h+r*(np.cos(aa)[:,None]*tn+np.sin(aa)[:,None]*up) for r,h in((.0225,-.004),(.0225,.003),(.0205,.0052),(.0165,.0040),(.0085,.0050),(.0001,.0055))]
    loft(f'BeltPlaque_{th%360}',A(disk),'gold','03_Regalia'); rb.append(p+nn*.006); pr+=[p+nn*.0055+.0135*(math.cos(k*math.pi/4)*tn+math.sin(k*math.pi/4)*up) for k in range(8)]
balls('BeltRubies',rb,.0062,'ruby','03_Regalia'); balls('BeltPearls',pr,.0026,'pearl','03_Regalia',10,7)
def ribbon(name,P,w,wd,m,group,th=.0016):
    P=smooth_line(P,24); wd=A(wd,float); w=np.interp(np.linspace(0,1,24),np.linspace(0,1,len(np.atleast_1d(w))),np.atleast_1d(w)); u=np.linspace(-1,1,5)
    G=P[:,None]+u[None,:,None]*w[:,None,None]*wd; uv=np.stack(np.meshgrid(np.linspace(0,.3,5),np.linspace(0,3,24)),-1).reshape(-1,2)
    o=mk(name,G.reshape(-1,3),grid_faces(24,5),m,group,uv); md=o.modifiers.new('Thickness','SOLIDIFY'); md.thickness=th; md.offset=0; return o
for s,nme in((1,'L'),(-1,'R')):                       # streamers, purse, knife sheath
    ribbon('Streamer_A_'+nme,[(s*.150,-.082,1.108),(s*.172,-.105,1.05),(s*.192,-.120,.90),(s*.214,-.136,.72)],[.004,.010,.013,.015],(.62*1,s*.78,0),'ltblue','03_Regalia')
    ribbon('Streamer_B_'+nme,[(s*.166,-.055,1.108),(s*.190,-.070,1.05),(s*.214,-.078,.90),(s*.238,-.088,.74)],[.004,.010,.013,.015],(.40,s*.92,0),'ltblue','03_Regalia')
tubes('Purse_Cords',[smooth_line([(s*.124,-.105,1.108),(s*.138,-.128,1.06),(s*.147,-.142,1.00)],6) for s in(1,-1)],.0016,.0016,'gold','03_Regalia',6)
balls('Purses',[(s*.151,-.153,.962) for s in(1,-1)],.030,'blue','03_Regalia',28,18,(.95,.45,1.15)); balls('Purse_Beads',[(s*.147,-.144,1.000) for s in(1,-1)],.0065,'coral','03_Regalia')
tubes('Purse_Tassels',[smooth_line([(s*.151+a,-.156,.930),(s*.154+a*1.4,-.162,.895),(s*.156+a*1.7,-.168,.860)],4) for s in(1,-1) for a in np.linspace(-.007,.007,9)],.0016,.0010,'floss','03_Regalia',5)
# ================= PROJECTED EMBROIDERY / TRIMS =================
def hit(o,d): h=JB.ray_cast(Vector(o),Vector(d),.6); return (A(h[0]),A(h[1])) if h[0] else (None,None)
def decal(name,c,d,up,r,m,N=30):
    d=A(d,float); d/=np.linalg.norm(d); u=np.cross(d,up); u/=np.linalg.norm(u); v=np.cross(u,d); g=np.linspace(-1,1,N); V=[];uv=[]; last=A(c)
    for b in g:
        for a_ in g:
            k=max(1,math.hypot(a_,b)); a2,b2=a_/k,b/k; h,nm=hit(A(c)-d*.25+u*a2*r+v*b2*r,d)
            if h is None or np.linalg.norm(h-A(c))>r*1.45: w_=JB.find_nearest(Vector(A(c)+u*a2*r*.93+v*b2*r*.93+d*r*.35)); h,nm=A(w_[0]),A(w_[1])
            V.append(h+nm*.0024); uv.append((a2*.497+.5,b2*.497+.5))
    F=grid_faces(N,N); return mk(name,V,F,m,'02_Garments',uv)
decal('Dragon_Chest',(0,-.13,1.235),(0,1,0),(0,0,1),.092,'roundel'); decal('Dragon_Back',(0,.15,1.245),(0,-1,0),(0,0,1),.100,'roundel')
for s,nme in((1,'L'),(-1,'R')): decal('Dragon_Sleeve_'+nme,mir(SH+.215*AD+.07*AN,s),mir(-AN*.9+A([0,.45,0]),s),mir(-AD,s),.056,'roundel')
def surfband(name,path,w,off=.0025,d=(0,1,0)):
    P=smooth_line(path,48); T=np.gradient(P,axis=0); V=[];uv=[]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    for i,p in enumerate(P):
        sd=np.cross(T[i],d); sd/=np.linalg.norm(sd)
        for j,e in enumerate((-1,-.5,0,.5,1)):
            q=p+sd*w*e; h,nm=hit(q-A(d)*.3,d); h=q if h is None else h+nm*off; V.append(h); uv.append((L[i]*3.2,(e+1)/2))
    o=mk(name,V,grid_faces(48,5),'trim','02_Garments',uv); return o
surfband('Trim_Closure',[(-.012,-.1,1.425),(-.050,-.1,1.375),(-.105,-.1,1.325),(-.140,-.1,1.255),(-.148,-.1,1.15)],.0115)
# collar cape (piling)
nt,nr=144,22; th=np.linspace(0,2*np.pi,nt,endpoint=False)+np.pi/2; deg=np.abs((np.degrees(th)-90+180)%360-180)   # 0 back, 180 front
ro_=np.interp(deg,[0,35,62,80,92,108,130,155,180],[.200,.205,.240,.300,.318,.262,.215,.190,.178]); drop=np.interp(deg,[0,45,85,120,180],[.105,.085,.030,.070,.135])
Rg=[]
for u in np.linspace(0,1,nr):
    row=[]
    for k in range(nt):
        r=.068+(ro_[k]-.068)*u; x,y=r*math.cos(th[k]),.014+r*math.sin(th[k])*.96; z=1.452-drop[k]*(.75*u+.25*u*u)
        h=JB.ray_cast(Vector((x,y,1.7)),Vector((0,0,-1)),.6)
        if h[0]: z=max(z,h[0].z+.011)
        row.append((x,y,z))
    Rg.append(row)
Rg=A(Rg)
for _ in range(14):
    zz=Rg[...,2]; av=(np.roll(zz,1,1)+np.roll(zz,-1,1)+np.vstack([zz[:1],zz[:-1]])+np.vstack([zz[1:],2*zz[-1:]-zz[-2:-1]]))/4; zz[1:]=np.maximum(zz[1:]*.4+av[1:]*.6,zz[1:]-.0004)
Rc=np.concatenate([Rg,Rg[:,:1]],1); uv=np.stack([.5+Rc[...,0]/.66,.5+(Rc[...,1]-.014)/.44],-1).reshape(-1,2)
o=loft('Piling_Collar',Rg,'piling','02_Garments',uv=uv,flip=True); PB=BVHTree.FromPolygons([tuple(v) for v in Rc.reshape(-1,3)],[tuple(f) for f in grid_faces(nr,nt+1).tolist()])
md=o.modifiers.new('Thickness','SOLIDIFY'); md.thickness=.003; md.offset=0
ed=Rg[-1]; ei=Rg[-3]; b=[]
nrm=np.cross(np.roll(ed,-1,0)-np.roll(ed,1,0),ed-ei); nrm/=np.linalg.norm(nrm,axis=1)[:,None]; nrm*=np.sign(nrm[:,2:]+1e-9)
dirn=(ei-ed)/np.linalg.norm(ei-ed,axis=1)[:,None]
loft('Piling_Trim',A([ed-dirn*.004-nrm*.004,ed-dirn*.006,ed-dirn*.003+nrm*.0042,ed+dirn*.012+nrm*.0045,ed+dirn*.017+nrm*.0025]),'trim','02_Garments',(9,1),flip=True)
loft('NeckBand',A([np.stack([r*np.cos(th),.016+r*np.sin(th),np.full(nt,z)-.010*(deg/180)],1) for r,z in((.070,1.440),(.0705,1.452),(.0675,1.478),(.0655,1.480),(.0635,1.474))]),'trim','02_Garments',(3,1),flip=True)
print('garments',round(time.time()-T0,1))
# ================= COURT NECKLACE =================
def drape(x,y,z,front=True):                          # lie on cape/robe
    d=Vector((0,1 if front else -1,0)); o=Vector((x,-.45 if front else .45,z)); best=None
    for B in(PB,JB):
        h=B.ray_cast(o,d,.44)
        if h[0] and (best is None or (h[0].y<best if front else h[0].y>best)): best=h[0].y
    return best
half=[(0,.086,1.470),(.052,.070,1.474),(.080,.020,1.468),(.088,-.040,1.448)]
low=[(.090,1.40),(.090,1.33),(.082,1.25),(.064,1.175),(.036,1.120),(0,1.100)]; pts=[A(p) for p in half]
for x,z in low: y=drape(x,0,z); pts.append(A([x,(y if y is not None else -.14)-.0085,z]))
hl=smooth_line(pts,400); full=np.vstack([hl,(hl[::-1]*[-1,1,1])[1:]]); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(full,axis=0),axis=1))]; N=112; pos=np.stack([np.interp((np.arange(N)+.5-.5)*s_[-1]/N,s_,full[:,i]) for i in range(3)],1)
def clear(p,r):
    p=A(p,float)
    for _ in range(12):
        for B in(PB,JB):
            l,nm,_i,_d=B.find_nearest(Vector(p)); nm=A(nm)
            if B is PB and nm@A([0,-.3 if p[1]<.02 else .3,1])<0: nm=-nm
            e=(p-A(l))@nm
            if e<r and np.linalg.norm(p-A(l))<.05: p=p+nm*(r-e)
    return p
pos=A([clear(p,.0085) for p in pos]); big=[0,28,56,84]; r=s_[-1]/N/2; sm=[i for i in range(N) if i not in big]; print('bead radius mm',round(r*1000,2),'length',round(s_[-1],3))
balls('Chaozhu_108',pos[sm],r*.97,'lapis','03_Regalia',14,9); balls('Chaozhu_Fotou',pos[big]+A([0,-.002,0])*(pos[big][:,1:2]<0),r*1.75,'coral','03_Regalia',20,12)
tail=[]
for sx,i0 in((1,30),(1,38),(-1,N-34)):
    p=pos[i0]
    for k in range(10):
        z=p[2]-.009*(k+1); x=p[0]+sx*.0012*k; y=drape(x,0,z); y=(p[1] if y is None else y-.006); tail.append((x,y if k else min(y,p[1]-.003),z))
tail=[clear(p,.0065) for p in tail]; balls('Chaozhu_Jinian',tail,.0043,'turq','03_Regalia',12,8); balls('Chaozhu_JinianDrops',[A(tail[i])-[0,0,.012] for i in(9,19,29)],.0062,'ruby','03_Regalia',14,10,(.8,.8,1.5))
bk=[]
for k in range(15): z=1.452-.0165*k; y=drape(.030,0,z,False); bk.append((.030,(y if y is not None else .15)+.006,z))
bk=[clear(p,.006) for p in bk]; tubes('Chaozhu_BackCord',[smooth_line(bk,20)],.003,.003,'belt','03_Regalia',8); balls('Chaozhu_BackPlaque',[bk[8]],.017,'turq','03_Regalia',24,14,(1,.35,1.3)); balls('Chaozhu_BackDrop',[A(bk[-1])-[0,0,.012]],.0085,'ruby','03_Regalia',16,12,(.8,.8,1.5))
# ================= WINTER COURT HAT =================
nt=96; a=np.linspace(0,2*np.pi,nt,endpoint=False); hy=.014
prof=[(.003,1.652),(.014,1.654),(.027,1.666),(.038,1.686),(.045,1.710),(.045,1.733),(.036,1.745),(.022,1.744),(.010,1.732)]
hr=lambda o,z:np.stack([(.0765+o)*np.cos(a),hy+(.0945+o)*np.sin(a),z+.006*np.sin(a)*-1*(z>1.70)+.002*np.sin(-a)],1)
B=A([hr(o,z) for o,z in prof]); loft('Hat_FurBrim_Base',B,'fur','04_Headwear',flip=False)
Bs=[];Bd=[]; cen=lambda th:np.stack([(.0765+.022)*np.cos(th),hy+(.0945+.022)*np.sin(th),np.full_like(th,1.705)],1)
N=11000; ti=rng.uniform(0,len(prof)-1.001,N); th=rng.uniform(0,2*np.pi,N); i0=ti.astype(int); f=(ti-i0)[:,None]; k0=th/(2*np.pi)*nt; j0=k0.astype(int)%nt; g_=(k0%1)[:,None]
rt=(B[i0,j0]*(1-g_)+B[i0,(j0+1)%nt]*g_)*(1-f)+(B[i0+1,j0]*(1-g_)+B[i0+1,(j0+1)%nt]*g_)*f; dr=rt-cen(th); dr/=np.linalg.norm(dr,axis=1)[:,None]; tg=np.stack([-np.sin(th),np.cos(th),0*th],1)
strands('Hat_Fur',rt,dr*.75+tg*.45+A([0,0,.35]),.0135,.00042,(0,0,-.15),'fur',4,'04_Headwear',.2)
cr=[(.0855,1.742),(.082,1.760),(.070,1.782),(.048,1.797),(.022,1.803),(.0005,1.804)]; loft('Hat_Crown',A([np.stack([r*np.cos(a),hy+r*1.18*np.sin(a),np.full(nt,z)],1) for r,z in cr]),'floss','04_Headwear')
N=2600; th=np.linspace(0,2*np.pi,N,endpoint=False)+rng.normal(0,.01,N); cp=A([(r+.002,z+.0025) for r,z in cr[::-1]]+[(.0905,1.748)]); cp=np.stack([np.interp(np.linspace(.05,1,9),np.linspace(0,1,len(cp)),cp[:,i]) for i in(0,1)],1)
j=rng.uniform(.6,1.9,N)[:,None]*.0022; rr=cp[None,:,0]+j*np.linspace(.3,1.6,9)[None]; zz=cp[None,:,1]+j*.8; tw=th[:,None]+rng.normal(0,.035,N)[:,None]*np.linspace(0,1,9)[None]
tubes('Hat_RedFloss',np.stack([rr*np.cos(tw),hy+rr*1.18*np.sin(tw),zz],-1),.00085,.0007,'floss','04_Headwear')
pe=[];dg=[];z=1.803; fin=[(.0001,z),(.024,z),(.024,z+.004),(.010,z+.007)]
for s in(1.,.80,.62):
    b=fin[-1][1]; fin+=[(.009*s,b+.004),(.0175*s,b+.010*s),(.019*s,b+.015*s),(.0125*s,b+.021*s),(.0065*s,b+.026*s),(.0085*s,b+.029*s),(.0055*s,b+.032*s)]
    for k in range(4):
        q=np.linspace(0,1,26); w=k*np.pi/2+q*2.4; rd=(.0195+.0055*np.sin(q*np.pi*2.0))*s; dg.append((np.stack([rd*np.cos(w),hy+rd*np.sin(w),b+(.004+.024*q+.003*np.sin(q*9))*s],1),s))
        pe.append((A([.0215*s*math.cos(k*np.pi/2+.4),hy+.0215*s*math.sin(k*np.pi/2+.4),b+.026*s]),.0036*s))
    pe.append((A([0,hy,b+.037*s]),.0078*s)); fin.append((.0045*s,b+.044*s))
top=fin[-1][1]; fin.append((.0001,top+.002)); b=np.linspace(0,2*np.pi,40,endpoint=False)
loft('Hat_Finial_Gold',A([np.stack([r*np.cos(b),hy+r*np.sin(b),np.full(40,zz)],1) for r,zz in fin]),'gold','04_Headwear')
tubes('Hat_Finial_Dragons',[d for d,_ in dg],.0026,.0009,'gold','04_Headwear',8); balls('Hat_Finial_DragonHeads',[d[0] for d,_ in dg],[.0042*s for _,s in dg],'gold','04_Headwear',12,8,(1,1,.8))
balls('Hat_Finial_Pearls',[p for p,_ in pe],[r for _,r in pe],'pearl','04_Headwear',16,11); balls('Hat_Finial_GreatPearl',[(0,hy,top+.0095)],.0105,'pearl','04_Headwear',28,18)
# ================= BOOTS =================
lo,hi,dx=(-.075,-.215,.026),(.075,.115,.42),.004; P=space(lo,hi,dx)
D=smin(cap(P,(0,.035,.06),(0,.030,.45),.050,.062),ell(P,(0,-.055,.045),(.046,.125,.048)),.05); D=smin(D,ell(P,(0,-.165,.062),(.030,.034,.024)),.03); D=np.maximum(D,.030-P[2]); V,F=surf(D,lo,dx,2)
a=np.linspace(0,2*np.pi,56,endpoint=False); so=np.stack([.046*np.cos(a)*(1-.10*np.sin(-a)),-.045+.142*np.sin(a),0*a],1)
for s,nme in((1,'L'),(-1,'R')):
    off=A([s*.088,0,0]); mk('Boot_'+nme,V+off,F,'boot','02_Garments'); loft('BootSole_'+nme,A([so*[k,k,1]+off+[0,0,z] for k,z in((.001,.0),(.94,.0),(.99,.004),(1.03,.030),(1.0,.034),(.5,.034))]),'sole','02_Garments',flip=True)
# ================= ARMATURE =================
ad=bpy.data.armatures.new('Rig'); rig=bpy.data.objects.new('Rig_QingEmperor',ad); coll('00_Rig').objects.link(rig); bpy.context.view_layer.objects.active=rig; bpy.ops.object.mode_set(mode='EDIT')
def bone(n,h,t,p=None,con=False):
    b=ad.edit_bones.new(n); b.head=h; b.tail=t; b.parent=ad.edit_bones[p] if p else None; b.use_connect=con
bone('root',(0,0,0),(0,.15,0)); bone('hips',(0,.012,1.0),(0,.012,1.10),'root'); bone('spine',(0,.012,1.10),(0,.012,1.24),'hips',True); bone('chest',(0,.012,1.24),(0,.02,1.44),'spine',True); bone('neck',(0,.02,1.44),(0,.018,1.53),'chest',True); bone('head',(0,.018,1.53),(0,.018,1.75),'neck',True)
for s,n in((1,'L'),(-1,'R')):
    m_=lambda p:mir(p,s); bone('clavicle.'+n,m_((.025,.012,1.42)),m_(SH),'chest'); bone('upperarm.'+n,m_(SH),m_(EL),'clavicle.'+n); bone('forearm.'+n,m_(EL),m_(WR),'upperarm.'+n,True); bone('hand.'+n,m_(WR),m_(WR+.10*AD),'forearm.'+n,True)
    bone('thigh.'+n,m_((.088,.012,.96)),m_((.088,.005,.50)),'hips'); bone('shin.'+n,m_((.088,.005,.50)),m_((.088,.03,.08)),'thigh.'+n,True); bone('foot.'+n,m_((.088,.03,.08)),m_((.088,-.15,.03)),'shin.'+n,True); bone('eye.'+n,m_(HC+EY),m_(HC+EY)+A([0,-.03,0]),'head')
    bone('fingers.'+n,m_(WR+.106*AD),m_(WR+.150*AD),'hand.'+n); bone('fingertips.'+n,m_(WR+.150*AD),m_(WR+.190*AD),'fingers.'+n,True)
for k in range(8): w=k*math.pi/4; c,s=math.cos(w),math.sin(w); bone(f'skirt.{k}',(.17*c,.012+.14*s,.98),(.33*c,.012+.29*s,.12),'hips')
for k,(i,j) in enumerate(((0,50),(50,100),(100,149))): bone(f'queue.{k}',ql[i],ql[j],f'queue.{k-1}' if k else 'head',k>0)
bpy.ops.object.mode_set(mode='OBJECT'); BN=[b.name for b in ad.bones]; BI={n:i for i,n in enumerate(BN)}
def co(o): v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); return v.reshape(-1,3).astype(float)
def setw(o,W):
    W=np.where(W<.01,0,W); W/=W.sum(1,keepdims=True)
    for i in np.nonzero(W.max(0)>0)[0]:
        g=o.vertex_groups.new(name=BN[i]); w=np.round(W[:,i],2)
        for val in np.unique(w[w>0]): g.add(np.nonzero(w==val)[0].tolist(),float(val),'REPLACE')
    m=o.modifiers.new('Armature','ARMATURE'); m.object=rig; o.parent=rig
    ix=o.modifiers.find('Armature'); o.modifiers.move(ix,0)
def rigid(o,b): W=np.zeros((len(o.data.vertices),len(BN))); W[:,BI[b]]=1; setw(o,W)
def bodyw(V):
    W=np.zeros((len(V),len(BN))); 
    for s,n in((1,'L'),(-1,'R')):
        p=V*[s,1,1]-SH; t=p@AD; q=p@AN; w=ss(-.01,.085,t)*ss(-.135,-.075,q)*(V[:,0]*s>.06); f=ss(.235,.335,t); h=ss(.53,.555,t)
        W[:,BI['upperarm.'+n]]=w*(1-f); W[:,BI['forearm.'+n]]=w*f
    r=1-W.sum(1); c=ss(1.16,1.28,V[:,2]); hp=1-ss(1.05,1.16,V[:,2]); W[:,BI['chest']]=r*c; W[:,BI['hips']]=r*(1-c)*hp; W[:,BI['spine']]=r*(1-c)*(1-hp); return W
JW=bodyw(JV)
for _ in range(10): JW=.5*JW+.5*nbmean(JW,JF)
done=set()
def do(name,fn): setw(OBJ[name],fn(co(OBJ[name]))); done.add(name)
do('Robe_Upper',lambda V:JW)
from mathutils.kdtree import KDTree
kd=KDTree(len(JV)); [kd.insert(v,i) for i,v in enumerate(JV)]; kd.balance()
near=lambda V:JW[[kd.find(v)[1] for v in V]]
for n_ in('Dragon_Chest','Dragon_Back','Dragon_Sleeve_L','Dragon_Sleeve_R','Trim_Closure'): do(n_,near)
for n in 'LR':
    s=1 if n=='L' else -1
    for o in('SleeveBand_','SleeveRibbed_','HorseHoofCuff_'): rigid(OBJ[o+n],'forearm.'+n); done.add(o+n)
    def hw(V):
        W=np.zeros((len(V),len(BN))); t=(V*[s,1,1]-WR)@AD; th_=ss(.0,-.010,V[:,1]+.0395)*0+(V[:,1]-.012<-.0405); h=ss(-.03,.01,t); f=ss(.088,.108,t)*(1-th_); g=ss(.138,.156,t)*(1-th_)
        W[:,BI['forearm.'+n]]=1-h; W[:,BI['hand.'+n]]=h*(1-f); W[:,BI['fingers.'+n]]=h*f*(1-g); W[:,BI['fingertips.'+n]]=h*f*g; return W
    do('Hand_'+n,hw); rigid(OBJ['Boot_'+n],'foot.'+n); rigid(OBJ['BootSole_'+n],'foot.'+n); rigid(OBJ['Eye_'+n],'eye.'+n); done|={'Boot_'+n,'BootSole_'+n,'Eye_'+n}
def skw(V):
    W=np.zeros((len(V),len(BN))); u=ss(.98,.35,V[:,2]); k=(np.arctan2((V[:,1]-.012)/.85,V[:,0])%(2*np.pi))/(np.pi/4); i=np.floor(k).astype(int); f=k-i; r=np.arange(len(V))
    W[:,BI['hips']]=1-u; Bk=A([BI[f'skirt.{q}'] for q in range(8)]); W[r,Bk[i%8]]+=u*(1-f); W[r,Bk[(i+1)%8]]+=u*f; return W
do('Skirt_Pleated',skw); do('Skirt_Lining',skw)
def headw(V): W=np.zeros((len(V),len(BN))); h=ss(1.49,1.55,V[:,2]+.25*(V[:,1]<0)*np.clip(-V[:,1],0,.1)); c=1-ss(1.42,1.47,V[:,2]); W[:,BI['head']]=h; W[:,BI['neck']]=(1-h)*(1-c); W[:,BI['chest']]=(1-h)*c; return W
do('Head',headw); do('BackHair',headw)
def qw(V):
    W=np.zeros((len(V),len(BN))); t=ss(1.38,1.28,V[:,2]); u=ss(1.12,1.02,V[:,2]); W[:,BI['queue.0']]=1-t; W[:,BI['queue.1']]=t*(1-u); W[:,BI['queue.2']]=t*u; return W
do('Queue',qw); do('QueueTassel',qw)
for nme,o in OBJ.items():
    if nme in done: continue
    rigid(o,'head' if nme.startswith(('Hat','Eyebrow','Moust','Goat')) else 'chest' if nme.startswith(('Piling','NeckBand','Chaozhu')) else 'hips')
# ---------- presentation pose ----------
bpy.context.view_layer.update()
def rot(b,axis,deg):
    pb=rig.pose.bones[b]; m=pb.matrix.copy(); h=m.translation.copy(); R_=Matrix.Rotation(math.radians(deg),4,axis); pb.matrix=Matrix.Translation(h)@R_@Matrix.Translation(-h)@m; bpy.context.view_layer.update()
for s,n in((1,'L'),(-1,'R')): rot('upperarm.'+n,'Y',s*24); rot('upperarm.'+n,'X',4); rot('forearm.'+n,'X',-34); rot('forearm.'+n,'Z',s*-16); rot('fingers.'+n,A([0,1.,0]) @ A(Matrix.Identity(3)) if False else 'X',-6)
rot('head','X',2)
rig['pose_note']='Presentation pose. Alt+R/Alt+G on all bones in Pose Mode returns to the A-pose.'; ad.display_type='STICK'; rig.show_in_front=True; rig.hide_render=True
# ================= STAGE =================
def look(o,t): o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
S=coll('99_Stage'); 
M['floor']=mat('Stage_Floor',(112,108,106),.85); aa=np.linspace(0,2*np.pi,96,endpoint=False); loft('Studio_Sweep',A([np.stack([r*np.cos(aa),r*np.sin(aa),np.full(96,z)],1) for r,z in((.01,0),(7,0),(8.2,.25),(9,1),(9.3,2.2),(9.4,9))]),'floor','99_Stage')
for nme,loc,e,sz,c in(('Key',(-2.2,-2.8,3.0),150,1.6,(1,.94,.86)),('Fill',(2.8,-2.4,1.7),55,2.2,(.86,.92,1)),('Rim',(1.6,2.8,2.9),130,1.0,(1,.9,.78)),('RimL',(-2.2,2.4,2.0),60,1.2,(.8,.88,1))):
    l=bpy.data.lights.new(nme,'AREA'); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new(nme,l); o.location=loc; S.objects.link(o); look(o,(0,0,1.1))
w=bpy.data.worlds.new('World'); SC.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.105,.115,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.0
views=dict(front=(0,-1),back=(0,1),left=(1,0),right=(-1,0),threequarter=(-.58,-.82))
for n_,(x,y) in views.items():
    c=bpy.data.cameras.new('Cam_'+n_); c.lens=85; o=bpy.data.objects.new('Cam_'+n_,c); o.location=(x*5.2,y*5.2,1.12 if n_!='threequarter' else 1.35); S.objects.link(o); look(o,(0,0,.975))
for n_,loc,t,L in(('face',(-.42,-1.25,1.66),(0,0,1.655),85),('faceside',(1.3,-.15,1.62),(0,0,1.655),85),('chest',(-.4,-1.7,1.35),(0,0,1.24),85),('hem',(-.3,-1.9,.6),(0,0,.40),80),('hand',(.95,-1.25,1.15),(.27,-.08,.99),100)):
    c=bpy.data.cameras.new('Cam_'+n_); c.lens=L; o=bpy.data.objects.new('Cam_'+n_,c); o.location=loc; S.objects.link(o); look(o,t)
for n_,loc,t,L in(('hat',(-.5,-1.2,1.95),(0,.014,1.80),120),):
    c=bpy.data.cameras.new('Cam_'+n_); c.lens=L; o=bpy.data.objects.new('Cam_'+n_,c); o.location=loc; S.objects.link(o); look(o,t)
SC.camera=bpy.data.objects['Cam_threequarter']; SC.render.engine='CYCLES'; SC.cycles.samples=96; SC.cycles.use_denoising=True; SC.view_settings.view_transform='AgX'; SC.view_settings.look='AgX - Medium High Contrast'; SC.render.resolution_x,SC.render.resolution_y=900,1350; SC.cycles.max_bounces=6
SC.unit_settings.system='METRIC'
for i in bpy.data.images: 
    if i.filepath: i.filepath=bpy.path.relpath(i.filepath,start=ROOT) if False else i.filepath
bpy.ops.wm.save_as_mainfile(filepath=ROOT+'/qing_emperor.blend'); bpy.ops.file.make_paths_relative(); bpy.ops.wm.save_mainfile()
print('BUILD_OK faces',sum(len(o.data.polygons) for o in OBJ.values()),'objects',len(OBJ),round(time.time()-T0,1),'s')
