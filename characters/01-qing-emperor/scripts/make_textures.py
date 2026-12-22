"""Original embroidery textures for the Qing emperor (no third-party images).
Each design gives <name>_col.png (colour, alpha where a decal) and <name>_gold.png (gold-thread/height mask).
Run: .venv/Scripts/python.exe characters/01-qing-emperor/scripts/make_textures.py"""
import math, random, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','textures'); os.makedirs(OUT,exist_ok=True)
YEL=(226,160,22); BLUE=(20,30,74); GOLD=(222,170,62); GOLDL=(250,214,120); GOLDD=(120,72,14); LINE=(66,34,10)
RED=(178,38,28); CORAL=(214,96,74); WHITE=(240,234,216); GREEN=(56,122,92); LBLUE=(96,150,190); MBLUE=(42,78,140); PURP=(98,52,104)

class Cv:
    """Paired colour + gold-mask canvas."""
    def __init__(s,w,h,bg=None):
        s.w,s.h=w,h
        s.c=Image.new('RGBA',(w,h),(*bg,255) if bg else (0,0,0,0)); s.g=Image.new('L',(w,h),0)
        s.dc=ImageDraw.Draw(s.c); s.dg=ImageDraw.Draw(s.g)
    def poly(s,p,f,gold=0,line=None,lw=2):
        p=[tuple(map(float,q)) for q in p]
        s.dc.polygon(p,fill=(*f,255)); s.dg.polygon(p,fill=gold)
        if line: s.dc.line(p+[p[0]],fill=(*line,255),width=lw,joint='curve')
    def circ(s,x,y,r,f,gold=0,line=None,lw=2):
        b=(x-r,y-r,x+r,y+r); s.dc.ellipse(b,fill=(*f,255),outline=(*line,255) if line else None,width=lw); s.dg.ellipse(b,fill=gold)
    def line(s,p,f,w,gold=0):
        p=[tuple(map(float,q)) for q in p]; w=max(1,int(w))
        s.dc.line(p,fill=(*f,255),width=w,joint='curve'); s.dg.line(p,fill=gold,width=w,joint='curve')
        for q in (p[0],p[-1]):
            r=w/2; s.dc.ellipse((q[0]-r,q[1]-r,q[0]+r,q[1]+r),fill=(*f,255)); s.dg.ellipse((q[0]-r,q[1]-r,q[0]+r,q[1]+r),fill=gold)
    def paste(s,o,x,y,size=None,flip=False,rot=0):
        c,g=o.c,o.g
        if flip: c=c.transpose(0); g=g.transpose(0)
        if rot: c=c.rotate(rot,Image.BICUBIC,expand=True); g=g.rotate(rot,Image.BICUBIC,expand=True)
        if size: c=c.resize(size,Image.LANCZOS); g=g.resize(size,Image.LANCZOS)
        x=int(x-c.width/2); y=int(y-c.height/2)
        s.c.alpha_composite(c,(max(x,0),max(y,0)),(max(-x,0),max(-y,0))) if x<s.w and y<s.h else None
        s.g.paste(g,(x,y),c.getchannel('A'))
    def save(s,name,size):
        a=np.asarray(s.c.resize(size,Image.LANCZOS)).astype(float)
        n=np.random.default_rng(1).normal(0,5,a.shape[:2]); a[...,:3]+=n[...,None]
        Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA').save(f'{OUT}/{name}_col.png')
        s.g.resize(size,Image.LANCZOS).save(f'{OUT}/{name}_gold.png')

def spline(P,n=30):
    P=[np.array(p,float) for p in P]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for k in range(n):
            t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-2]])
def normals(p):
    d=np.gradient(p,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; return np.stack([-d[:,1],d[:,0]],1)

def cloud(cv,x,y,s,col,flip=1):
    """ruyi-head cloud with trailing tail"""
    d=tuple(int(c*.55) for c in col); l=tuple(int(c+(255-c)*.5) for c in col)
    cv.line(spline([(x,y+s*.3),(x+flip*s*.9,y+s*.55),(x+flip*s*1.7,y+s*.25),(x+flip*s*2.4,y+s*.5)],8),d,s*.42)
    cv.line(spline([(x,y+s*.3),(x+flip*s*.9,y+s*.55),(x+flip*s*1.7,y+s*.25),(x+flip*s*2.4,y+s*.5)],8),col,s*.26)
    for ox,oy,r in((-.55,.15,.5),(.55,.15,.5),(0,-.3,.6)):
        cv.circ(x+ox*s,y+oy*s,r*s,d); cv.circ(x+ox*s,y+oy*s,r*s*.84,col); cv.circ(x+ox*s,y+oy*s,r*s*.55,l); cv.circ(x+ox*s,y+oy*s,r*s*.3,col)
def flame(cv,x,y,s,ang,col=RED):
    c,sn=math.cos(ang),math.sin(ang)
    f=lambda u,v:(x+(u*c-v*sn)*s,y+(u*sn+v*c)*s)
    cv.poly([f(*q) for q in((0,-.3),(.5,-.42),(1.2,-.1),(1.9,-.35),(1.35,.12),(.9,.1),(1.3,.4),(.5,.34),(0,.3))],col,0,GOLDL,max(1,int(s*.09)))
def leg(cv,base,knee,foot,w,gd=230):
    p=spline([base,knee,foot],12); n=normals(p)
    ws=np.linspace(w,w*.42,len(p))[:,None]
    cv.poly(np.vstack([p+n*ws,(p-n*ws)[::-1]]),GOLD,gd,LINE,3)
    for i in range(3,len(p)-2,4): cv.line([p[i]-n[i]*ws[i]*.7,p[i]+n[i]*ws[i]*.7],GOLDD,2,120)
    flame(cv,*p[len(p)//2],w*1.1,math.atan2(*(p[len(p)//2]-p[0])[::-1])+2.5,GREEN)
    d=p[-1]-p[-6]; a=math.atan2(d[1],d[0]); cv.circ(*p[-1],w*.62,GOLD,gd,LINE,3)
    for k in range(5):                       # five claws: imperial long
        b=a+(k-2)*.62; q=p[-1]; e1=q+np.array([math.cos(b),math.sin(b)])*w*1.15; e2=e1+np.array([math.cos(b+.55),math.sin(b+.55)])*w*.75
        cv.line([q,e1],LINE,w*.46); cv.line([q,e1],GOLD,w*.32,gd); cv.line([e1,e2],LINE,w*.3); cv.line([e1,e2],WHITE,w*.17)
def body(cv,p,W):
    n=normals(p); t=np.linspace(0,1,len(p)); w=(W*np.clip(np.minimum(1.0,.62+t*3),0,1)*np.clip((1-t)*2.6,.12,1))[:,None]
    for i in range(4,len(p)-3,5):            # dorsal fins
        a=p[i]+n[i]*w[i]; tdir=(p[i+3]-p[i-3]); tdir/=np.linalg.norm(tdir)+1e-9
        cv.poly([a-tdir*w[i]*.45,a+n[i]*w[i]*.6+tdir*w[i]*.5,a+tdir*w[i]*.45],GREEN if i%2 else LBLUE,0,GOLDL,2)
    cv.poly(np.vstack([p+n*w,(p-n*w)[::-1]]),GOLD,200,LINE,4)
    step=max(1,int(W*.36/np.linalg.norm(p[1]-p[0]).clip(.1)))
    for r,i in enumerate(range(len(p)-3,2,-step)):       # overlapping scales, tail to head
        d=p[max(i-2,0)]-p[i+2]; a=math.atan2(-d[1],-d[0])
        for k in np.linspace(-.35,.82,5)+(.14 if r%2 else 0):
            q=p[i]+n[i]*w[i]*min(k,.86); s=w[i,0]*.25
            b=(q[0]-s,q[1]-s,q[0]+s,q[1]+s); cv.dc.pieslice(b,math.degrees(a)-95,math.degrees(a)+95,fill=(*(GOLDL if r%2 else GOLD),255),outline=(*GOLDD,255),width=2)
            cv.dg.pieslice(b,math.degrees(a)-95,math.degrees(a)+95,fill=255,outline=90,width=2)
        q=p[i]-n[i]*w[i]*.62; cv.line([q-n[i]*w[i]*.3,q+n[i]*w[i]*.24],WHITE,max(2,W*.1)); cv.line([q-n[i]*w[i]*.3+1.5,q+n[i]*w[i]*.24+1.5],CORAL,2)
def tail(cv,p,W):
    a=math.atan2(*(p[-1]-p[-5])[::-1])
    for k in(-.7,-.35,0,.35,.7): flame(cv,*p[-1],W*.85,a+k,RED if abs(k)<.5 else GREEN)
def head_front(cv,x,y,s):
    P=lambda q:[(x+a*s,y+b*s) for a,b in q]; M=lambda q:[(-a,b) for a,b in q]
    for k in range(15):                       # mane
        a=math.pi*(-.08+1.16*k/14); flame(cv,x+math.cos(a)*s*.62,y-math.sin(a)*s*.35+s*.05,s*.42,-a,GREEN if k%2 else MBLUE)
    for f in((lambda q:q),M):
        h=spline(P(f([(.22,-.5),(.42,-.95),(.34,-1.3),(.62,-1.62)])),8); cv.line(h,LINE,s*.2); cv.line(h,WHITE,s*.13)
        h=spline(P(f([(.4,-1.0),(.68,-1.08),(.84,-1.3)])),8); cv.line(h,LINE,s*.15); cv.line(h,WHITE,s*.09)
        cv.poly(P(f([(.55,-.25),(1.05,-.52),(.98,-.12),(.62,.08)])),GOLD,220,LINE,3)
    cv.poly(spline(P([(0,-.72),(.4,-.64),(.68,-.3),(.62,.1),(.5,.36),(.56,.62),(.3,.86),(0,.92),(-.3,.86),(-.56,.62),(-.5,.36),(-.62,.1),(-.68,-.3),(-.4,-.64),(0,-.72)]),6),GOLD,225,LINE,4)
    cv.poly(spline(P([(-.4,.62),(0,.52),(.4,.62),(.26,.82),(0,.86),(-.26,.82),(-.4,.62)]),6),RED,0,LINE,3)
    for k in(-.3,-.16,0,.16,.3): cv.poly(P([(k-.055,.58),(k+.055,.58),(k,.72)]),WHITE,0)
    for f in(1,-1):
        cv.circ(x+f*.3*s,y-.12*s,.2*s,WHITE,0,LINE,3); cv.circ(x+f*.27*s,y-.09*s,.1*s,(18,14,12))
        cv.circ(x+f*.24*s,y-.13*s,.035*s,WHITE); e=spline(P([(f*.06,-.3),(f*.3,-.44),(f*.62,-.3)]),8); cv.line(e,GREEN,s*.12); cv.line(e,GOLDL,s*.03,255)
        cv.circ(x+f*.2*s,y+.34*s,.17*s,GOLDL,255,LINE,3); cv.circ(x+f*.22*s,y+.38*s,.055*s,LINE)
        w=spline(P([(f*.34,.44),(f*.9,.3),(f*1.15,.7),(f*1.5,.55)]),10); cv.line(w,LINE,s*.09); cv.line(w,GOLDL,s*.05,255)
        for k in range(4): flame(cv,x+f*(.12+.13*k)*s,y+.86*s,s*.26,math.pi/2-f*(.1+.22*k),WHITE)
    cv.poly(spline(P([(0,-.22),(.12,.05),(.2,.3),(0,.44),(-.2,.3),(-.12,.05),(0,-.22)]),6),GOLDL,255,GOLDD,3)
    cv.circ(x,y-.48*s,.09*s,CORAL,0,GOLDD,2)
def head_side(cv,x,y,s,ang):
    c,sn=math.cos(ang),math.sin(ang); P=lambda q:[(x+(a*c-b*sn)*s,y+(a*sn+b*c)*s) for a,b in q]
    for k in range(8): q=P([(-.35-.02*k,-.55+.17*k)])[0]; flame(cv,*q,s*.5,ang+math.pi+.5-.13*k,GREEN if k%2 else MBLUE)
    for o in(0,.22): h=spline(P([(-.1-o,-.45),(-.55-o,-.78),(-.95-o,-.72),(-1.25-o,-.98)]),8); cv.line(h,LINE,s*.18); cv.line(h,WHITE,s*.11)
    cv.poly(spline(P([(-.4,.3),(.1,.42),(.65,.62),(.98,.55),(.7,.86),(.1,.82),(-.4,.6),(-.4,.3)]),6),GOLD,215,LINE,3)
    cv.poly(P([(-.05,.3),(1.0,.28),(.95,.56),(.1,.5)]),RED)
    cv.poly(spline(P([(-.5,.35),(-.5,-.3),(-.1,-.58),(.35,-.42),(.7,-.16),(1.0,-.3),(1.28,-.04),(1.2,.3),(.6,.26),(.1,.4),(-.5,.35)]),6),GOLD,230,LINE,4)
    for k in(.35,.55,.75,.95): cv.poly(P([(k,.26),(k+.12,.26),(k+.06,.42)]),WHITE)
    q=P([(.08,-.16)])[0]; cv.circ(*q,s*.2,WHITE,0,LINE,3); q=P([(.13,-.14)])[0]; cv.circ(*q,s*.1,(18,14,12))
    cv.line(spline(P([(-.18,-.34),(.1,-.46),(.36,-.26)]),8),GREEN,s*.11); q=P([(1.05,-.08)])[0]; cv.circ(*q,s*.13,GOLDL,255,LINE,3)
    w=spline(P([(1.1,.1),(1.5,-.15),(1.55,-.6),(1.95,-.7)]),10); cv.line(w,LINE,s*.09); cv.line(w,GOLDL,s*.05,255)
    for k in range(4): flame(cv,*P([(-.2+.22*k,.78)])[0],s*.3,ang+math.pi/2+.35,WHITE)
def pearl(cv,x,y,s):
    for k in range(7): flame(cv,x,y,s*1.15,-math.pi/2+(k-3)*.62,RED if k%2 else CORAL)
    cv.circ(x,y,s,WHITE,0,LINE,3); cv.circ(x,y,s*.68,LBLUE); cv.circ(x-.15*s,y-.15*s,s*.38,WHITE)

def roundel(S=2048,ring=True):
    random.seed(3); cv=Cv(S,S); c=S/2; R=S*.485
    if ring: cv.circ(c,c,R,GOLD,235); cv.circ(c,c,R*.972,BLUE)
    for i in range(46):
        a=i*2.4; r=R*.9*math.sqrt((i+.5)/46); cloud(cv,c+math.cos(a)*r,c+math.sin(a)*r,S*.026,[LBLUE,WHITE,CORAL,GREEN,MBLUE][i%5],1 if i%2 else -1)
    th=np.linspace(-.42*math.pi,1.62*math.pi,9); p=spline([(c,c-S*.02),(c+S*.12,c-S*.1),(c+S*.2,c-S*.23)]+[(c+math.cos(a-.55)*R*.7*(1-.02*i),c+math.sin(a-.55)*R*.7*(1-.02*i)) for i,a in enumerate(th)][1:],26)
    W=S*.058
    n=len(p)
    for i,k,f in((.2,(.33,-.02),(.41,.1)),(.36,(.16,.2),(.05,.26)),(.62,(-.17,.17),(-.2,.05)),(.82,(-.3,-.24),(-.17,-.2))):
        leg(cv,p[int(n*i)],(c+k[0]*S,c+k[1]*S),(c+f[0]*S,c+f[1]*S),W*.62)
    body(cv,p,W); tail(cv,p,W)
    pearl(cv,c,c+S*.2,S*.036); head_front(cv,c,c-S*.02,S*.115)
    if ring:                                 # clip to disc
        m=Image.new('L',(S,S),0); ImageDraw.Draw(m).ellipse((c-R,c-R,c+R,c+R),fill=255)
        from PIL import ImageChops
        cv.c.putalpha(ImageChops.multiply(cv.c.getchannel('A'),m)); cv.g=ImageChops.multiply(cv.g,m)
        cv.dc=ImageDraw.Draw(cv.c); cv.dg=ImageDraw.Draw(cv.g)
        for w,f,g in((S*.014,GOLD,255),): b=(c-R,c-R,c+R,c+R); cv.dc.ellipse(b,outline=(*f,255),width=int(w)); cv.dg.ellipse(b,outline=g,width=int(w))
    return cv
def walker(w=2048,h=1024):
    cv=Cv(w,h); p=spline([(w*.76,h*.42),(w*.68,h*.62),(w*.56,h*.66),(w*.47,h*.42),(w*.38,h*.3),(w*.28,h*.46),(w*.22,h*.66),(w*.13,h*.6),(w*.08,h*.36)],26); n=len(p); W=h*.085
    for i,k,f in((.14,(.8,.74),(.88,.8)),(.26,(.6,.86),(.68,.9)),(.56,(.4,.56),(.48,.76)),(.7,(.3,.8),(.38,.88))): leg(cv,p[int(n*i)],(w*k[0],h*k[1]),(w*f[0],h*f[1]),W*.6)
    body(cv,p,W); tail(cv,p,W); head_side(cv,w*.79,h*.33,h*.165,.12); pearl(cv,w*.945,h*.5,h*.05); return cv
def halo(o,n=13,col=BLUE):
    """dark couching line round a motif so gold reads on the yellow ground"""
    q=Cv(o.w,o.h); a=o.c.getchannel('A').filter(ImageFilter.MaxFilter(n)); q.c=Image.new('RGBA',(o.w,o.h),(*col,0)); q.c.putalpha(a); q.c.alpha_composite(o.c); q.g=o.g; return q
def lishui(cv,y0,y1,rocks):
    """standing-water stripes, wave crests and rocks"""
    cols=[MBLUE,LBLUE,WHITE,CORAL,RED,GOLD,GREEN,LBLUE,WHITE,PURP]; H=y1-y0; sw=H*.05
    period=cv.w/rocks
    for x in range(int(-H),int(cv.w+H),1):
        pass
    for r in range(rocks*2):
        d=1 if r%2 else -1; xa=r*period/2; xb=xa+period/2; k=0; x=0
        while x<period/2+H*.8:
            c=cols[k%len(cols)]; X=lambda u:min(max(u,xa),xb)
            if d>0: q=[(xa+x-H*.75,y0+H*.36),(xa+x-H*.75+sw,y0+H*.36),(xa+x+sw,y1),(xa+x,y1)]
            else: q=[(xb-x+H*.75,y0+H*.36),(xb-x+H*.75-sw,y0+H*.36),(xb-x-sw,y1),(xb-x,y1)]
            pts=[(X(a),b) for a,b in q]; cv.dc.polygon(pts,fill=(*c,255)); cv.dg.polygon(pts,fill=230 if c==GOLD else 0)
            x+=sw; k+=1
    R=H*.17; nx=int(round(cv.w/(R*1.25))); R2=cv.w/nx/1.25
    for row in range(3):
        for i in range(-1,nx+1):
            x=(i+.5*(row%2))*R2*1.25; y=y0+H*(.36-.0)+row*R2*.5-R2*.15
            for q,c in((1,GOLDL),(.86,MBLUE),(.68,WHITE),(.5,LBLUE),(.3,MBLUE)): cv.dc.pieslice((x-R2*q,y-R2*q,x+R2*q,y+R2*q),180,360,fill=(*c,255)); cv.dg.pieslice((x-R2*q,y-R2*q,x+R2*q,y+R2*q),180,360,fill=255 if c==GOLDL else 0)
    for i in range(rocks):
        x=(i+.5)*period
        for ox,hh,ww in((-H*.24,.5,.13),(H*.24,.5,.13),(0,.82,.17)):
            for q,c in((1,GOLDL),(.88,BLUE),(.66,MBLUE),(.42,GREEN)): cv.poly([(x+ox-ww*H*q,y1),(x+ox-ww*H*q*.72,y1-hh*H*q*.6),(x+ox-ww*H*q*.3,y1-hh*H*q*.92),(x+ox,y1-hh*H*q),(x+ox+ww*H*q*.3,y1-hh*H*q*.92),(x+ox+ww*H*q*.72,y1-hh*H*q*.6),(x+ox+ww*H*q,y1)],c,255 if c==GOLDL else 0)
def scatter(cv,box,n,s,seed=1,cols=(LBLUE,WHITE,CORAL,GREEN,MBLUE)):
    r=random.Random(seed); x0,y0,x1,y1=box; pts=[]
    for _ in range(n*30):
        p=(r.uniform(x0,x1),r.uniform(y0,y1))
        if all((p[0]-q[0])**2+(p[1]-q[1])**2>(s*3.1)**2 for q in pts): pts.append(p); cloud(cv,*p,s,r.choice(cols),r.choice((1,-1)))
        if len(pts)>=n: break
def trim(cv,y,h):
    cv.dc.rectangle((0,y,cv.w,y+h),fill=(*BLUE,255)); cv.dg.rectangle((0,y,cv.w,y+h),fill=0)
    for a in(0,h*.86): cv.dc.rectangle((0,y+a,cv.w,y+a+h*.14),fill=(*GOLD,255)); cv.dg.rectangle((0,y+a,cv.w,y+a+h*.14),fill=255)
    n=int(cv.w/(h*1.6))
    for i in range(n):
        x=(i+.5)*cv.w/n; q=h*.24; cv.line(spline([(x-q*2,y+h*.62),(x-q,y+h*.34),(x,y+h*.62),(x+q,y+h*.34),(x+q*2,y+h*.62)],5),GOLDL,h*.08,255)

if __name__=='__main__':
    rd=roundel(); rd.save('roundel',(1024,1024)); wk=walker(); wk.save('walker',(1024,512))
    # skirt: U around, V top->hem. 9 roundels, then a band of walking dragons over the lishui border
    wy=halo(wk,25); s=Cv(8192,3072,YEL); scatter(s,(0,60,8192,1900),150,34,2)
    for i in range(9): s.paste(rd,(i+.5)*8192/9,600,(890,600))
    trim(s,1130,110)
    for i in range(8): s.paste(wy,(i+.5)*1024,1620,(1010,560),flip=i>=4)
    lishui(s,2020,2900,8); trim(s,2890,182); s.save('skirt',(4096,1536))
    w=Cv(4096,512,YEL); scatter(w,(0,90,4096,420),46,22,4)
    for i in range(6): w.paste(wy,(i+.5)*4096/6,256,(600,320),flip=i>=3)
    trim(w,0,70); trim(w,442,70); w.save('waist',(2048,256))
    # collar cape, top view: u=x, v=y (front at the bottom)
    p=Cv(3072,2048,BLUE); scatter(p,(0,0,3072,2048),120,34,5)
    p.paste(rd,1536,330,(560,560)); p.paste(wk,620,1040,(1150,600)); p.paste(wk,2452,1040,(1150,600),flip=True)
    p.paste(wk,900,1650,(800,420),rot=-12); p.paste(wk,2172,1650,(800,420),flip=True,rot=12); p.save('piling',(2048,1366))
    c=Cv(2048,1024,BLUE); scatter(c,(0,0,2048,600),30,34,6); c.paste(wk,1024,400,(1150,600)); lishui(c,640,1024,4); c.save('cuff',(1024,512))
    t=Cv(2048,160,BLUE); trim(t,0,160); t.save('trim',(1024,80))
    # cloud damask, tileable greyscale
    d=Image.new('L',(1024,1024),0); q=Cv(1024,1024)
    for i in range(4):
        for j in range(4):
            for ox in(-1024,0,1024): cloud(q,ox+128+i*256+(128 if j%2 else 0),128+j*256,38,WHITE,1 if j%2 else -1)
    q.c.getchannel('A').filter(ImageFilter.GaussianBlur(1)).save(f'{OUT}/damask.png')
