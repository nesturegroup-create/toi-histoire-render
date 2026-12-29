"""Sound: real effects, made effects, instruments, raag-based score, final mix. Times are in seconds of the film."""
import os,re,io,json,math,subprocess,shutil,hashlib,numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
from .native import CACHE,HERE
R=48000;AST=os.path.join(os.path.dirname(os.path.dirname(HERE)),'assets')
def ff():
    p=shutil.which('ffmpeg')
    if p:return p
    import imageio_ffmpeg;return imageio_ffmpeg.get_ffmpeg_exe()
def decode(src,af=None,ch=1,sr=R):
    """any sound file (path or bytes) -> float array"""
    b=isinstance(src,(bytes,bytearray));r=subprocess.run([ff(),'-v','error','-i','-' if b else src]+(['-af',af] if af else [])+['-ac',str(ch),'-ar',str(sr),'-f','f32le','-'],input=src if b else None,capture_output=True)
    if r.returncode:raise RuntimeError('awaaz file nahi khuli: '+r.stderr.decode()[-200:])
    x=np.frombuffer(r.stdout,'f4').astype(float);return x.copy() if ch==1 else x.reshape(-1,ch).T.copy()
class Pack:
    def __init__(s,f):
        s.f=f;s.b=open(os.path.join(AST,f),'rb').read();k=int.from_bytes(s.b[:4],'little');s.ix=json.loads(s.b[4:4+k]);s.o=4+k;s.names=sorted(s.ix);s.c={};s.h=hashlib.sha1(('v1'+f+str(os.path.getsize(os.path.join(AST,f)))).encode()).hexdigest()[:8]
    def __call__(s,n):
        if n not in s.c:
            d=os.path.join(CACHE,'pcm-'+s.h);p=os.path.join(d,n+'.npy')
            if os.path.exists(p):s.c[n]=np.load(p).astype(float)
            else:os.makedirs(d,exist_ok=True);a,l=s.ix[n];x=decode(s.b[s.o+a:s.o+a+l]);np.save(p+'.tmp.npy',x.astype('f4'));os.replace(p+'.tmp.npy',p);s.c[n]=x
        return s.c[n]
_p={}
def pack(f):
    if f not in _p:_p[f]=Pack(f)
    return _p[f]
def F(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,'hp',fs=R,output='sos'),x)
    if hi:x=sosfilt(butter(o,hi,'lp',fs=R,output='sos'),x)
    return x
def names(word=''):return [n for n in pack('sfx.pack').names if word in n]
_s={}
def S(n,k=1.,lo=None,hi=None,cut=None):
    """one ready sound. k = speed (below 1 is deeper), lo/hi = keep this band, cut = seconds. A missing number falls back to its family."""
    P=pack('sfx.pack')
    if n not in P.names:
        b,i=re.match(r'(.*?)[-_]?(\d*)$',n).groups();q=[x for x in P.names if re.fullmatch(re.escape(b)+r'[-_]?\d*',x)]
        if not q:raise KeyError(f"'{n}' naam ki awaaz nahi hai. Milte-julte: {[x for x in P.names if b[:4] in x][:12]}")
        n=q[int(i or 0)%len(q)]
    if n not in _s:x=P(n);i=np.flatnonzero(np.abs(x)>.02*np.abs(x).max());_s[n]=x[max(0,i[0]-60):i[-1]+1]/np.abs(x).max()
    x=_s[n];x=np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x) if k!=1 else x.copy()
    if lo or hi:x=F(x,lo,hi);x/=np.abs(x).max()+1e-9
    if cut:x=x[:int(cut*R)];m=min(len(x),int(.03*R));x[-m:]*=np.linspace(1,0,m)
    return x
# ------------------------------------------------------------------ made sounds
tt=lambda s:np.arange(int(s*R))/R
_rg=np.random.default_rng(5)
def noise(s,lo,hi):x=F(_rg.normal(size=int(s*R)),lo,hi);return x/np.abs(x).max()
def whoosh(s,f0,f1,peak=.6,seed=0):
    """moving band of air, loudest at peak (0..1)"""
    n=int(s*R);t=np.linspace(0,1,n);x=np.random.default_rng(seed).normal(size=n);o=np.zeros(n);B=512;f=f0*(f1/f0)**t;st=np.zeros((1,2))
    for i in range(0,n,B):c=f[i];so=butter(1,[c*.6,min(c*1.7,R*.45)],'bp',fs=R,output='sos');o[i:i+B],st=sosfilt(so,x[i:i+B],zi=st)
    o*=np.where(t<peak,(t/peak)**2.2,((1-t)/(1-peak))**1.4);return o/np.abs(o).max()
def ring(f,s,d,seed=1):
    """struck stone or metal"""
    r=np.random.default_rng(seed);t=tt(s);x=sum(a*np.sin(2*np.pi*f*k*t+r.uniform(0,6))*np.exp(-t*d*(1+.35*i)) for i,(k,a) in enumerate(((1,1),(1.283,.7),(2.09,.6),(2.76,.45),(3.53,.4),(4.18,.3),(5.4,.2))));return x/np.abs(x).max()
def sub(f0,f1,s,d):t=tt(s);f=f1+(f0-f1)*np.exp(-t*14);return np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*d)
def click(s=.004):return noise(s,1500,9000)
def slide(f0,f1,s):f=np.linspace(f0,f1,int(s*R));return np.sin(2*np.pi*np.cumsum(f)/R)*np.hanning(len(f))
# ------------------------------------------------------------------ drums and drone
def dayan(k='na',g=1.):
    t=tt(.5);f=294;M={'na':((1,.5,9),(2,1,11),(3,.8,12),(4,.5,15),(5,.35,18)),'tin':((1,1,6),(2,.6,8),(3,.3,10),(4,.15,14)),'te':((1.3,.3,60),(2.7,.4,70),(3.9,.3,80))}[k];x=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*d) for m,a,d in M);x[:240]+=noise(.005,900,8000)*.6;return x/np.abs(x).max()*g
def bayan(up=1.,g=1.):t=tt(.75);f=72*(1+.55*up*(1-np.exp(-t*9)));x=np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*5)+.35*np.sin(4*np.pi*np.cumsum(f)/R)*np.exp(-t*9);x[:480]+=noise(.01,120,1500)*.5;return x/np.abs(x).max()*g
def dhol(low=1,g=1.):
    t=tt(.6)
    if low:x=np.sin(2*np.pi*np.cumsum(62+58*np.exp(-t*30))/R)*np.exp(-t*8)+.5*np.sin(2*np.pi*np.cumsum(118+60*np.exp(-t*30))/R)*np.exp(-t*13);x[:1200]+=noise(.025,200,2600)*.7*np.linspace(1,0,1200)
    else:x=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((330,1,24),(560,.7,30),(870,.5,36)));x[:900]+=noise(900/R,1200,9000)*1.1*np.linspace(1,0,900)
    return x/np.abs(x).max()*g
def manjira(g=1.):return ring(2900,.5,9,7)*g
def ghungroo(g=1.,seed=0):
    r=np.random.default_rng(seed);o=np.zeros(int(.35*R))
    for _ in range(14):x=ring(r.uniform(4200,7200),.12,38,int(r.integers(99)));i=int(r.exponential(.05)*R);o[i:i+len(x)]+=(x*r.uniform(.3,1))[:len(o)-i] if i<len(o) else 0
    return o/np.abs(o).max()*g
def tanpura(s,f=73.42):
    t=tt(s);o=np.zeros(len(t))
    for m,t0 in((1.5,0.),(2,.75),(2,1.5),(1,2.25)):
        for rep in range(int(s/3)+2):
            u=t-t0-rep*3.;w=(u>0)&(u<7)
            if not w.any():continue
            v=u[w];x=np.zeros(len(v))
            for h in range(1,26):x+=np.sin(2*np.pi*f*m*h*v+h*h*.2)*np.exp(-((h-(3+13*np.exp(-v*.9)))/5.)**2)/h**.35
            o[w]+=x*np.exp(-v*.75)*(1-np.exp(-v*90))
    return o/np.abs(o).max()
def ir(sec,hi,pre,seed):
    r=np.random.default_rng(seed);n=int(sec*R);t=np.arange(n)/R;y=np.stack([F(r.normal(size=n),160,hi)*np.exp(-6.5*t/sec) for _ in range(2)]);y=np.concatenate([np.zeros((2,int(pre*R))),y],1);return y/np.sqrt((y**2).sum(1,keepdims=True))
YARD=ir(.8,5000,.014,1);HALL=ir(2.4,2600,.03,2)
class Bus:
    def __init__(s,end):s.N=int(end*R);s.d=np.zeros((2,s.N));s.y=np.zeros(s.N);s.h=np.zeros(s.N)
    def put(s,x,t,g=1.,pan=0.,rv=.15,big=0.,fi=0.,fo=0.):
        """x at time t, gain g, pan -1..1, rv = open-yard echo, big = large hall"""
        x=np.asarray(x,float)*g;i=int(round(t*R))
        if fi:n=min(len(x),int(fi*R));x[:n]*=np.linspace(0,1,n)**1.5
        if fo:n=min(len(x),int(fo*R));x[-n:]*=np.linspace(1,0,n)**1.5
        if i<0:x=x[-i:];i=0
        x=x[:max(0,s.N-i)];a=(pan+1)*np.pi/4;j=i+len(x)
        if len(x):s.d[0,i:j]+=x*np.cos(a)*1.414;s.d[1,i:j]+=x*np.sin(a)*1.414;s.y[i:j]+=x*rv;s.h[i:j]+=x*big
    def out(s,a=.5,b=.6):return s.d+a*np.stack([fftconvolve(s.y,YARD[c])[:s.N] for c in(0,1)])+b*np.stack([fftconvolve(s.h,HALL[c])[:s.N] for c in(0,1)])
# ------------------------------------------------------------------ effects for a film
STEP=dict(mitti='footstep_grass',pakka='footstep_concrete',lakdi='footstep_wood',ghaas='footstep_grass',kapda='footstep_carpet')
class Effects:
    """def sound(A): A('door_...',t,g) and the helpers below"""
    def __init__(s,end):s.B=Bus(end);s.end=end;s.hushes=[];s.log=[];s.rg=np.random.default_rng(4)
    def __call__(s,name,t,g=.5,pan=0.,k=1.,lo=None,hi=None,cut=None,rv=.15,big=0.,fi=0.,fo=0.):s.log.append((round(float(t),2),name if isinstance(name,str) else 'bana'));s.B.put(S(name,k,lo,hi,cut) if isinstance(name,str) else name,t,g,pan,rv,big,fi,fo)
    def to(s,name,t,g=.5,pan=0.,k=1.,**q):x=S(name,k);s.B.put(x,t-len(x)/R,g,pan,q.get('rv',.1),q.get('big',.2))      # ends exactly at t
    def whoosh(s,t,dur=.4,f0=300,f1=2400,peak=.6,g=.4,pan=0.,rv=.1,big=.1,seed=1):s.B.put(whoosh(dur,f0,f1,peak,seed),t,g,pan,rv,big)
    def ring(s,t,f=330,dur=1.5,d=3.,g=.2,pan=0.,big=.4):s.B.put(ring(f,dur,d,int(f)%50),t,g,pan,.1,big)
    def sub(s,t,f0=90,f1=40,dur=.8,d=5,g=.5):s.B.put(sub(f0,f1,dur,d),t,g,0,0,.2)
    def slide(s,t,f0,f1,dur,g=.06,pan=0.):s.B.put(slide(f0,f1,dur),t,g,pan,.2)
    def amb(s,n,t0,t1,g=.06,pan=0.,lo=None,hi=None):
        """a bed under the scene: crickets-1, crowd-1, wind-2, rain-1, forest-1, bird-1, traffic-1, water_flow-1, campfire-1"""
        x=S(n,1.,lo,hi);m=int((t1-t0)*R);c=min(len(x)//4,int(.4*R));y=np.zeros(m+len(x));i=0;w=np.ones(len(x));w[:c]=np.linspace(0,1,c)**.5;w[-c:]=np.linspace(1,0,c)**.5
        while i<m:y[i:i+len(x)]+=x*w;i+=len(x)-c
        s.B.put(y[:m],t0,g,pan,.1,.05,fi=.15,fo=.12)
    def steps(s,times,ground='mitti',g=.3,pan=0.,k=1.):
        for i,a in enumerate(times):s.B.put(S(f'{STEP[ground]}_{i%4:03d}',k*s.rg.uniform(.94,1.06)),a,g*s.rg.uniform(.85,1.1),pan,.15)
    def cloth(s,t,g=.2,pan=0.):s.B.put(S(f'cloth{1+int(t*7)%4}'),t,g,pan,.1)
    def blow(s,t,g=1.,big=1.,hush=.20):
        """a heavy hit, with a short silence just before it"""
        P=s.B.put;P(S('ground_slam-1'),t,.9*g,0,.2,.35*big);P(S('impactPunch_heavy_000'),t,.8*g,0,.1,.2);P(sub(150,38,1.1,4.2),t,.95*g,0,0,.15);P(S('explosionCrunch_001',.75,None,3500),t,.50*g,0,.1,.4*big);P(click(),t,.6*g);P(S('boom-hit-soft'),t,.7*g,0,.1,.4*big)
        if hush:s.hush(t,hush)
    def hush(s,t,d=.20):s.hushes.append((t-d,t-.004))
    def shards(s,t,g=.6,pan=0.,n=22):
        """clay or glass breaking and raining down"""
        P=s.B.put;[P(S(q,k),t+d,a*g,pan+p,.25,.1) for q,k,d,a,p in(('impactPlate_heavy_000',.62,0,1.,0),('impactPlate_heavy_002',.55,.03,.9,-.2),('porcelain-1',.7,.01,.9,-.1),('porcelain-3',.62,.08,.8,.1),('impactPlate_medium_001',.7,.16,.6,.2),('impactPlate_light_002',.8,.42,.4,.3))]
        for _ in range(n):P(S(f'impactPlate_light_00{s.rg.integers(4)}',s.rg.uniform(.8,1.5)),t+.15+s.rg.exponential(.32),g*s.rg.uniform(.06,.24),float(np.clip(pan+s.rg.uniform(-.5,.5),-1,1)),.25)
    def debris(s,t,g=.12,n=20):
        for _ in range(n):s.B.put(S(f'footstep_concrete_00{s.rg.integers(4)}',s.rg.uniform(1.4,2.3),500),t+s.rg.uniform(0,.85)**1.2,g*s.rg.uniform(.4,1.2),s.rg.uniform(-.6,.6),.2)
    def chalk(s,a,b,g=.16):
        n=int((b-a)*R);r=s.rg;x=F(r.normal(size=n),1700,7500);x*=.45+.55*np.abs(np.sin(np.cumsum(9+5*np.interp(np.arange(n),np.linspace(0,n,40),r.random(40)))/R*np.pi));x/=np.abs(x).max();s.B.put(x,a,g,r.uniform(-.25,.25),.12,0,fi=.012,fo=.02);s.B.put(S('scratch-3',1.5,1200,8000)[:n],a,g*.9,0,.1,fo=.02);s.B.put(click(),a,g*.9)
    def heart(s,t0,t1,bpm0=70,bpm1=110,g=.6):
        t=t0
        while t<t1:s.B.put(sub(95,46,.5,9),t,g,0,.05,.2);s.B.put(sub(80,42,.5,10),t+.17,g*.65,0,.05,.12);t+=60/(bpm0+(bpm1-bpm0)*(t-t0)/(t1-t0))
# ------------------------------------------------------------------ score
RAAG=dict(bhairav=(0,1,4,5,7,8,11),bhairavi=(0,1,3,5,7,8,10),todi=(0,1,3,6,7,8,11),yaman=(0,2,4,6,7,9,11),kafi=(0,2,3,5,7,9,10),khamaj=(0,2,4,5,7,9,10),bhupali=(0,2,4,7,9),malkauns=(0,3,5,8,10),bilawal=(0,2,4,5,7,9,11))
WIDE=dict(trem=1,strings=1,cello=.6,choir=1,brass=.5,harmonium=.3);SUST={'trem','strings','cello','brass','shehnai','bansuri','harmonium','choir','bassoon','clarinet'}
PAN=dict(santoor=.25,pizz=-.2,bansuri=.1,shehnai=-.1,sitar=.2,piano=-.1,musicbox=.3,bassoon=-.25,clarinet=.25,guitar=-.2,marimba=.25,taiko=-.05,brass=.1,cello=-.15)
class Music:
    """def music(M): notes by hand (M.n), motifs in the film's raag (M.motif) and ready beds (M.bed)"""
    def __init__(s,end,raag='bhairav',sa=50,tempo=100,motif=None,seed='kahani'):
        s.end=end;s.N=int(end*R);s.y=np.zeros((2,s.N));s.B=Bus(end);s.sc=RAAG[raag];s.sa=sa;s.b=60/tempo;s.r=np.random.default_rng(int(hashlib.sha1(seed.encode()).hexdigest()[:8],16));s.stops=[];s.lv=[];s.P=pack('notes.pack');s.k={}
        for q in s.P.names:a,b=q.rsplit('_',1);s.k.setdefault(a,[]).append(int(b))
        s.tune=motif or s._tune()
    def _tune(s):
        """an own small tune: (degree, beats) ; stepwise, one leap, comes home"""
        d=[0];n=6
        while len(d)<n:st=s.r.choice([-2,-1,1,1,2,3]);q=d[-1]+int(st);d.append(int(np.clip(q,-2,7)))
        d[-1]=0 if s.r.random()<.6 else 4;return [(q,float(l)) for q,l in zip(d,s.r.permutation([1,.5,.5,1,1.5,1.5]))]
    def p(s,deg,oct=0):
        """scale degree -> pitch; degree len(scale) is the next sa"""
        n=len(s.sc);return s.sa+12*(oct+deg//n)+s.sc[deg%n]
    def n(s,inst,t,l,pitch,vel=70,pan=None,g=1.):
        """one note: instrument, start, length (s), midi pitch (50 = D), strength 1..127. instruments: s.k.keys()"""
        if t>=s.end or l<=0:return
        q=min(s.k[inst],key=lambda a:abs(a-pitch));x=s.P(f'{inst}_{q}');k=2**((pitch-q)/12);L=int((l+(.16 if inst in SUST else .45))*R);pn=PAN.get(inst,0) if pan is None else pan;w=WIDE.get(inst,0)
        for ch in(0,1):
            dt=(1+(.0032 if ch else -.0032)*w)*k;pos=np.arange(L)*dt
            if inst in SUST:      # sustain by looping the steady middle
                a,b=.35*len(x),.72*len(x);m=pos>b;pos=np.where(m,a+np.abs((pos-b)%(2*(b-a))-(b-a)),pos)
            y=np.interp(pos,np.arange(len(x)),x,right=0.)*(vel/100)**1.7*g;e=np.ones(L);h=int(l*R);e[h:]=np.exp(-np.arange(L-h)/R*(26 if inst in SUST else 9));at=int((.006 if inst not in('strings','choir','cello') else .035)*R);e[:at]=np.linspace(0,1,at);y*=e;i=int((t+(.009*w if ch else 0))*R)
            if i<0:y=y[-i:];i=0
            y=y[:max(0,s.N-i)];s.y[ch,i:i+len(y)]+=y*np.sqrt((1+(pn if ch else -pn))/1.)
    def put(s,*a,**k):s.B.put(*a,**k)
    def motif(s,inst,t,oct=1,beat=None,vel=70,upto=None,rep=1,shift=0):
        """play the film's tune. returns the end time"""
        b=beat or s.b
        for _ in range(rep):
            for d,l in s.tune:
                if upto and t>=upto-.02:return t
                s.n(inst,t,l*b*(.95 if inst in SUST else 1.),s.p(d+shift,oct),vel+s.r.integers(-6,7));t+=l*b
        return t
    def hit(s,t,k=1.):
        """full orchestra strike"""
        v=min(127,int(122*k));a=s.sa-12
        for q in(a,a+12):s.n('timp',t,1.4,max(38,q),v)
        for q in(a,a+7,a+12,a+13 if len(s.sc)>5 and s.sc[1]==1 else a+16):s.n('brass',t,.40,q,v-8)
        s.n('taiko',t,1.,36,v);s.n('taiko',t,1.,42,v);s.put(dhol(1,1.),t,.95*k,0,.1,.45);s.stop(t,.16)
    def stop(s,t,d=.18):s.stops.append((t-d,t-.004))
    def level(s,*pts):s.lv+=list(pts)          # (time, gain) points
    def tanpura(s,a,b,g=.17):s.put(tanpura(b-a,440*2**((s.sa-12-69)/12)),a,g,0,.2,.25,fi=.3,fo=min(.8,(b-a)*.3))
    def bed(s,kind,a,b,k0=.6,k1=1.,tune=True):
        """ready music from a to b, strength k0 -> k1. kinds: tanav jung masti samjhao pyaar udaas dar rahasya jeet raat"""
        T=b-a;K=lambda t:k0+(k1-k0)*(t-a)/max(T,.01);B=s.b;S0=s.sa;fl=S0-12;r=s.r
        def loop(step,f):
            i=0
            while a+i*step<b-.03:f(i,a+i*step,K(a+i*step));i+=1
        def tabla(g=1.):
            pat=((0,'b',1),(0,'na',1),(.5,'te',.6),(1,'tin',.7),(1.5,'te',.5),(2,'na',.9),(2.5,'b',.7),(3,'tin',.8),(3.5,'te',.6))
            def f(i,t,k):
                for o,q,v in pat:
                    u=t+o*B
                    if u<b-.05:v=v*g*(.45+.55*k);s.put(bayan(.9,v) if q=='b' else dayan(q,v),u,.26 if q=='b' else .20,-.15 if q=='b' else .18,.2,.03)
            loop(4*B,f)
        if kind=='tanav':
            t=a;gap=.46*(1.2-.4*k0)
            while t<b-.05:k=K(t);s.put(dhol(1,.4+.5*k),t,.5,-.1,.1,.12);s.n('taiko',t,.3,38 if int(t*10)%2 else 42,50+55*k);(s.put(dhol(0,.5*k),t+gap/2,.28,.25,.1,.05) if k>.7 else None);t+=gap;gap=max(.12,gap*.93)
            n=max(1,round(T/1.4))
            for i in range(n):
                u=a+T*i/n
                for d in(0,4,1,5)[:2+min(2,i+1)]:s.n('trem',u,T/n,s.p(d,0),45+35*K(u))
                s.n('cello',u,T/n,fl,55+35*K(u))
        elif kind=='jung':
            loop(B/4,lambda i,t,k:(s.put(dhol(1 if i%8 in(0,3,6) else 0,.45+.5*k),t,.55 if i%8 in(0,3,6) else .30,(-.1,.25)[i%2],.1,.14) if i%8 in(0,2,3,5,6,7) else None,s.n('taiko',t,.25,(36,44,42,44)[i%4],50+55*k) if i%2==0 else None))
            loop(B/2,lambda i,t,k:s.n('cello',t,B/2*.8,fl+(0,0,12,0,s.sc[1],0,12,s.sc[2])[i%8],62+45*k))
            loop(4*B,lambda i,t,k:[s.n('trem',t,min(4*B,b-t),s.p(d,1),45+38*k) for d in((0,4) if i%2==0 else(1,5))]+[s.n('brass',t,min(2*B,b-t),fl+q+(s.sc[1] if i%2 else 0),46+44*k) for q in(0,7,12)])
            if tune:s.motif('brass',a+4*B,1,vel=62+30*k1,upto=b,rep=99)
        elif kind=='masti':
            tabla(1.);loop(B,lambda i,t,k:s.n('pizz',t,.3,fl+(0,12,7,12)[i%4]+(12 if fl<36 else 0),64+22*k));loop(B,lambda i,t,k:[s.n('marimba',t+B/2,.2,s.p(d,1),40+20*k) for d in(2,4)])
            if tune:
                t=a;i=0
                while t<b-.2:t=s.motif(('bassoon','clarinet')[i%2],t,(0,1)[i%2],vel=66,upto=b)+B;i+=1
        elif kind=='samjhao':
            tabla(.85);up=(0,1,2,4,5,4,6,7);loop(B/2,lambda i,t,k:(s.n('pizz',t,.25,s.p(up[i%8],0),52+26*k),s.n('santoor',t,.4,s.p(up[i%8],1),40+20*k) if i%2==0 else None));loop(4*B,lambda i,t,k:[s.n('strings',t,min(4*B,b-t),fl+q,36+12*k) for q in(0,7,16 if 4 in s.sc else 15)])
        elif kind=='pyaar':
            ch=((0,2,4),(3,5,7),(4,6,8),(0,2,4));loop(4*B,lambda i,t,k:[s.n('strings',t,min(4*B,b-t),s.p(d,0),34+18*k) for d in ch[i%4]]);loop(B/2,lambda i,t,k:s.n('guitar',t,.8,s.p(ch[(i//8)%4][(0,1,2,1)[i%4]]+(len(s.sc) if i%8>3 else 0),0),42+18*k))
            if tune:s.motif('bansuri',a+B,2 if s.sa<52 else 1,B*1.5,62,b,99)
        elif kind=='udaas':
            ch=((0,2,4),(-2,0,2),(-3,-1,1),(-3,0,2));loop(4*B,lambda i,t,k:[s.n('strings',t,min(4*B,b-t),s.p(d,0),36+18*k) for d in ch[i%4]]+[s.n('cello',t,min(4*B,b-t),max(38,s.p(ch[i%4][0],-1)),42+15*k)]);loop(B,lambda i,t,k:s.n('piano',t,1.4,s.p(ch[(i//4)%4][i%3],0),36+16*k))
            if tune:s.motif('piano' if s.r.random()<.5 else 'cello',a+B,1,B*1.6,60,b,99)
        elif kind=='dar':
            s.tanpura(a,b,.10);loop(3.,lambda i,t,k:[s.n('trem',t,min(3.05,b-t),q,28+38*k) for q in(S0+12,S0+13)[:1+(k>.55)]]+[s.n('cello',t,min(3.05,b-t),max(36,fl),40+22*k),s.n('choir',t,min(3.05,b-t),S0+(0,1)[i%2],26+24*k)])
            i=0;t=a
            while t<b-.1:k=K(t);s.put(sub(95,46,.5,9),t,.35+.35*k,0,.05,.2);s.put(sub(80,42,.5,10),t+.17,.25+.2*k,0,.05,.12);t+=1.05-.55*k
            if tune:s.motif('musicbox',a+.4,2,B*1.3,46,b,99)
        elif kind=='rahasya':
            s.tanpura(a,b,.17);loop(4*B,lambda i,t,k:[s.n('trem',t,min(4*B,b-t),q,34+30*k) for q in(fl,fl+7,S0,S0+13)]+[s.n('taiko',t,.8,36,60+30*k)])
            if tune:s.motif('santoor',a+.12,1,B*.8,70,b,99)
        elif kind=='jeet':
            loop(B/2,lambda i,t,k:s.put(dhol(1 if i%8 in(0,3,4,7) else 0,.55+.4*k),t+(B/6 if i%2 else 0),.6 if i%8 in(0,3,4,7) else .4,(-.12,.22)[i%2],.12,.12));loop(B,lambda i,t,k:s.put(manjira(.7),t+B/2,.10,.3,.2,.1));loop(4*B,lambda i,t,k:[s.n('strings',t,min(4*B,b-t),q,50+25*k) for q in(fl,fl+7,S0+(4 if 4 in s.sc else 3),S0+7)]+[s.n('brass',t,min(B,b-t),q,60+30*k) for q in(fl,fl+7,S0)])
            if tune:s.motif('shehnai',a,1,B*.75,78,b,99)
        elif kind=='raat':
            s.tanpura(a,b,.16);loop(6*B,lambda i,t,k:[s.n('strings',t,min(6*B,b-t),q,28+14*k) for q in(S0,S0+7,S0+12)])
            if tune:s.motif('bansuri',a+.3,2 if s.sa<52 else 1,B*2,50,b,99)
        else:raise KeyError(kind+' : tanav jung masti samjhao pyaar udaas dar rahasya jeet raat')
    def render(s):
        n=s.N;y=s.y+.35*np.stack([fftconvolve(s.y.mean(0),HALL[c])[:n] for c in(0,1)]);z=s.B.out(.4,.55);q=np.percentile(np.abs(y),99.9)*1.35+1e-9;y=np.tanh(y/q*.8);st=np.ones(n)
        for a,b in s.stops:i,j=max(0,int(a*R)),int(b*R);k=min(i,int(.05*R));st[i-k:i]=np.minimum(st[i-k:i],np.linspace(1,0,k));st[i:j]=0
        L=sorted(s.lv) or [(0,1.)];return (y*.80+z*.62)*np.interp(np.arange(n)/R,[a for a,_ in L],[b for _,b in L])*st
def level(x):
    """loudness of the parts that sound at all, in dB"""
    x=x if x.ndim==1 else np.sqrt((x**2).mean(0));x=F(x,90,None) if x.min()<0 else x;m=int(.4*R);k=len(x)//(m//2)-1
    if k<1:return -99.
    p=np.array([(x[i*m//2:i*m//2+m]**2).mean() for i in range(k)]);p=p[p>1e-6]
    if not len(p):return -99.
    p=p[p>p.mean()*.1];return float(10*np.log10(p.mean()+1e-12))
def tame(x,top,att=.002,rel=.09):
    """holds sudden loud hits under top without killing their snap"""
    pk=np.abs(x).max(0);h=int(R*.001);n=len(pk)//h+1;p=np.pad(pk,(0,n*h-len(pk))).reshape(n,h).max(1);g=np.minimum(1,(top/np.maximum(p,1e-9))**.85);o=np.ones(n);c=1.;ka,kr=1-math.exp(-.001/att),1-math.exp(-.001/rel)
    for i in range(n):c+=(g[i]-c)*(ka if g[i]<c else kr);o[i]=c
    o=np.minimum(o,np.r_[o[2:],o[-1:],o[-1:]]);return x*np.interp(np.arange(x.shape[1])/h,np.arange(n)+.5,o)
def mix(voice,music,fx,hush,end,out,sangeet=-12.,asar=-13.,lufs=-15,duck=.34,fade_in=0.,fade_out=0.):
    """Balance is measured, not guessed: the voice leads; music sits `sangeet` dB below it and effects `asar` dB below it on average,
    and no single effect may jump above the voice. Lower numbers = quieter."""
    n=int(end*R);fit=lambda x:np.pad(x,((0,0),(0,max(0,n-x.shape[1]))))[:,:n];v=np.pad(voice,(0,max(0,n-len(voice))))[:n];ref=level(v) if np.abs(v).max()>.01 else -17.;top=.62*10**((ref+17)/20);m,f=fit(music),fit(fx);e=np.sqrt(np.clip(F(v**2,None,5,1),0,None));d=np.clip(e/.05,0,1);m=m*10**((ref+sangeet-level(m))/20) if np.abs(m).max()>1e-4 else m;f=f*10**((ref-7-level(f))/20) if np.abs(f).max()>1e-4 else f;f=tame(f,top*.55);lf=level(f);f=f*10**(min(0,ref+asar-lf)/20)*(10**(max(0,min(6,ref+asar-lf))/20));f=tame(f,top*.60);m=m*(1-duck*d);f=f*(1-.30*d);room=np.stack([fftconvolve(v,YARD[c])[:n] for c in(0,1)])*.035;q=np.ones(n)
    for a,b in hush:i,j=max(0,int(a*R)),int(b*R);k=min(i,int(.05*R));q[i-k:i]=np.minimum(q[i-k:i],np.linspace(1,.05,k));q[i:j]=.05
    w_=np.ones(n)
    if fade_in:a=min(n,int(fade_in*R));w_[:a]*=np.linspace(0,1,a)**1.3
    if fade_out:a=min(n,int(fade_out*R));w_[-a:]*=np.linspace(1,0,a)**1.3
    m=m*w_;m,f=m*q,f*q;y=(v+room)+m+f;k=int(.08*R);y[:,-k:]*=np.linspace(1,0,k);w=(np.tanh(y*1.1)/1.1).T.astype('<f4');base=[ff(),'-hide_banner','-nostats','-f','f32le','-ar',str(R),'-ac','2','-i','-']
    import json;r=subprocess.run(base+['-af',f'loudnorm=I={lufs}:TP=-1.5:LRA=9:print_format=json','-f','null','-'],input=w.tobytes(),capture_output=True).stderr.decode();j=json.loads(r[r.rindex('{'):r.rindex('}')+1]);gain=min(lufs-float(j['input_i']),14.)
    r=subprocess.run(base+['-y','-v','error','-af',f"volume={gain:.2f}dB,alimiter=limit=.82:attack=3:release=60:level=disabled",'-ar',str(R),out],input=w.tobytes(),capture_output=True)
    if r.returncode:raise RuntimeError(r.stderr.decode()[-300:])
    L=dict(awaaz=round(ref,1),sangeet=round(level(m)-ref,1),asar=round(level(f)-ref,1),sabse_tez_asar=round(20*math.log10((np.abs(f).max()+1e-9)/(np.abs(v).max()+1e-9)),1) if np.abs(v).max()>.01 else None);json.dump(L,open(os.path.join(os.path.dirname(os.path.abspath(out)),'stems.json'),'w'));return L
