"""Ready pieces, all in one visual family: rounded toy-like shapes, plain warm walls, clay-tile roofs, bright shutters,
trees made of smooth green balls, clean saturated colours. First argument is always the Kit K. Units: metres."""
import math,random,numpy as np
from engine.kit import Matrix
WALL=('#f3b9c0','#f6dfa0','#f4c79a','#f1ead8','#c9dcc0','#e9a78c','#d9cfe6');SHUT=('#f29a2e','#2f9e8f','#7a4bb0','#d6433b','#2f7dc0','#3f8a4a');ROOF=('#e0592f','#cf4a28','#d9673c');LEAF=('#3f9a2f','#57b53a','#2f8230');STONE='#eadfc6';PI=math.pi
def frame(a,b,yaw):return Matrix.T(*a)@Matrix.R(yaw,'Z')
class On:
    """draw pieces on a turned, moved base: O=On(K,(x,y,z),yaw); O.box(...). Local -y is the front"""
    def __init__(s,K,at=(0,0,0),yaw=0.):s.K=K;s.at=np.array(at,float);s.y=yaw;s.c,s.n=math.cos(yaw),math.sin(yaw);s.M=Matrix.T(*at)@Matrix.R(yaw,'Z')
    def p(s,x,y,z=0.):return s.at[0]+x*s.c-y*s.n,s.at[1]+x*s.n+y*s.c,s.at[2]+z
    def box(s,x,y,z,w,d,h,col,tex='flat',bevel=.02,rz=0.,em=0.,**k):X,Y,Z=s.p(x,y,z);s.K.box(X,Y,Z,w,d,h,col,tex,bevel,rz=rz+s.y,em=em,**k)
    def cyl(s,x,y,z,r,h,col,tex='flat',axis='z',rz=0.,**k):X,Y,Z=s.p(x,y,z);s.K.cyl(X,Y,Z,r,h,col,tex,axis=axis,rz=rz+(s.y if axis!='z' else 0),**k)
    def ball(s,x,y,z,r,col,tex='flat',**k):X,Y,Z=s.p(x,y,z);s.K.ball(X,Y,Z,r,col,tex,**k)
    def tube(s,pts,r,col,n=8,tex='flat',em=0.):s.K.tube([s.p(*q) for q in pts],r,col,n,tex,em)
    def poly(s,pts,depth,col,tex='flat',y=0.,em=0.):s.K.poly(pts,depth,col,tex,s.M@Matrix.T(0,y,0),em=em)
    def lathe(s,x,y,z,prof,col,tex='flat',n=22,em=0.):s.K.lathe(*s.p(x,y,z),prof,col,tex,n,em)
def tree(K,x,y,s=1.,seed=0,cols=LEAF,h=1.9):
    """trunk with branches and a crown of smooth overlapping balls"""
    r=random.Random(seed+int(x*31+y*17));H=h*s;K.tube([(x,y,-.05),(x+.03*s,y,H*.5),(x,y,H)],[.17*s,.13*s,.12*s],'#9a7452',10,'bark')
    for i in range(4):a=i*1.57+r.random();K.tube([(x,y,H*.82),(x+math.cos(a)*.42*s,y+math.sin(a)*.42*s,H*1.15),(x+math.cos(a)*.75*s,y+math.sin(a)*.75*s,H*1.42)],[.085*s,.065*s,.04*s],'#9a7452',7,'bark')
    n=13
    for i in range(n):
        a=i*2.4+r.random()*.4;q=(i/n)**.5;R=1.28*s*q;z=H+(.62+.95*(1-q**2))*s+r.uniform(-.12,.12)*s;K.ball(x+math.cos(a)*R,y+math.sin(a)*R,z,s*r.uniform(.56,.76),cols[i%len(cols)],'leaf',3,sq=(1.12,1.12,.80),rough=.035,f=2.)
def bush(K,x,y,s=1.,seed=0,cols=LEAF):
    r=random.Random(seed+int(x*31+y*17));[K.ball(x+r.uniform(-.45,.45)*s,y+r.uniform(-.30,.30)*s,.28*s+r.uniform(0,.12)*s,s*r.uniform(.34,.48),cols[i%len(cols)],'leaf',3,sq=(1.1,1.,.9),rough=.04,f=2.) for i in range(5)]
def hedge(K,x0,y0,x1,y1,s=.8,cols=LEAF):
    L=math.hypot(x1-x0,y1-y0);n=max(2,int(L/(s*.75)));[K.ball(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,s*.52,s*(.62+.05*math.sin(i*2.1)),cols[(i*2)%len(cols)],'leaf',3,sq=(1.,1.,1.05),rough=.035,f=2.) for i in range(n+1)]
def flowers(K,x0,x1,y0,y1,n,seed=1,cols=('#ffffff','#ffd23a','#ff6f91','#ff9f43')):
    r=random.Random(seed)
    for _ in range(n):x,y=r.uniform(x0,x1),r.uniform(y0,y1);h=r.uniform(.06,.13);K.tube([(x,y,0),(x,y,h)],.006,'#3f9a2f',4);K.ball(x,y,h,.028,r.choice(cols),sub=1,sq=(1,1,.6))
def grass(K,x0,x1,y0,y1,n,seed=1):
    r=random.Random(seed)
    for _ in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1);c=r.choice(('#4aa52a','#5cbf33','#3c8f26'))
        for k in range(4):a=r.uniform(0,6.28);h=r.uniform(.05,.11);K.add([(x+math.cos(a)*.012,y+math.sin(a)*.012,0),(x-math.cos(a)*.012,y-math.sin(a)*.012,0),(x+math.sin(a)*.04,y+math.cos(a)*.04,h)],[[0,1,2]],c)
def window(O,x,z,w=.80,h=1.15,shut='#f29a2e',y=0.,lit=.0,box=True,curtain='#f7f3ff'):
    """window with frame, panes, curtains, shutters and a flower box; on the front (-y) of base O"""
    B=O.box;B(x,y-.02,z-.06,w+.22,.10,h+.20,STONE,'plaster',.03);B(x,y-.055,z,w,.06,h,'#8fc3e6',bevel=0.,em=.77 if lit else 0.);[O.box(x+q*w*.36,y-.078,z+.02,w*.22,.03,h-.04,curtain,'cloth',.01) for q in(-1,1)];B(x,y-.095,z,.045,.05,h,'#ffffff',bevel=.008);[B(x,y-.095,z+h*q-.02,w,.05,.045,'#ffffff',bevel=.008) for q in(0.02,.36,.68,.99)];[B(x+q*w*.5,y-.095,z,.05,.05,h,'#ffffff',bevel=.008) for q in(-1,1)]
    if shut:
        for q in(-1,1):
            cx=x+q*(w*.5+.11+w*.24);B(cx,y-.045,z-.02,w*.46,.055,h+.06,shut,bevel=.012);[B(cx,y-.078,z+.05+i*h/8.2,w*.36,.02,h/16,_dk(shut),bevel=.004) for i in range(8)]
    B(x,y-.10,z-.14,w+.34,.20,.07,STONE,'plaster',.02)
    if box:
        B(x,y-.19,z-.07,w*.92,.17,.15,'#b5532e',bevel=.02);r=random.Random(int(x*13+z*7+O.at[0]*5));[O.ball(x+(i/5-.5)*w*.80,y-.19,z+.12+r.uniform(0,.05),.075,r.choice(('#3f9a2f','#57b53a')),'leaf',sub=2) for i in range(6)];[O.ball(x+(i/5-.5)*w*.80+.03,y-.23,z+.17+r.uniform(0,.04),.036,r.choice(('#ff5d6c','#ffd23a','#ffffff')),sub=1) for i in range(6)]
def _dk(c,k=.82):h=c.lstrip('#');return '#'+''.join('%02x'%int(int(h[i:i+2],16)*k) for i in(0,2,4))
def door(O,x,z=0.,w=.95,h=2.0,col='#3f8a4a',y=0.,glass=False):
    B=O.box;B(x,y-.03,z,w+.26,.12,h+.14,STONE,'plaster',.03);B(x,y-.085,z,w,.06,h,col,'wood',.015);[B(x+q*w*.23,y-.118,z+h*a,w*.32,.02,h*b,_dk(col,.86) if not (glass and a>.3) else '#9fd0e8',bevel=.012) for q in(-1,1) for a,b in((.08,.36),(.52,.38))];O.ball(x+w*.38,y-.15,z+h*.48,.040,'#ffcf3a',sub=2);B(x,y-.22,z-.02,w+.4,.42,.08,STONE,'plaster',.02)
def roof(O,w,d,z,h=1.3,col='#e0592f',over=.35,hip=False,cx=0.,cy=0.):
    """clay-tile roof with real rows"""
    W,D=w/2+over,d/2+over;hx_=W*.45 if hip else W;n=max(6,int(D/.30))
    for sg in(-1,1):
        for i in range(n):
            a,b=i/n,(i+1)/n;ya,yb=D*(1-a),D*(1-b)-.03;za,zb=z+h*a,z+h*b+.0;wa=W+(hx_-W)*a;wb=W+(hx_-W)*b;P=[O.p(cx-wa,cy+sg*ya,za+.07),O.p(cx+wa,cy+sg*ya,za+.07),O.p(cx+wb,cy+sg*yb,zb+.045),O.p(cx-wb,cy+sg*yb,zb+.045),O.p(cx-wa,cy+sg*ya,za-.02),O.p(cx+wa,cy+sg*ya,za-.02)];Q=[(0,1,2,3),(4,5,1,0)];O.K.quads(P,Q if sg<0 else [q[::-1] for q in Q],col if i%2 else _dk(col,.93),'tile')
    if hip:
        for sg in(-1,1):P=[O.p(cx+sg*W,cy-D,z+.03),O.p(cx+sg*W,cy+D,z+.03),O.p(cx+sg*hx_,cy,z+h)];O.K.add(P,[[0,1,2]] if sg>0 else [[1,0,2]],col,'tile')
    O.tube([(cx-hx_,cy,z+h+.04),(cx+hx_,cy,z+h+.04)],.085,_dk(col,.9),10)
    return D
def house(K,x,y,yaw=0.,w=6.,d=4.5,floors=2,wall=None,shut=None,roofc=None,seed=0,shop=None,lit=1.,balcony=True,doorx=None,name=None):
    """a town house; its front faces local -y (yaw 0 = toward the camera side). shop = awning colour"""
    r=random.Random(seed);wall=wall or WALL[seed%len(WALL)];shut=shut or SHUT[(seed*2+1)%len(SHUT)];roofc=roofc or ROOF[seed%3];O=On(K,(x,y,0),yaw);B=O.box;fh=2.75;H=fh*floors+.25;B(0,d/2,0,w,d,H,wall,'plaster',.04);B(0,d/2,0,w+.10,d+.10,.42,'#cbb994','concrete',.03);[B(q*(w/2-.10),-.01,.0,.30,.12,H,STONE,'plaster',.03) for q in(-1,1)];n=max(2,int(w/2.0));xs=[(i+.5)/n*w-w/2 for i in range(n)];dx=doorx if doorx is not None else r.randrange(n)
    for f in range(floors):
        z=f*fh+.95
        if f:B(0,-.03,f*fh+.10,w+.06,.14,.12,STONE,'plaster',.03)
        for i,xx in enumerate(xs):
            if f==0 and shop:continue
            if f==0 and i==dx:door(O,xx,.02,col=r.choice(('#3f8a4a','#2f7dc0','#b5532e','#7a4bb0')));continue
            window(O,xx,z,min(.86,w/n*.40),1.18,shut,lit=lit if r.random()<.65 else 0.,box=f>0 and not balcony or f==0)
            if f and balcony:
                bw=w/n*.82;B(xx,-.32,f*fh+.30,bw,.62,.08,STONE,'plaster',.02);O.tube([(xx-bw/2,-.60,f*fh+1.08),(xx+bw/2,-.60,f*fh+1.08)],.025,'#33304a',6);[O.tube([(xx-bw/2+bw*j/9,-.60,f*fh+.36),(xx-bw/2+bw*j/9,-.60,f*fh+1.08)],.012,'#33304a',5) for j in range(10)];[O.tube([(xx+q*bw/2,-.60,f*fh+1.08),(xx+q*bw/2,0,f*fh+1.08)],.02,'#33304a',6) for q in(-1,1)];K.ball(*O.p(xx+bw*.32,-.42,f*fh+.50),.13,'#57b53a','leaf',2)
    if shop:
        B(0,-.03,.30,w-.7,.10,1.95,'#7fb9d6',bevel=.02);B(0,-.06,.30,w-.66,.12,.10,'#8a5a3c','wood',.02);[B(-w/2+.42+q*(w-.84)/3,-.08,.35,.10,.10,1.95,'#f7f3ea','wood',.02) for q in range(4)];B(-w/2+.42+(w-.84)/6,-.10,.05,(w-.84)/3-.12,.06,2.12,'#3f8a4a','wood',.02);awning(O,0,2.55,w-.35,1.05,shop);B(0,-.10,2.62,w-.6,.10,.42,_dk(shop,.95),bevel=.03)
        for i in range(8):q=-w/2+w*.42+i*(w*.52)/8;O.ball(q,-.18,.62,.11,r.choice(('#ff9f43','#e5383b','#ffd23a','#7bc950')),sub=2);
        B(w*.16,-.22,.30,w*.56,.34,.24,'#b98250','wood',.02)
    B(0,-.06,H-.10,w+.24,.26,.16,STONE,'plaster',.03);roof(O,w,d,H,1.35,roofc,cy=d/2);cx=(r.random()-.5)*w*.5;B(cx,d*.62,H+.55,.46,.46,1.15,'#c98a66','brick',.02);B(cx,d*.62,H+1.68,.56,.56,.09,STONE,'plaster',.02);[O.cyl(cx+q*.12,d*.62,H+1.75,.07,.22,'#b5532e',n=12) for q in(-1,1)]
    return O
def awning(O,x,z,w,d,col,y=0.):
    n=max(4,int(w/.34))
    for i in range(n):
        a,b=x-w/2+w*i/n,x-w/2+w*(i+1)/n;c=col if i%2==0 else '#ffffff';P=[O.p(a,y-.02,z),O.p(b,y-.02,z),O.p(b,y-d,z-.42),O.p(a,y-d,z-.42)];O.K.quads(P+[(q[0],q[1],q[2]-.035) for q in P],[(3,2,1,0),(4,5,6,7)],c);m=(a+b)/2;u=[(a,z-.42)]+[(m+math.cos(t)*(b-a)/2,z-.42-.17*abs(math.sin(t))) for t in np.linspace(PI,0,7)]+[(b,z-.42)];Pp=[O.p(q,y-d-.012,zz) for q,zz in u];Pq=[O.p(q,y-d+.012,zz) for q,zz in u];f1=[[0,j+1,j] for j in range(1,len(Pp)-1)];f2=[[0,j,j+1] for j in range(1,len(Pp)-1)];O.K.add(Pp,f2,c);O.K.add(Pq,f1,c)
def lamp_post(K,x,y,h=3.3,yaw=0.,lit=True,power=30.):
    K.cyl(x,y,0,.13,.34,'#33405e',n=16,bevel=.03);K.tube([(x,y,0),(x,y,h-.35)],.048,'#33405e',10);K.lathe(x,y,h-.40,[(.05,0),(.10,.05),(.16,.34),(.0,.34)],'#fff1c9',n=8,em=1.4);K.lathe(x,y,h-.06,[(.20,0),(.17,.06),(.05,.20),(.02,.27),(.0,.28)],'#33405e',n=8)
    if lit:K.lamp((x,y,h-.55),power)
def bollard(K,x,y):K.cyl(x,y,0,.065,.72,'#33405e',n=14,bevel=.02);K.ball(x,y,.76,.075,'#33405e',sub=2);K.cyl(x,y,.55,.068,.07,'#ffffff',n=14)
def bench(K,x,y,yaw=0.,col='#e08a3c'):
    O=On(K,(x,y,0),yaw);[O.box(0,-.10+i*.13,.36,1.7,.11,.05,col,'wood',.012) for i in range(3)];[O.box(0,.27+i*.035,.52+i*.15,1.7,.045,.12,col,'wood',.012) for i in range(3)];[(O.box(q*.68,.05,0,.08,.46,.36,'#33405e',bevel=.02),O.box(q*.68,.30,.30,.07,.06,.62,'#33405e',bevel=.02)) for q in(-1,1)]
def fence(K,x0,y0,x1,y1,col='#ffffff',h=.85,wood=False):
    L=math.hypot(x1-x0,y1-y0);n=max(1,int(L/1.6));P=lambda t:(x0+(x1-x0)*t,y0+(y1-y0)*t);[K.cyl(*P(i/n),0,.055,h,col,'wood' if wood else 'flat',n=12,bevel=.015) for i in range(n+1)];[K.tube([(*P(0),z),(*P(1),z)],.036,col,8,'wood' if wood else 'flat') for z in(h*.45,h*.86)]
def bunting(K,a,b,sag=.5,n=18,seed=1,cols=('#e8493a','#ffc21a','#2f9e8f','#ffffff','#ff8a2a','#3f7de0')):
    r=random.Random(seed);P=lambda t:np.array([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t-sag*4*t*(1-t)]);K.tube([P(i/24) for i in range(25)],.010,'#5b5470',5);d=np.array([b[0]-a[0],b[1]-a[1],0.]);d/=np.linalg.norm(d)+1e-9
    for i in range(n):
        p=P((i+.5)/n);w=min(.17,np.linalg.norm(np.array(b)-a)/n*.42);sw=np.array([-d[1],d[0],0])*r.uniform(-.07,.07);q=[p-d*w,p+d*w,p+sw+[0,0,-.36]];o=np.array([-d[1],d[0],0])*.012;K.add([v-o for v in q],[[0,2,1]],cols[i%len(cols)]);K.add([v+o for v in q],[[0,1,2]],cols[i%len(cols)])
def cloud(K,x,y,z,s=1.,seed=0):
    r=random.Random(seed);[K.ball(x+(i-2.5)*.95*s,y+r.uniform(-.4,.4)*s,z+(.35 if 0<i<5 else 0)*s*r.uniform(.6,1.4),s*r.uniform(.75,1.15)*(1.2 if 1<i<4 else .85),'#ffffff',sub=3,sq=(1.15,.8,.72),em=.62) for i in range(6)]
def hills(K,R=46,n=11,cols=('#86c96a','#9ad67a','#73b95e'),z=-6,seed=2,arc=(0,2*PI)):
    r=random.Random(seed);[K.ball(math.cos(a)*R,math.sin(a)*R,z,r.uniform(9,13),cols[i%len(cols)],sub=4,sq=(1.8,1.8,.82)) for i,a in enumerate(np.linspace(*arc,n,endpoint=False))]
def far_town(K,R=30,n=14,seed=3,arc=(0,2*PI)):
    """simple small houses and trees for the horizon"""
    r=random.Random(seed)
    for i,a in enumerate(np.linspace(*arc,n,endpoint=False)):
        q=R+r.uniform(-2.5,2.5);x,y=math.cos(a)*q,math.sin(a)*q;yaw=math.atan2(y,x)-PI/2;O=On(K,(x,y,0),yaw);w,h=r.uniform(3.2,5),r.uniform(2.4,4.2);O.box(0,1.5,0,w,3,h,WALL[i%len(WALL)],'plaster',.03);roof(O,w,3,h,1.3,ROOF[i%3],.3,cy=1.5);[O.box(xx,-.02,zz,.55,.06,.75,'#7fb0d6',bevel=.02) for xx in(-w*.27,w*.27) for zz in((.9,) if h<3.4 else(.7,2.3))];b=a+PI/n;tree(K,math.cos(b)*(q-2),math.sin(b)*(q-2),r.uniform(1.1,1.6),i)
def grass_ground(K,size=130,col='#6cc93a'):K.box(0,0,-.30,size,size,.30,col,'asphalt',0)
def road(K,x0,x1,y,w=5.,col='#8d879c',kerb=True,line=True,z=.0):
    """road along x with cream kerbs and a dashed middle line"""
    K.box((x0+x1)/2,y,z-.01,x1-x0,w,.03,col,'asphalt',0)
    if kerb:
        n=int((x1-x0)/1.5);[K.box(x0+(i+.5)*(x1-x0)/n,y+q*(w/2+.13),0,(x1-x0)/n-.03,.27,.14,'#f0e2c4','concrete',.03) for i in range(n) for q in(-1,1)]
    if line:n=int((x1-x0)/2.4);[K.box(x0+(i+.5)*(x1-x0)/n,y,z+.018,1.1,.13,.008,'#ffffff',bevel=0) for i in range(n)]
def paving(K,x0,x1,y0,y1,col='#e6b79a',z=.0):K.box((x0+x1)/2,(y0+y1)/2,z-.10,x1-x0,y1-y0,.12,col,'paver',0)
# ---------------------------------------------------------------- indoors
def room(K,w=7.,d=5.5,h=3.1,floor='#d99a5b',lo='#5fa58c',up='#f6e3b8',trim='#ffffff',ftex='wood',win=(),doors=(),split=1.05,ceil='#fbf4e6'):
    """three walls, floor and ceiling; open toward the camera (-y). back wall at y=d/2. win=[(x,z,w,h)] on the back wall, doors=[x]
    wall colours: lo below the rail, up above it"""
    B=K.box;B(0,0,-.12,w+.6,d+4,.12,floor,'flat',0);n=int((d+3.6)/.24) if ftex=='wood' else 0
    if ftex=='wood':
        r=random.Random(4);[B(-w/2+(j+.5)*w/3+(i%2)*.4,-d/2-1.6+i*.24,-.005,w/3-.015,.225,.012,_dk(floor,r.uniform(.90,1.04)) if True else floor,'wood',.0) for i in range(n) for j in range(-1,4)]
    else:B(0,-.8,-.01,w+.5,d+3.6,.014,floor,ftex,0)
    Y=d/2+.10;xs=sorted(win);cuts=[(x-ww/2,x+ww/2,z,z+hh) for x,z,ww,hh in xs];edge=[-w/2]+[q for c in cuts for q in c[:2]]+[w/2]
    def wall(x0,x1,z0,z1):
        if x1-x0<.01 or z1-z0<.01:return
        for a,b,c in((0,split,lo),(split,h,up)):
            u,v=max(z0,a),min(z1,b)
            if v>u:B((x0+x1)/2,Y,u,x1-x0,.20,v-u,c,'plaster',0)
    for i in range(0,len(edge),2):wall(edge[i],edge[i+1],0,h)
    for a,b,z0,z1 in cuts:
        wall(a,b,0,z0);wall(a,b,z1,h);W,Z=b-a,z1-z0;m=(a+b)/2;[B(q,Y-.06,z0-.04,.10,.22,Z+.08,trim,bevel=.02) for q in(a,b)];[B(m,Y-.06,q,W+.14,.22,.09,trim,bevel=.02) for q in(z0-.05,z1-.03)];B(m,Y-.02,z0,.06,.08,Z,trim,bevel=.01);B(m,Y-.02,z0+Z*.62,W,.08,.06,trim,bevel=.01);B(m,Y-.17,z0-.09,W+.34,.34,.06,trim,bevel=.02)
    for sg in(-1,1):
        for a,b,c in((0,split,lo),(split,h,up)):B(sg*(w/2+.10),-1.,a,.20,d+2.4,b-a,c,'plaster',0)
        B(sg*(w/2-.02),-1.,split-.04,.05,d+2.4,.09,trim,bevel=.01);B(sg*(w/2-.02),-1.,0,.05,d+2.4,.15,trim,bevel=.01)
    for i in range(0,len(edge),2):
        a,b=edge[i],edge[i+1]
        if b-a>.02:B((a+b)/2,Y-.115,split-.04,b-a,.05,.09,trim,bevel=.01)
    B(0,Y-.115,0,w,.05,.15,trim,bevel=.01);B(0,-.8,h,w+.6,d+3.2,.14,ceil,'plaster',0)
    for x in doors:door(On(K,(x,Y-.10,0),0),x*0,col='#2f7dc0')
def curtains(K,x,z,w,h,y,col='#2f7dc0'):
    for sg in(-1,1):
        P=[];n=18
        for zz,k in((z+h+.12,1.),(z+h*.45,.86),(z-.25,.95)):P.append([(x+sg*(w*.5+.16-(.44*k)*(1-j/n)+.0),y-.06-.035*math.sin(j*2.1),zz) for j in range(n+1)]+[(x+sg*(w*.5+.16-(.44*k)*(1-j/n)),y-.03-.035*math.sin(j*2.1),zz) for j in range(n,-1,-1)])
        K.ring(P if sg<0 else [q[::-1] for q in P],col,'cloth')
    K.tube([(x-w*.5-.38,y-.06,z+h+.16),(x+w*.5+.38,y-.06,z+h+.16)],.024,'#b98250',8,'wood');[K.ball(x+sg*(w*.5+.40),y-.06,z+h+.16,.045,'#b98250',sub=2) for sg in(-1,1)]
def table(K,x,y,w=1.4,d=.8,h=.62,col='#e0a765',leg=None,yaw=0.):O=On(K,(x,y,0),yaw);O.box(0,0,h-.06,w,d,.06,col,'wood',.02);[O.box(a*(w/2-.08),b*(d/2-.08),0,.075,.075,h-.06,leg or _dk(col,.85),'wood',.015) for a in(-1,1) for b in(-1,1)];return O
def chair(K,x,y,yaw=0.,col='#2f9e8f',h=.32,leg='#4a4458'):
    """seat h high; back at local +y"""
    O=On(K,(x,y,0),yaw);O.box(0,0,h-.05,.46,.44,.055,col,bevel=.02);O.box(0,.215,h+.14,.46,.05,.34,col,bevel=.02);[O.tube([(a*.19,b*.18,0),(a*.19,b*.18,h-.04)],.02,leg,7) for a in(-1,1) for b in(-1,1)];[O.tube([(a*.19,.21,h-.05),(a*.19,.22,h+.40)],.02,leg,7) for a in(-1,1)]
def shelf(K,x,y,z,w=1.6,n=7,seed=0,kind='dabbe',yaw=0.,col='#a8713f'):
    """wall shelf with jars, books or toys"""
    O=On(K,(x,y,z),yaw);O.box(0,0,0,w,.26,.05,col,'wood',.012);[O.box(q*w*.36,.06,-.16,.05,.12,.16,_dk(col,.85),'wood',.01) for q in(-1,1)];r=random.Random(seed)
    if kind=='kitab':
        q=-w/2+.06
        while q<w/2-.1:t=r.uniform(.04,.075);h=r.uniform(.20,.30);O.box(q+t/2,0,.05,t,.18,h,r.choice(('#e5383b','#2f7dc0','#ffc21a','#3f8a4a','#7a4bb0','#f6ead2')),bevel=.006);q+=t+.006
    else:
        for i in range(n):
            q=-w/2+(i+.5)*w/n;c=r.choice(('#e5383b','#ffb52e','#7bc950','#f6ead2','#8a4bb0','#d9763c'));h=r.uniform(.17,.25)
            if kind=='dabbe':O.cyl(q,0,.05,w/n*.34,h,c,n=18,bevel=.015);O.cyl(q,0,.05+h,w/n*.30,.045,'#c99a5e',n=18,bevel=.01);O.cyl(q,0,.05+h*.32,w/n*.345,h*.34,'#fbf6ea',n=18)
            else:(O.ball(q,0,.05+w/n*.32,w/n*.32,c,sub=3) if i%3 else O.box(q,0,.05,w/n*.5,.14,h,c,bevel=.02))
def poster(K,x,y,z,w,h,art='pahad',yaw=0.,fr='#e0a13c'):
    O=On(K,(x,y,z),yaw);O.box(0,0,0,w,.05,h,fr,'wood',.012);bg=dict(pahad='#9fdcff',rocket='#2b2a5c',phal='#ffe9b8',ank='#ffffff')[art];O.box(0,-.03,.05,w-.10,.02,h-.10,bg,bevel=0)
    f=lambda pts,c,k:O.poly([(px*(w-.1),.05+pz*(h-.1)) for px,pz in pts],-.012,c,y=-.042-k*.012)
    if art=='pahad':f([(-.5,0),(.5,0),(.5,.32),(-.5,.32)],'#7bc950',0);f([(-.42,.28),(.02,.28),(-.2,.74)],'#8a86a8',1);f([(-.06,.28),(.44,.28),(.18,.62)],'#a9a5c4',2);O.cyl(w*.24,-.06,h*.74,w*.075,.012,'#ffc21a',axis='y',n=20)
    elif art=='rocket':f([(-.09,.24),(.09,.24),(.09,.62),(0,.84),(-.09,.62)],'#ffffff',0);f([(-.20,.18),(-.09,.24),(-.09,.42)],'#e5383b',1);f([(.09,.24),(.20,.18),(.09,.42)],'#e5383b',1);f([(-.06,.24),(0,.06),(.06,.24)],'#ffb52e',1);[O.cyl(w*a,-.05,h*b,.012,.01,'#ffffff',axis='y',n=8) for a,b in((-.3,.8),(.28,.7),(.3,.35),(-.28,.4),(-.12,.92))]
    elif art=='phal':[O.cyl(w*a,-.05,h*b,w*.13,.012,c,axis='y',n=20) for a,b,c in((-.14,.42,'#e5383b'),(.12,.40,'#ff9f43'),(0,.60,'#7bc950'))];f([(-.34,.30),(.34,.30),(.22,.12),(-.22,.12)],'#2f7dc0',2)
    else:
        for i in range(5):O.box(0,-.045,h*(.18+.14*i),w*.62,.01,.02,'#b9b2d6',bevel=0)
def wall_clock(K,x,y,z,r=.20,yaw=0.):O=On(K,(x,y,z),yaw);O.cyl(0,0,0,r,.06,'#d6433b',axis='y',n=30,bevel=.02);O.cyl(0,-.032,0,r*.84,.02,'#ffffff',axis='y',n=30);O.box(0,-.05,0,.018,.012,r*.60,'#2a2340',bevel=0);O.box(r*.22,-.05,-.009,r*.44,.012,.018,'#2a2340',bevel=0)
def desk_lamp(K,x,y,z,col='#2f7dc0',power=6.):K.lathe(x,y,z,[(.11,0),(.11,.02),(.03,.05),(.05,.14),(.025,.24)],col);K.lathe(x,y,z+.24,[(.17,0),(.10,.20)],'#fff1c9',em=1.1,n=24);K.lamp((x,y,z+.30),power)
def hanging(K,x,y,z,h=3.1,col='#2f8a5a',power=16.):K.tube([(x,y,z+.22),(x,y,h)],.010,'#33304a',5);K.lathe(x,y,z,[(.24,0),(.20,.09),(.06,.20),(.03,.24)],col,n=26);K.ball(x,y,z+.02,.075,'#fff1c9',sub=3,em=1.6);K.lamp((x,y,z-.12),power)
def rug(K,x,y,r=1.2,cols=('#fbf1dc','#7a4bb0','#fbf1dc','#ff9f43')):[K.cyl(x,y,.004+.004*i,r*(1-.24*i),.006,c,n=48) for i,c in enumerate(cols)]
