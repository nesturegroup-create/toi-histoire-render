"""The renderer: camera, lights with real shadows, painted surfaces, lens and grade."""
import ctypes,math,json,os,numpy as np,cv2
from .native import lib,ptr,CACHE,HERE
from .kit import TEX
Lb=lib();vp=ctypes.c_void_p;ci=ctypes.c_int;cf=ctypes.c_float
class SMap(ctypes.Structure): _fields_=[('m',vp),('d',vp),('S',ci),('persp',ci)]
class Scene(ctypes.Structure): _fields_=[('v0',vp),('f0',vp),('v1',vp),('f1',vp),('n0',ci),('n1',ci),('atlas',vp),('tw',vp),('lm0',vp),('lm1',vp),('lw',ci),('vp',vp),('K',vp),('eye',vp),('W',ci),('H',ci),('rgb',vp),('depth',vp),('nrm',vp),('sky',vp),('sw',ci),('sh',ci),('L',vp),('nl',ci),('maps',vp),('amb',vp),('fog',vp),('shade',vp),('lmk',vp),('refl',vp),('rw',ci),('rh',ci),('puddle',vp),('pn',ci),('wet',vp),('mirror',ci),('head',vp),('nhead',ci),('threads',ci)]
def f4(a): return np.ascontiguousarray(a,'f4')
class Atlas:
    def __init__(s): s.parts=[]; s.info=[]; s.off=0
    def add(s,im,wrap,mip=True):
        im=np.ascontiguousarray(im,np.uint8)
        if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
        h,w=im.shape[:2]; o=s.off; lv=0
        while True:
            s.parts.append(im.reshape(-1)); s.off+=im.size; lv+=1; H,W=im.shape[:2]
            if min(H,W)<=2 or lv>9 or not mip: break
            a=im[...,3:].astype('f4')/255; q=cv2.resize(np.dstack([im[...,:3]*np.maximum(a,.004),a*255]),(W//2 or 1,H//2 or 1),interpolation=cv2.INTER_AREA); im=np.dstack([q[...,:3]/np.maximum(q[...,3:]/255,.004),q[...,3:]]).clip(0,255).astype(np.uint8)
        s.info.append([o,w,h,lv,int(wrap)]); return len(s.info)-1
    def done(s): s.a=np.concatenate(s.parts); s.tw=np.array(s.info,'i4').copy()
def cam(eye,look,fov,W,H,roll=0.):
    e,l=np.array(eye,float),np.array(look,float); f=l-e; f/=np.linalg.norm(f); r=np.cross(f,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,f); c,q=math.cos(roll),math.sin(roll); r,u=r*c+u*q,u*c-r*q; F=W/2/math.tan(math.radians(fov)/2); R=np.zeros((3,4)); R[0,:3]=F*r+W/2*f; R[1,:3]=-F*u+H/2*f; R[2,:3]=f; R[:,3]=-R[:,:3]@e
    return dict(M=f4(R),K=f4(np.stack([f-r*(W/2/F)+u*(H/2/F),r/F,-u/F],1)),eye=f4(e),F=F,W=W,H=H)
def project(C,p): q=C['M'][:,:3]@np.asarray(p,float)+C['M'][:,3]; return q[0]/q[2],q[1]/q[2],q[2]
def suncam(d,c,half,S):
    d=np.array(d,float); d/=np.linalg.norm(d); f=-d; r=np.cross(f,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,f); k=S/(2*half); M=np.zeros(16); M[0:3]=r*k; M[3]=S/2-r@c*k; M[4:7]=-u*k; M[7]=S/2+u@c*k; M[8:11]=f; M[11]=60-f@c; M[12]=k; return f4(M)
def lampcam(p,look,fov,S):
    C=cam(p,look,fov,S,S); M=np.zeros(16); M[:12]=C['M'].ravel(); M[12]=C['F']; return f4(M)
# ---- painted surfaces
REP = dict(flat=1, plaster=.5, brick=.8, wood=1., concrete=.5, paver=.625, asphalt=.3, tile=.83, metal=1, leaf=.9, cloth=2., bark=1.2)      # repeats per metre
def tnoise(n, f, seed, oct=4, ax=(1, 1)):
    r = np.random.default_rng(seed); y = np.zeros((n, n)); a = 1.
    for o in range(oct):
        g = r.random((max(1, int(f * ax[1])) << o, max(1, int(f * ax[0])) << o)); h, w = g.shape; q = np.pad(g, 2, mode='wrap'); z = cv2.resize(q, None, fx=n / w, fy=n / h, interpolation=cv2.INTER_CUBIC); cy, cx = 2 * n // h, 2 * n // w; y += a * (z[cy:cy + n, cx:cx + n] - .5); a *= .5
    return y
def make(name, n=512):
    I = np.ones((n, n, 3)); N = lambda *a, **k: tnoise(n, *a, **k)[..., None]; v, u = np.mgrid[0:n, 0:n] / n
    if name == 'plaster': I *= 1 + .035 * N(4, 1) + .035 * N(48, 2, 2)
    elif name == 'concrete': I *= 1 + .13 * N(5, 3) + .07 * N(64, 4, 2)
    elif name == 'asphalt':
        I *= 1 + .16 * N(4, 5) + .16 * N(96, 6, 2); c = np.abs(tnoise(n, 3, 17, 3)); 
    elif name in ('paver', 'tile', 'brick'):
        nx, ny, g = dict(paver=(4, 8, .035), tile=(2, 2, .012), brick=(4, 12, .05))[name]; r = np.random.default_rng(4); row = np.floor(v * ny).astype(int); uu = u * nx + (row % 2) * .5 * (name != 'tile'); cl = np.floor(uu).astype(int) % nx; J = r.uniform(.88, 1.08, (ny, nx))[row, cl]; fx, fy = uu % 1, v * ny % 1; asp = nx / ny; e = np.minimum(np.minimum(fx, 1 - fx) / asp if asp < 1 else np.minimum(fx, 1 - fx), np.minimum(fy, 1 - fy)); m = np.clip((e - g) / .05, 0, 1); I = (J * (.62 + .38 * m))[..., None] * I * (1 + .1 * N(12, 8))
    elif name == 'wood': g = tnoise(n, 1, 9, 5, (2, 24)); I *= (1 + .22 * g + .08 * np.sin(2 * np.pi * (v * 9 + g * 1.4)))[..., None]
    elif name == 'bark': g = tnoise(n, 1, 10, 5, (18, 2)); I *= (1 + .5 * g)[..., None]
    elif name == 'leaf': g = tnoise(n, 14, 11, 3); I *= (1 + .55 * g)[..., None] * np.array([1.0, 1.0, .9])
    elif name == 'cloth': I *= (1 + .05 * np.sin(u * 2 * np.pi * 64) * np.sin(v * 2 * np.pi * 64))[..., None] * (1 + .06 * N(6, 12))
    elif name == 'metal': I *= 1 + .1 * N(6, 13)
    return np.clip(I * .93 * 255, 0, 255).astype(np.uint8)
class Stage:
    """one place + every character's pictures in one atlas"""
    def __init__(s,path,people=()):
        z=np.load(path+'.npz');pos=z['pos'];n=len(pos);nor=np.empty((n*3,3),'f4');p2=np.ascontiguousarray(pos.reshape(-1,3));Lb.normals(ptr(p2),n*3,cf(math.cos(math.radians(42))),ptr(nor));s.v0=np.zeros((n,3,10),'f4');s.v0[...,:3]=pos;s.v0[...,3:6]=nor.reshape(n,3,3);u1=z['uv1'].copy();t=z['tex'].astype(int);s.v0[...,8:]=z['uv2'];s.path=path
        for i,q in enumerate(TEX):u1[t==i]*=REP[q]
        s.v0[...,6:8]=u1;s.at=Atlas()
        for q in TEX:s.at.add(make(q)[...,:3] if q!='flat' else np.full((8,8,3),255,np.uint8),1)
        for p in people:
            p.texbase=len(s.at.info);[s.at.add(q,0) for q in p.tex]
        s.at.done();f=np.zeros((n,8),'f4');f[:,:3]=z['col'];f[:,3]=z['em'];f[:,4]=t;fl=np.cross(pos[:,1]-pos[:,0],pos[:,2]-pos[:,0]);fl/=np.linalg.norm(fl,axis=1,keepdims=True)+1e-12;c=z['col'];ce=pos.mean(1);ground=(fl[:,2]>.9)&(pos[:,:,2].max(1)<.2)&np.isin(t,[TEX.index(q) for q in('asphalt','paver','concrete')]);f[ground,5]=6
        leaf=(t==0)&(c[:,1]>c[:,0]*1.25)&(c[:,1]>c[:,2]*1.6)&(np.linalg.norm(pos.max(1)-pos.min(1),axis=1)<.4)&(pos[:,:,2].min(1)>1.);f[leaf,5]=7;hot=f[:,3]>10;f[hot,3]=1.;f[hot,:3]=(1.35,.80,.34);s.f0=f;s.n0=n
        r=np.random.default_rng(3);y=np.zeros((512,512));a=1.
        for o in range(6):g=r.random((4<<o,4<<o));y+=a*cv2.resize(np.tile(g,(3,3)),(1536,1536),interpolation=cv2.INTER_CUBIC)[512:1024,512:1024];a*=.55
        y=(y-y.min())/(y.max()-y.min());s.pud=f4(y);s.lm={};s.cache={}
    def hide(s,test):
        """switch off parts of the place: test(centre xyz array, colour array) -> mask"""
        s.f0[test(s.v0[:,:,:3].mean(1),s.f0[:,:3]),5]=-1;s.cache.clear()
    def settex(s,c,i,im):
        """swap a character picture (a face, for example)"""
        k=c.texbase+i;o,w,h,lv,wr=s.at.info[k];im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
        while True:
            H,W=im.shape[:2];s.at.a[o:o+im.size]=im.reshape(-1);o+=im.size;lv-=1
            if lv<=0:break
            im=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA)
    def load_lm(s,name,sig=1.6):
        if name in s.lm: return s.lm[name]
        sm=f'{s.path}_{name}.smooth.npy'
        if os.path.exists(sm): s.lm[name]=np.load(sm).astype('f4'); return s.lm[name]
        if not os.path.exists(f'{s.path}_{name}.npy'): print('light map missing:',name); return np.zeros((2048,2048,3),'f4')+(.05 if name.endswith('_a') else 0)
        a=np.load(f'{s.path}_{name}.npy').astype('f4'); lit=a[a.sum(2)>1e-6]; a=np.minimum(a,np.percentile(lit,98.5,axis=0)*1.6+1e-5) if len(lit) else a; m=(a.sum(2)>1e-6).astype('f4'); num,den=cv2.GaussianBlur(a*m[...,None],(0,0),sig),cv2.GaussianBlur(m,(0,0),sig); b=num/np.maximum(den,1e-4)[...,None]; b[den<1e-3]=0
        for _ in range(6): mm=(b.sum(2)>1e-6).astype('f4'); k=cv2.blur(mm,(5,5)); q=cv2.blur(b*mm[...,None],(5,5)); b=np.where(mm[...,None]>0,b,q/np.maximum(k,1e-4)[...,None])
        s.lm[name]=b.astype('f4').copy(); np.save(sm+f'.{os.getpid()}.npy',b.astype('f2')); os.replace(sm+f'.{os.getpid()}.npy',sm); return s.lm[name]
    def lightmap(s,mix): 
        k=json.dumps(mix)
        if k not in s.lm: s.lm[k]=f4(sum(s.load_lm(n)*np.array(c,'f4') for n,c in mix)) if mix else np.zeros((2048,2048,3),'f4')
        return s.lm[k]
    def shadow(s,L,casters):
        """casters: {'set':verts/attrs seen by the set, 'own': seen by people}"""
        if L.get('nosh'): return [None]*3
        S=L.get('S',4096); key=json.dumps([L['type'],L['pos'],L.get('look'),L.get('half'),L.get('fov'),S,L.get('c')])
        if L['type']=='sun': M=suncam(L['pos'],np.array(L['c'],float),L['half'],S); per=0
        else: M=lampcam(L['pos'],L['look'],L.get('fov',120),S); per=1
        if key not in s.cache:
            if len(s.cache)>8: s.cache.clear()
            d=np.empty((S,S),'f4'); Lb.depthmap(ptr(s.v0),ptr(s.f0),s.n0,ptr(M),S,per,ptr(d),1,None,None); s.cache[key]=d
        out=[None if L.get('self') else (M,s.cache[key],S,per)]
        for k in ('set','own'):
            q=casters.get(k)
            if q is None: out.append(None); continue
            if k=='set' and L.get('env',1)<=0 and not L.get('vol'): out.append(None); continue
            if k=='own' and casters.get('set') is q and out[1] is not None: out.append(out[1]); continue
            c=np.array(L.get('pc',L.get('c',L.get('look'))),float); S2=L.get('S2',2048)
            if per: M2=lampcam(L['pos'],L.get('plook',L['look']),L.get('pfov',L.get('fov',120)),S2)
            else: M2=suncam(L['pos'],c,L.get('phalf',2.2),S2)
            d=np.empty((S2,S2),'f4'); Lb.depthmap(ptr(q[0]),ptr(q[1]),len(q[0]),ptr(M2),S2,per,ptr(d),1,ptr(s.at.a),ptr(s.at.tw)); out.append((M2,d,S2,per))
        return out
    def render(s,C,look,people,ghost=None,own=None,wet_refl=True,threads=2,small=False,vol=True,seed=0):
        """people: (verts, attrs) drawn and lit; ghost: what the set sees as shadow caster (default: the same people)"""
        keep=[]; Ls=look['lights']; La=np.zeros((max(1,len(Ls)),20),'f4'); mp=(SMap*(3*max(1,len(Ls))))(); cs=dict(set=ghost if ghost is not None else people,own=own if own is not None else people)
        for i,l in enumerate(Ls):
            e=l.get('e',1.); La[i,:8]=(0 if l['type']=='sun' else 1,*(np.array(l['pos'],float)/np.linalg.norm(l['pos']) if l['type']=='sun' else l['pos']),*(np.array(l['col'])*e),l.get('fall',0)); ax=np.array(l.get('axis',(0,0,-1)),float); ax/=np.linalg.norm(ax); La[i,8:11]=ax; La[i,11]=math.cos(math.radians(l['cone'][0])) if 'cone' in l else 0; La[i,12]=math.cos(math.radians(l['cone'][1])) if 'cone' in l else -2; La[i,13]=l.get('size',.05); La[i,14]=l.get('env',1.); La[i,15]=l.get('chr',1.); La[i,16]=l.get('rim',0.); La[i,17]=l.get('vol',0.)
            for k,q in enumerate(s.shadow(l,cs)):
                if q is None: continue
                keep.append(q); mp[3*i+k]=SMap(ptr(q[0]),ptr(q[1]),q[2],q[3])
        v1,f1=(f4(people[0]),f4(people[1])) if people is not None else (np.zeros((0,3,10),'f4'),np.zeros((0,8),'f4')); A={k:f4(np.array(look[k]).ravel()) for k in ('amb','fog','shade','lmk')}; wet=f4([look.get('wet',0),look.get('pud',.62),*look.get('em',(1,1,1)),0,0,0]); lm0=s.lightmap(look['lm0']); lm1=s.lightmap(look['lm1']); sky=look['sky']; keep+=[v1,f1,A,wet]
        def go(W,H,C,mirror,refl):
            rgb=np.empty((H,W,3),'f4'); dep=np.empty((H,W),'f4'); nr=np.empty((H,W,4),'i1'); S=Scene(ptr(s.v0),ptr(s.f0),ptr(v1),ptr(f1),s.n0,len(v1),ptr(s.at.a),ptr(s.at.tw),ptr(lm0),ptr(lm1),lm0.shape[0],ptr(C['M']),ptr(C['K']),ptr(C['eye']),W,H,ptr(rgb),ptr(dep),ptr(nr),ptr(sky),sky.shape[1],sky.shape[0],ptr(La),len(Ls),ctypes.cast(mp,vp),ptr(A['amb']),ptr(A['fog']),ptr(A['shade']),ptr(A['lmk']),ptr(refl),refl.shape[1] if refl is not None else 0,refl.shape[0] if refl is not None else 0,ptr(s.pud),512,ptr(wet),mirror,None,0,threads); Lb.cine(ctypes.byref(S)); return rgb,dep,nr,S
        W,H=C['W'],C['H']; refl=None
        if look.get('wet',0)>0 and wet_refl:
            w,h=W//4,H//4; k=w/W; Cm=dict(M=C['M'].copy(),K=C['K'].copy(),eye=C['eye']); Cm['M'][:2]*=k; Cm['K'][:,1:]/=k; refl=go(w,h,Cm,1,None)[0]
        rgb,dep,nr,S=go(W,H,C,0,refl)
        if look.get('ink',.6)>0: Lb.ink(ptr(dep),ptr(nr),W,H,max(1,round(W/2300)),cf(look.get('ink',.6)),ptr(rgb))
        if vol and look.get('dens',0)>0:
            w,h=W//6,H//6; dd=cv2.resize(dep,(w,h),interpolation=cv2.INTER_AREA); o=np.empty((h,w,3),'f4'); ds=f4(dd); Lb.volume(ctypes.byref(S),ptr(ds),w,h,cf(look['dens']),cf(seed*5.588238),ptr(o)); o=cv2.GaussianBlur(o,(0,0),w/260); rgb+=cv2.resize(o,(W,H),interpolation=cv2.INTER_LINEAR)
        return rgb,dep,nr
    def post(s,rgb,dep,C,look,focus=None,ap=0.,seed=1,fade=1.):
        """lens blur, glow, grade"""
        H,W=dep.shape; k=W/3840
        if ap>0 and focus:
            coc=(1/focus-dep)*ap*W         # + = behind, - = in front (pixels radius)
            f2=2; w,h=W//f2,H//f2; sm=cv2.resize(rgb,(w,h),interpolation=cv2.INTER_AREA); cs=cv2.resize(coc,(w,h),interpolation=cv2.INTER_AREA)/f2; mx=max(1.,min(float(np.percentile(np.abs(cs),99.8)),26*k*2/f2*2)); out=rgb
            def disc(r): q=int(math.ceil(r)); y,x=np.mgrid[-q:q+1,-q:q+1]; d=np.clip(r+.5-np.hypot(x,y),0,1); return (d/d.sum()).astype('f4')
            B=np.clip(cs,0,mx); lv=[mx*.33,mx*.66,mx]; acc=sm; prev=0.
            for r in lv:
                if r<.7: continue
                m=np.clip((B-prev*.5)/(max(r*.5,.5)),0,1); K=disc(r); a=cv2.filter2D(sm*m[...,None],-1,K); b=cv2.filter2D(m,-1,K); bl=a/np.maximum(b,1e-3)[...,None]; t=np.clip((B-prev)/(r-prev),0,1)*(b>.02); acc=acc+(bl-acc)*t[...,None]; prev=r
            t=cv2.resize(np.clip((B-.35)/.8,0,1),(W,H),interpolation=cv2.INTER_LINEAR); out=rgb+(cv2.resize(acc,(W,H),interpolation=cv2.INTER_CUBIC)-rgb)*t[...,None]
            Nn=np.clip(-cs,0,mx)
            if Nn.max()>1:
                m=np.clip(Nn/1.5,0,1); r=float(np.percentile(Nn[Nn>0],90)); K=disc(max(1.5,min(r,mx))); s2=cv2.resize(out,(w,h),interpolation=cv2.INTER_AREA); a=cv2.filter2D(s2*m[...,None],-1,K); b=cv2.filter2D(m,-1,K); bl=a/np.maximum(b,1e-3)[...,None]; t=cv2.resize(np.clip(b*1.25,0,1),(W,H)); out=out+(cv2.resize(bl,(W,H),interpolation=cv2.INTER_LINEAR)-out)*t[...,None]
            rgb=out
        w,h=W//4,H//4; b=cv2.resize(rgb,(w,h),interpolation=cv2.INTER_AREA); th=look.get('bth',.9); l=b.max(2,keepdims=True); b=np.minimum(b*np.clip((l-th)/(l+1e-6),0,1),5); g=np.zeros_like(b); cur=b
        for i,(sg,a) in enumerate(((3,.40),(9,.32),(27,.28))): q=cv2.GaussianBlur(cv2.resize(cur,(w//4,h//4),interpolation=cv2.INTER_AREA) if i else cur,(0,0),sg*k*4/(4 if i else 1)); g+=a*(cv2.resize(q,(w,h),interpolation=cv2.INTER_LINEAR) if i else q)
        rgb=rgb+cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)*look.get('bloom',.8)
        out=np.empty((H,W,3),np.uint8); G=f4([look.get('vig',.35),look.get('expo',1.)*fade,look.get('sat',1.08),*look.get('lo',(0,0,0)),*look.get('hi',(0,0,0)),look.get('grain',.022)]); rgb=f4(rgb); Lb.grade(ptr(rgb),W,H,ptr(G),seed,ptr(out)); return out
def skydome(top,mid,hor,cloud=None,sun=None,stars=0,moon=None,w=2048,h=512):
    el=(1-np.arange(h)/(h-1))*1.3; e=np.clip(el/1.2,0,1)[:,None,None]; I=np.array(hor)*(1-e)**3+np.array(mid)*3*(1-e)**2*e**.8*.55+np.array(top)*np.clip(1-(1-e)**2,0,1); I=np.repeat(I,w,1)
    if cloud:
        f=sum(cv2.resize(np.pad(np.random.default_rng(q+5).random((5<<q,12<<q)),((0,0),(0,0))),(w,h),interpolation=cv2.INTER_CUBIC)*.52**q for q in range(6))/2.05; m=np.clip((f-.52)/.12,0,1)*np.clip(el/.12,0,1)[:,None]*np.clip((1.1-el)/.5,0,1)[:,None]; I=I*(1-.8*m[...,None])+np.array(cloud)*(.55+.45*np.clip((f-.5)/.2,0,1))[...,None]*.8*m[...,None]
    az=np.arange(w)/w*2*np.pi
    def disc(d,col,r,gl): 
        d=np.array(d,float)/np.linalg.norm(d); X=np.cos(el)[:,None]*np.cos(az); Y=np.cos(el)[:,None]*np.sin(az); Z=np.sin(el)[:,None]; c=np.arccos(np.clip(X*d[0]+Y*d[1]+Z*d[2],-1,1)); return (np.clip((r-c)/.004+.5,0,1)*3+gl*np.exp(-c*7))[...,None]*np.array(col)
    if stars:
        r=np.random.default_rng(2)
        for _ in range(stars): y=int(r.integers(int(h*.75))); x=int(r.integers(w)); I[y,x]+=r.uniform(.3,1.2)
    if sun: I=I+disc(*sun)
    if moon: I=I+disc(*moon)
    return f4(I)
