import sys,os
sys.path.insert(0,"SHARED_ASSETS/SCRIPTS")
from PIL import Image,ImageDraw
from roster import R
S=sys.argv[1]; views=sys.argv[2].split(","); w,h,cols=map(int,sys.argv[3].split("x")); pre=sys.argv[4]; per=int(sys.argv[5]); sel=sys.argv[6:]
rs=[r for r in R if any(r["id"]==q or r["cat"]==q for q in sel)]
for b in range(0,len(rs),per):
    g=rs[b:b+per]; s=Image.new("RGB",(cols*w*len(views),-(-len(g)//cols)*(h+14)),"white"); d=ImageDraw.Draw(s)
    for n,r in enumerate(g):
        for k,v in enumerate(views):
            D=f"CHARACTERS/{r['cat']}/{r['id']}/renders/"
            v={"role":"action_"+r.get("act","x").lower(),"greet":next((x[:-4] for x in ("action_curtsy.png","action_salute_kneel.png","action_kowtow.png") if os.path.exists(D+x)),"x")}.get(v,v); p=D+v+".png"
            x,y=(n%cols*len(views)+k)*w,n//cols*(h+14)
            if os.path.exists(p): im=Image.open(p).convert("RGBA").resize((w,h),Image.LANCZOS); s.paste(im,(x,y),im)
        d.text((n%cols*len(views)*w+4,n//cols*(h+14)+h+1),r["id"]+" "+r["name"],fill="black")
    s.save(f"{S}/{pre}{b//per}.png"); print(f"{pre}{b//per}",s.size)
