"""Loose things that move: smooth 3D shapes without ink lines, and flat ink-line things for the hands."""
import math,numpy as np,cairo
from .kit import Kit,Matrix,TEX
from .toon import hx,dk,lt,INK,nz,Rz,Rx,Ry
rgb=Kit.rgb
class Thing(Kit):
    """a moving 3D object built with the same shapes as the places. T=Thing(); T.box(...); film uses T.at(pos,R,scale)"""
    def done(s):
        if not hasattr(s,'_a'):
            from .render import Lb,ptr,REP;import ctypes
            V_,C_,X_,E_=s.arrays();n=len(V_);p=np.ascontiguousarray(V_.reshape(-1,3));N=np.empty((n*3,3),'f4');Lb.normals(ptr(p),n*3,ctypes.c_float(math.cos(math.radians(42))),ptr(N));fn=np.cross(V_[:,1]-V_[:,0],V_[:,2]-V_[:,0]);ax=np.abs(fn).argmax(1);u=np.where(ax[:,None]==0,V_[:,:,1],V_[:,:,0]);v=np.where(ax[:,None]==2,V_[:,:,1],V_[:,:,2]);r=np.array([REP[q] for q in TEX])[X_][:,None];s._a=(p,N,np.stack([u*r,-v*r],2),C_,X_,E_,n)
        return s._a
    def at(s,pos=(0,0,0),R=np.eye(3),k=1.):
        p,N,uv,C_,X_,E_,n=s.done();v=np.zeros((n,3,10),'f4');v[:,:,:3]=((p*k)@R.T+np.asarray(pos)).reshape(n,3,3);v[:,:,3:6]=(N@R.T).reshape(n,3,3);v[:,:,6:8]=uv;a=np.zeros((n,8),'f4');a[:,:3]=C_;a[:,3]=E_;a[:,4]=X_;a[:,5]=1;return v,a
def gend(r=.11,cols=('#ffffff','#1f8f6b')):
    """football"""
    T=Thing();T.ball(0,0,0,r,cols[0],sub=4);V0=np.array([(0,1,1.618),(0,-1,1.618),(0,1,-1.618),(0,-1,-1.618),(1,1.618,0),(-1,1.618,0),(1,-1.618,0),(-1,-1.618,0),(1.618,0,1),(-1.618,0,1),(1.618,0,-1),(-1.618,0,-1)]);
    for v in V0/np.linalg.norm(V0[0]):a=nz(np.cross(v,(.3,.5,.8)));b=np.cross(v,a);P=[v*r*1.008]+[nz(v+.36*(a*math.cos(i*1.2566)+b*math.sin(i*1.2566)))*r*1.008 for i in range(5)];T.add(P,[[0,1+i,1+(i+1)%5] for i in range(5)],cols[1])
    return T
def dibba(w=.4,d=.3,h=.3,col='#c99a5e',band='#d6433b'):
    T=Thing();T.box(0,0,0,w,d,h,col,'flat',.012);T.box(0,0,h*.42,w*1.01,d*1.01,h*.16,band,'flat',.004);return T
def bori(s=1.,col='#33304a'):
    """a tied sack"""
    T=Thing();T.lathe(0,0,0,[(.12*s,.0),(.30*s,.05*s),(.36*s,.22*s),(.32*s,.40*s),(.16*s,.54*s),(.07*s,.58*s),(.13*s,.68*s),(.10*s,.70*s)],col,'cloth',26);return T
def pahiya(r=.32,w=.22,hub='#f3ead8'):
    T=Thing();T.cyl(0,0,-w/2,r,w,'#2a2833',bevel=.05,n=30);[T.cyl(0,0,z-.012,r*.60,.024,hub,bevel=.01,n=24) for z in(-w/2,w/2)];[T.cyl(0,0,z-.02,r*.16,.04,'#e5383b',bevel=.01,n=14) for z in(-w/2,w/2)];return T
def truck(col='#ff5a1f',stripe='#f6e7c8'):
    """toy-like lorry, front toward +x, 5.2 m long. wheels turn separately: see pahiya"""
    T=Thing();B=T.box;B(1.75,0,.55,1.5,1.9,.95,col,bevel=.12);B(1.62,0,1.45,1.22,1.8,.92,col,bevel=.14);B(2.18,0,1.52,.14,1.55,.66,'#35506b',bevel=.05);[B(1.68,y,1.55,.74,.06,.56,'#35506b',bevel=.03) for y in(-.90,.90)];B(1.75,0,.98,1.53,1.93,.12,stripe,bevel=.02);B(2.53,0,.62,.10,1.2,.34,'#2f3142',bevel=.03);[B(2.60,0,.68+.09*i,.03,1.1,.03,'#cfd3df',bevel=.0) for i in range(3)]
    [T.ball(2.52,y,.84,.13,'#fff3cf',sub=3,sq=(.5,1,1),em=.5) for y in(-.74,.74)];B(2.56,0,.36,.20,2.0,.20,'#f3efe6',bevel=.06);B(-.75,0,.72,3.4,1.95,.14,'#3a3d52',bevel=.03);B(-.75,0,.84,3.35,1.95,.10,col,bevel=.03)
    for y in(-.93,.93):B(-.75,y,.92,3.35,.09,.62,col,bevel=.03);[B(-2.2+.58*i,y*1.04,.92,.07,.06,.62,dk(hx(col),.15),bevel=.01) for i in range(6)]
    B(.90,0,.92,.09,1.9,.80,col,bevel=.03);B(-2.42,0,.92,.09,1.9,.62,col,bevel=.03);return T
def auto(col='#ffc21a',body='#1f8a4c'):
    """auto-rickshaw, front toward +x"""
    T=Thing();B=T.box;B(0,0,.28,1.75,1.12,.42,body,bevel=.10);B(.78,0,.34,.42,.78,.62,body,bevel=.14);B(-.10,0,1.42,1.62,1.16,.20,col,bevel=.09);[B(x,y,.66,.06,.06,.80,'#2f3142',bevel=.01) for x in(-.82,.55) for y in(-.52,.52)];B(-.84,0,.66,.08,1.08,.78,col,bevel=.03);B(-.45,0,.62,.60,.98,.18,'#7a2b3a',bevel=.05);B(-.72,0,.74,.14,.98,.42,'#7a2b3a',bevel=.05);B(.70,0,.95,.05,.86,.46,'#9fd0e8',bevel=.02);T.ball(1.0,0,.72,.10,'#fff3cf',sub=3,sq=(.5,1,1),em=.5)
    for x,y in((.74,0),(-.52,-.50),(-.52,.50)):T.cyl(x,y,.22,.22,.13,'#2a2833',axis='y',bevel=.04,n=22);T.cyl(x,y,.22,.11,.145,'#f3ead8',axis='y',n=16)
    return T
def kurta_pathar(r=.45,col='#9a93a8',seed=1):
    T=Thing();T.ball(0,0,0,r,col,'concrete',4,sq=(1,1,.85),rough=.18,f=2.+seed*.2);return T
def dhool(L,col='#e9dcc8'):
    """soft puffs: L = [(pos,radius)]"""
    T=Thing();[T.ball(*p,max(r,.002),col,sub=2,rough=.12,f=3.) for p,r in L if r>.004]
    return T.at() if T.V else None
def tukde(L,cols=('#8a5a3c','#c99a5e')):
    """flying pieces: L = [(pos,size3,axis-angle)] from fling()"""
    T=Thing()
    for i,(p,s,a) in enumerate(L):
        th=np.linalg.norm(a)+1e-9;k=np.asarray(a)/th;K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);m=np.eye(4);m[:3,:3]=np.eye(3)+math.sin(th)*K+(1-math.cos(th))*K@K;m[:3,3]=p;P=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)],float)*.5*np.asarray(s);T.quads(P,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],cols[i%len(cols)],m=Matrix(m))
    return T.at() if T.V else None
def fling(n,org,t,seed=1,speed=(1.,4.),up=(1.,4.),size=(.03,.09),dirv=None,g=9.8,drag=.6,floor=.02):
    """ballistic pieces t seconds after a hit"""
    r=np.random.default_rng(seed);L=[]
    for i in range(n):
        a=r.uniform(0,2*np.pi);v=np.array([np.cos(a),np.sin(a),0])*r.uniform(*speed);v=v+(np.asarray(dirv)*r.uniform(.5,1.2) if dirv is not None else 0);v[2]+=r.uniform(*up);s=r.uniform(*size)*np.array([1,r.uniform(.5,1),r.uniform(.3,.8)]);w=r.normal(size=3)*7;o=np.asarray(org)+r.normal(size=3)*.05;k=(1-np.exp(-drag*t))/drag;p=o+v*k+np.array([0,0,-g*t*t/2])
        if p[2]<floor:p[2]=floor;w=w*.4
        L.append((p,s,w*t))
    return L
def dust(org,t,n=14,r=.30,seed=2,spread=1.2):
    """ground dust ring t seconds after a hit -> list for dhool()"""
    R=np.random.default_rng(seed);o=[]
    for i in range(n):a=i/n*6.283+R.uniform(-.2,.2);v=R.uniform(.5,1.)*spread;k=(1-math.exp(-3.5*t))/3.5*3.5;o.append((np.asarray(org,float)+[math.cos(a)*v*k,math.sin(a)*v*k,.06+.35*k*R.uniform(.3,1)],r*R.uniform(.5,1.)*min(1,t*9)*math.exp(-2.3*t)))
    return o
# ------------------------------------------------------------------ flat things for the hands. Use as hand 'over': pose['hR']['over']=cheez('phone')
def cheez(kind,col=None,**k):
    """phone, cup, kalam, kitaab, balla, danda, jhola, tiffin, paisa, trophy, chabi, phool, mic, bottle, chocolate, kagaz, magnifier"""
    def f(c,r):
        def sh(pts,co,w=.16,close=True):
            c.new_path();c.move_to(*[q*r for q in pts[0]]);[c.line_to(*[q*r for q in p]) for p in pts[1:]];(c.close_path() if close else None);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_source_rgb(*hx(co));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(w*r);c.stroke()
        def el(x,y,a,b,co,w=.16):c.save();c.translate(x*r,y*r);c.scale(a*r,b*r);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*hx(co));c.fill_preserve() if w else c.fill();(c.set_source_rgb(*INK),c.set_line_width(w*r),c.stroke()) if w else None
        def rect(x0,y0,x1,y1,co,w=.16):sh([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],co,w)
        if kind=='phone':rect(-.7,-1.05,2.9,.95,col or '#33405e');rect(-.35,-.75,2.55,.65,'#7fe0ff',.06)
        elif kind=='cup':rect(.0,-1.2,2.1,1.1,col or '#ff6b35');rect(1.7,-1.3,2.2,1.2,'#ffffff')
        elif kind=='kalam':sh([(-1.2,-.22),(2.9,-.22),(3.6,0),(2.9,.22),(-1.2,.22)],col or '#ffc21a',.12);sh([(2.9,-.22),(3.6,0),(2.9,.22)],'#f6e7c8',.1)
        elif kind=='kitaab':rect(-.6,-2.,2.9,1.9,col or '#2a9d8f');rect(-.2,-1.5,.15,1.4,'#ffffff',.05)
        elif kind=='balla':rect(-1.3,-.28,2.,.28,'#e5383b',.12);sh([(1.9,-.5),(7.6,-.72),(8.0,0),(7.6,.72),(1.9,.5)],col or '#e8c088')
        elif kind=='danda':rect(-6,-.25,9,.25,col or '#a8713f',.14)
        elif kind=='jhola':c.set_source_rgb(*INK);c.set_line_width(.42*r);c.move_to(.8*r,-.5*r);c.line_to(2.8*r,-1.5*r);c.move_to(.8*r,.5*r);c.line_to(2.8*r,1.5*r);c.stroke();sh([(2.6,-2.0),(6.4,-2.5),(6.7,0),(6.4,2.5),(2.6,2.0)],col or '#7bc950')
        elif kind=='tiffin':c.set_source_rgb(*INK);c.set_line_width(.3*r);c.arc(1.7*r,0,1.35*r,1.57,4.71);c.stroke();[rect(1.7+i*1.15,-1.6,2.8+i*1.15,1.6,col or '#c7d3e3') for i in range(3)]
        elif kind=='paisa':[rect(-.8+.1*i,-1.0+.25*i,2.9+.1*i,.8+.25*i,'#7bd88f') for i in range(3)];el(1.3,.3,.45,.45,'#ffffff',.1)
        elif kind=='trophy':rect(-.3,-.35,1.0,.35,'#8a5a3c');sh([(1.0,-.5),(1.6,-.6),(3.6,-1.5),(3.8,0),(3.6,1.5),(1.6,.6),(1.0,.5)],col or '#ffcf3a')
        elif kind=='chabi':el(1.6,0,.8,.8,col or '#ffcf3a');el(1.6,0,.3,.3,'#ffffff',.12);rect(2.4,-.18,4.4,.18,col or '#ffcf3a',.12);rect(3.7,.1,4.1,.7,col or '#ffcf3a',.12)
        elif kind=='phool':c.set_source_rgb(*hx('#3aa655'));c.set_line_width(.35*r);c.move_to(-1.5*r,0);c.line_to(3*r,0);c.stroke();[el(3.2+.75*math.cos(a),.75*math.sin(a),.6,.6,col or '#ff5d8f',.13) for a in np.arange(5)*1.257];el(3.2,0,.5,.5,'#ffcf3a',.13)
        elif kind=='mic':rect(-1.4,-.38,2.,.38,'#33304a');el(2.6,0,.95,.95,col or '#b9bfd0')
        elif kind=='bottle':sh([(-.9,-.75),(2.2,-.75),(2.8,-.35),(3.5,-.35),(3.5,.35),(2.8,.35),(2.2,.75),(-.9,.75)],col or '#58c4e8')
        elif kind=='chocolate':rect(-1.2,-1.5,2.6,1.5,col or '#e5383b');sh([(2.3,-1.4),(4.6,-1.4),(4.6,1.4),(2.3,1.4)],'#7a3f1c');[(c.move_to(3.45*r,-1.4*r),c.line_to(3.45*r,1.4*r),c.move_to(2.3*r,0),c.line_to(4.6*r,0),c.set_line_width(.12*r),c.set_source_rgb(.30,.13,.06),c.stroke())];rect(-.6,-.35,2.0,.35,'#ffd23a',.08)
        elif kind=='kagaz':rect(-.3,-1.6,3.6,1.5,col or '#ffffff');[(c.move_to(.4*r,y*r),c.line_to(3.0*r,y*r),c.set_source_rgb(.55,.5,.7),c.set_line_width(.1*r),c.stroke()) for y in(-.9,-.3,.3,.9)]
        elif kind=='magnifier':rect(-1.4,-.25,1.8,.25,'#8a5a3c');el(3.0,0,1.35,1.35,'#ffffff');el(3.0,0,1.1,1.1,'#bfeaff',.0)
        else:raise KeyError(kind)
    return f
