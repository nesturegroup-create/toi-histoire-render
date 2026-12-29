"""The film: places, people, camera, light, shadows and the final picture. A story file makes a class from Film."""
import math,os,importlib,json,numpy as np,cv2,cairo
from .render import Stage,cam,project,skydome,Atlas
from .toon import *
from .moves import *
from . import moves as M
from .props import *
from .baal import baal
from . import fx as FX,bake
from .native import CACHE,HERE
FPS=30;TX=448
lerp=lambda a,b,k:np.asarray(a,float)*(1-k)+np.asarray(b,float)*k
def cat(*m):m=[q for q in m if q is not None];return (np.concatenate([q[0] for q in m]),np.concatenate([q[1] for q in m])) if m else None
def shake(t,a=.05,f=1.,d=5.):
    """camera kick that dies away after t=0"""
    k=a*math.exp(-d*max(t,0))*(t>=0);return np.array([M.noise(t*3.1*f,1),M.noise(t*3.1*f,2),M.noise(t*3.1*f,3)])*k
_sky={}
def sky(kind):
    if kind not in _sky:
        _sky[kind]=dict(din=lambda:skydome((.02,.13,.60),(.05,.27,.82),(.34,.62,.95)),shaam=lambda:skydome((.16,.14,.42),(.62,.30,.42),(1.10,.62,.36)),raat=lambda:skydome((.006,.010,.055),(.014,.026,.12),(.045,.075,.21),stars=260,moon=((-.5,.8,.42),(.9,.95,1.1),.055,.30)),subah=lambda:skydome((.16,.36,.74),(.44,.60,.86),(1.0,.86,.72)),badal=lambda:skydome((.30,.38,.52),(.44,.52,.64),(.66,.72,.80)))[kind]()
    return _sky[kind]
SHADE=[[1,1,1]]*8
def look(kind='din',**k):
    """light of a scene. outdoors: din (bright noon), subah, shaam (sunset), raat, badal. indoors: ghar_din, ghar_raat, ghar_shaam. dramatic: khatra (red alarm), sapna (dream)
    change anything: look('din',sun=(-.5,-.7,.8),mul=(1,.95,.9))"""
    P=dict(din=dict(s='din',sun=(-.55,-.62,.80),c=(1.0,.93,.80),e=1.42,a=((.50,.56,.68),(.36,.35,.34)),k0=(.74,.79,.88),k1=0.,mul=(1,1,1)),subah=dict(s='subah',sun=(-.80,-.45,.42),c=(1.,.80,.58),e=1.45,a=((.46,.46,.58),(.32,.28,.27)),k0=(.60,.56,.62),k1=0.,mul=(1.,.97,.95)),
        shaam=dict(s='shaam',sun=(-.90,-.35,.26),c=(1.,.56,.26),e=1.75,a=((.44,.32,.50),(.30,.20,.24)),k0=(.62,.44,.62),k1=.35,mul=(1.,.90,.87)),raat=dict(s='raat',sun=(-.4,-.5,.8),c=(.36,.50,1.),e=.34,a=((.10,.13,.32),(.07,.07,.17)),k0=(.10,.15,.36),k1=1.,mul=(.66,.62,.86)),badal=dict(s='badal',sun=(-.3,-.4,.9),c=(.8,.85,1.),e=.55,a=((.50,.54,.62),(.34,.34,.36)),k0=(.74,.78,.86),k1=.1,mul=(.93,.94,.99)),
        ghar_din=dict(s='din',sun=(-.55,.70,.62),c=(1.,.88,.66),e=1.9,a=((.60,.54,.52),(.40,.34,.32)),k0=(1.62,1.50,1.40),k1=.95,mul=(1,.99,.97)),ghar_shaam=dict(s='shaam',sun=(-.65,.70,.36),c=(1.,.55,.25),e=1.9,a=((.50,.36,.40),(.34,.23,.25)),k0=(1.05,.74,.74),k1=1.05,mul=(1.,.91,.86)),ghar_raat=dict(s='raat',sun=(-.4,.6,.6),c=(.4,.55,1.),e=.30,a=((.26,.20,.30),(.18,.13,.18)),k0=(.12,.16,.38),k1=1.7,mul=(.90,.82,.90)),
        khatra=dict(s='raat',sun=(-.5,-.5,.7),c=(1.,.16,.14),e=1.0,a=((.24,.05,.12),(.16,.03,.08)),k0=(.30,.07,.14),k1=.5,mul=(1.,.66,.72)),sapna=dict(s='subah',sun=(-.4,-.6,.8),c=(1.,.80,.95),e=1.2,a=((.62,.48,.72),(.46,.34,.52)),k0=(.80,.62,.92),k1=.2,mul=(1.,.94,1.)))[kind]
    P={**P,**{q:v for q,v in k.items() if q in P}};k={q:v for q,v in k.items() if q not in P};a=np.array(P['a']);h=sky(P['s'])[-40:].mean((0,1))
    L=dict(sky=sky(P['s']),lights=[dict(type='sun',pos=P['sun'],col=P['c'],e=P['e'],half=16,c=(0,0,0),phalf=6.,S=3072,S2=2048,size=.045,env=1.,chr=1.,rim=0.)],amb=a,shade=SHADE,fog=(*(h*.9),.0035 if 'ghar' not in kind else 0.,14.),lm0=[('sky',P['k0'])],lm1=[('lamps',(P['k1'],)*3)],lmk=[1]*6,em=(1.,1.,1.) if P['k1']>.5 else (.45+.5*P['k1'],)*3,ink=0,expo=1.02,sat=1.16,vig=.16,lo=(.006,.0,.014),hi=(.008,.004,-.004),bth=1.05,bloom=.30,grain=.004,mul=P['mul'],kind=kind);L.update(k);return L
class Film:
    """subclass it: people (dict), cuts [(shot name, end time)], END, LINES, and one function per shot"""
    cuts=[];END=0.;people={}
    def __init__(s):
        s.st={};s.T=dict(s.people() if callable(s.people) else s.people);s.names=list(s.T);s.cache={};s.shots=[];q=0.
        for n,e in s.cuts:s.shots.append((n,q,e));q=e
        s.setup()
    def setup(s):pass
    def stage(s,place):
        if place not in s.st:
            p=ensure(place);s.st.pop(next(iter(s.st))) if len(s.st)>2 else None;q=type('Tx',(),{})();q.tex=[np.zeros((TX,TX,4),np.uint8) for _ in range(12)];s.st[place]=st=Stage(p,people=[q]);st.slot=q.texbase
        return s.st[place]
    # ---- one picture
    def scene(s,place,cam_,light='din',actors=(),props=(),W=1920,H=1080,focus=None,ap=0.,seed=1,shadow=True,fade=1.,hide=None,contact=True,main=None):
        """cam_ = (eye, look-at, fov[, roll]) ; actors = [(name, pose, face, (x,y[,z]), heading)] ; props = results of Thing.at() / dhool() / tukde()
        heading 0 = looks along +y, pi = toward -y. Nearer people are drawn over farther ones and hide behind things in the place."""
        st=s.stage(place);L=look(light) if isinstance(light,str) else light
        if main:cam_=s.frame_head(cam_,main,actors,W,H)
        C=cam(cam_[0],cam_[1],cam_[2],W,H,roll=cam_[3] if len(cam_)>3 else 0.);s.C=C;s.heads=[]
        for a in actors:s.heads.append((a[0],*s.head_box(C,a),bool(a[1].get('kat'))))
        sun=L['lights'][0];pr=cat(*props);act=[(a if len(a)>4 else (*a,math.pi)) for a in actors];ctr=np.mean([np.r_[a[3],[0]*(3-len(a[3]))] for a in act],0) if act else np.array([0,0,0.]);sun['pc']=(float(ctr[0]),float(ctr[1]),.8);rng=max([np.hypot(*(np.asarray(a[3][:2])-ctr[:2])) for a in act] or [0]);sun['phalf']=float(min(14,max(4.,rng+3.2)));gh=[pr] if pr else []
        if shadow and act:
            d=np.asarray(sun['pos'],float);d/=np.linalg.norm(d)
            for i,a in enumerate(act[:12]):gh.append(s._caster(st,i,a,d))
        if not hasattr(st,'win'):st.win=np.abs(st.f0[:,3]-.77)<.004;st.wc=st.f0[st.win][:,:4].copy();st.on=None
        on=L['kind'] in('raat','shaam','ghar_raat','khatra','ghar_shaam')
        if st.on!=on:      # windows light up after dark
            st.f0[st.win,:4]=(1.,.62,.20,1.) if on else st.wc*[1,1,1,0];st.on=on
        if hide is not None:sv=st.f0[:,5].copy();st.hide(hide)
        rgb,dep,_=st.render(C,L,pr,ghost=cat(*gh) if gh else None,threads=s.threads,vol=False);im=st.post(rgb,dep,C,L,focus,ap,seed,fade)
        if hide is not None:st.f0[:,5]=sv;st.cache.clear()
        if contact and act:im=s._contact(im,C,act,dep,L)
        V_=[]
        for a in act:p=np.r_[a[3],[0]*(3-len(a[3]))];V_.append((project(C,p+np.array([0,0,.9]))[2],a))
        for z,a in sorted(V_,key=lambda q:-q[0]):
            if z<.12:continue
            im=s._person(im,C,a,z,dep,L,fade)
        s.dep=dep;return im
    threads=2
    def _caster(s,st,i,a,d):
        n,q,f,pos,h=a[:5];t=s.T[n];p=np.r_[pos,[0]*(3-len(pos))].astype(float)+[0,0,.95*t.size];sz=1.75*t.size;eye=p+d*60;C=cam(eye,p,math.degrees(2*math.atan(sz/60)),TX,TX);pen=Pen(TX,TX,2);t.draw(pen,C,{**q,'extra':None},f,pos,h);im=pen.array().copy();o,w,hh,lv,_=st.at.info[st.slot+i];st.at.a[o:o+im.size]=im.reshape(-1);fw=-d;r=np.cross(fw,(0,0,1));r/=np.linalg.norm(r);u=np.cross(r,fw);P=np.array([p-r*sz-u*sz,p+r*sz-u*sz,p+r*sz+u*sz,p-r*sz+u*sz]);uv=np.array([(0,1),(1,1),(1,0),(0,0)],float);T=np.array([[0,1,2],[0,2,3]]);v=np.zeros((2,3,10),'f4');v[:,:,:3]=P[T];v[:,:,5]=1;v[:,:,6:8]=uv[T];A=np.zeros((2,8),'f4');A[:,:3]=1;A[:,4]=st.slot+i;A[:,5]=1;A[:,6]=1;return v,A
    def _contact(s,im,C,act,dep,L):
        H,W=im.shape[:2];w,h=W//4,H//4;sf=cairo.ImageSurface(cairo.FORMAT_A8,w,h);c=cairo.Context(sf)
        for a in act:
            if a[1].get('air'):continue
            t=s.T[a[0]];p=np.r_[a[3],[0]*(3-len(a[3]))].astype(float);R=Rz(a[4]);hp=a[1].get('hip',(0,0,0));z=project(C,p)[2]
            if z<.3:continue
            for r,al in((.30,.30),(.20,.34)):
                for i in range(25):q=p+R@np.array([math.cos(i*.2618)*r*1.15*t.size+hp[0],math.sin(i*.2618)*r*.85*t.size+hp[1]*.5+.02,.004]);x,y,zz=project(C,q);(c.line_to if i else c.move_to)(x/4,y/4) if zz>.1 else None
                c.set_source_rgba(0,0,0,al);c.fill()
        sf.flush();m=np.ndarray((h,sf.get_stride()),np.uint8,sf.get_data())[:,:w].astype('f4')/255;ok=np.zeros((h,w),'f4');yy,xx=np.mgrid[0:h,0:w].astype('f4');dd=cv2.resize(dep,(w,h),interpolation=cv2.INTER_AREA)
        for a in act:           # only on the floor itself, not on a table standing in front
            p=np.r_[a[3],[0]*(3-len(a[3]))].astype(float);A_=[];B_=[]
            for o in((-.4,-.4),(.4,-.4),(0,.5)):
                x,y,z=project(C,p+[*o,0]);A_.append((x/4,y/4,1));B_.append(1/max(z,.05))
            try:c_=np.linalg.solve(np.array(A_),np.array(B_))
            except np.linalg.LinAlgError:continue
            pl=c_[0]*xx+c_[1]*yy+c_[2];ok=np.maximum(ok,(np.abs(dd-pl)<.05*np.abs(pl)).astype('f4'))
        m=m*ok
        if m.max()<=0:return im
        m=cv2.GaussianBlur(m,(0,0),max(1.2,W/620));m=cv2.resize(m,(W,H));ys=np.flatnonzero(m.max(1)>.004)
        if not len(ys):return im
        y0,y1=ys[0],ys[-1]+1;k=1-m[y0:y1,:,None]*np.array([.92,.90,.72],'f4');im[y0:y1]=(im[y0:y1]*k).astype(np.uint8);return im
    def _person(s,im,C,a,z,dep,L,fade=1.):
        n,q,f,pos,h=a[:5];t=s.T[n];z=z-q.get('aage',0.);H,W=im.shape[:2];mul=np.array(q.get('mul',L['mul']),'f4')*fade
        def layer(only=None):p=Pen(W,H,3);s._bk=t.draw(p,C,q,f,pos,h,only)['back'];return p.array()
        def comp(A,occ):
            al=A[...,3];ys=np.flatnonzero(al.max(1));xs=np.flatnonzero(al.max(0))
            if not len(ys):return
            y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1;q_=A[y0:y1,x0:x1].astype('f4');k=q_[...,3:]/255;co=q_[...,2::-1]
            if occ:k0=1-np.clip((dep[y0:y1,x0:x1]*z-1.010)/.007,0,1)[...,None];k=k*k0;co=co*k0
            co=co*mul;b=im[y0:y1,x0:x1];b[:]=np.clip(b*(1-k)+co,0,255).astype(np.uint8)
        comp(layer(),True)
        if q.get('desk') and not s._bk:comp(layer('arms'),False)
        return im
    # ---- framing
    def head_box(s,C,a):
        """centre x, top y, bottom y, radius of a head on the picture (fractions of the height; x of the width) and its distance"""
        t=s.T[a[0]];J=t.bones(a[1],a[3],a[4] if len(a)>4 else math.pi);x,y,z=project(C,J['head'])
        if z<.1:return 9.,9.,9.,0.,z
        r=J['kh']*C['F']/z;return x/C['W'],(y-r)/C['H'],(y+r)/C['H'],r/C['H'],z
    def frame_head(s,cam_,main,actors,W,H,top=.045,big=.80):
        """keeps the head of the main person whole: steps back if it is too large, then tilts until there is space above it"""
        a=[q for q in actors if q[0]==main][0];e,l=np.array(cam_[0],float),np.array(cam_[1],float);R=cam_[3] if len(cam_)>3 else 0.
        for _ in range(40):
            C=cam(e,l,cam_[2],W,H,roll=R);x,t,b,r,z=s.head_box(C,a)
            if r<=0:break
            if 2*r>big:v=e-l;e=e+v/np.linalg.norm(v)*z*(2*r/big-1);continue
            hi=.12 if s.T[main].hair in('kuch_nahi','spiky','afro') else .05;need=top+hi*2*r*.5
            if t<need:l=l+[0,0,(need-t)*H/C['F']*np.linalg.norm(l-e)*1.05]
            elif b>.97 and t>need+.02:l=l-[0,0,min(b-.97,t-need)*H/C['F']*np.linalg.norm(l-e)]
            else:break
        return (e,l,cam_[2],R)
    # ---- helpers for shots
    def px(s,p,W=1920):
        """screen place (in 1920 units) of a point of the last picture"""
        x,y,z=project(s.C,p);k=1920/s.C['W'];return x*k,y*k
    def headpos(s,pos,size=1.):p=np.r_[pos,[0]*(3-len(pos))].astype(float);return p+[0,0,1.39*size]
    def mouth(s,t,line=None):
        """how open the mouth is while the voice speaks (0..1), for people who talk"""
        if 'env' not in s.cache:
            try:s.cache['env']=json.load(open(os.path.join(s.dir,'awaaz.json')))
            except (OSError,AttributeError):s.cache['env']=dict(env=[],lines={})
        e=s.cache['env'];i=int(t*60)
        if line and line in e['lines'] and not e['lines'][line][0]<=t<=e['lines'][line][1]:return 0.
        return e['env'][i] if 0<=i<len(e['env']) else 0.
    def frame(s,i,W,H):
        t=i/FPS
        if not s.shots or t>=s.shots[-1][2]-1e-6:return np.zeros((H,W,3),np.uint8)
        n,a,b=[q for q in s.shots if t<q[2]-1e-6][0];s.now=t;s.t0=a;return getattr(s,n)(t-a,b-a,W,H)
def muh(a,b,k=.55):
    """heading of somebody at a who looks toward b. k=1 fully (profile), .5 three-quarter view open to the usual camera"""
    h=math.atan2(-(b[0]-a[0]),b[1]-a[1])%(2*math.pi);return math.pi+(h-math.pi)*k
def blink(t,s=0.):
    """0..1, a natural blink about every three seconds"""
    p=(t+s*1.37)%3.1;return max(0.,1-abs(p-2.6)/.075)
def ensure(place,say=print):
    """build and light a place on first use, then keep it"""
    import hashlib,importlib.util;m=importlib.import_module('sets.'+place if importlib.util.find_spec('sets.'+place) else place)
    src=open(m.__file__,'rb').read()+open(os.path.join(os.path.dirname(HERE),'sets','parts.py'),'rb').read()+open(os.path.join(HERE,'kit.py'),'rb').read()+open(os.path.join(HERE,'bake.c'),'rb').read();h=hashlib.sha1(src).hexdigest()[:10];p=os.path.join(CACHE,f'{place}-{h}')
    if not all(os.path.exists(p+x) for x in('.npz','_sky.npy','_lamps.npy')):say(f'  jagah "{place}" ban rahi hai (pehli baar, 1-3 minute)');bake.make(m.build(),p,sky=getattr(m,'SKY',(.7,.8,1.)),spp=getattr(m,'SPP',40),say=say)
    return p
