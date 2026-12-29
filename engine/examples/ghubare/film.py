"""'What if every word you never said turned into a balloon?' Three minutes, English, ten places."""
from engine.studio import *
from engine.toon import hx
from lines import LINES
from sets.mall import hatobj
from sets.parts import fence,poster,shelf
from sets.padosi import mohra
import cairo,json,os
NAAM='unsaid-balloons'
PLANTS={'grandpa in the sky':('k1','n17'),'vase':('n20','k11'),'math':('n21','k12'),'night light':('n22','k13'),'the big one':('n23','k14'),'bishop':('n15','b4'),'rocks':('n10','n25'),'rocco':('r1','r2')};NIYAM=dict(khamoshi=4.,raftar=(100,235),sfx_shuru=4,shot=(1.,2.8))
P0=math.pi
try:_J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'awaaz.json')))['lines']
except OSError:_J={}
a=lambda i,d=0.:_J.get(i,(1.,2.))[0]+d
z=lambda i,d=0.:_J.get(i,(1.,2.))[1]+d
SH=[]
def shot(e):
    def d(f):SH.append((f'b{len(SH)+1:03d}',float(e),f));return f
    return d
VI='#8a5be0';RD='#ff3f5e';GN='#4fd06a';YL='#ffc933';BL='#38a8ff';OR='#ff8a3a';PK='#ff6fb0'
def gb(L,t):
    """balloons: (base point, (dx,dz[,dy]) of the centre from it, radius, colour, seed)"""
    T=Thing();n=0
    for b,o,r,c,i in L:
        if r<.015:continue
        n+=1;w=.05*S(t*1.7+i*2.1)*(1+r);cx=b[0]+o[0]+w;cy=b[1]+(o[2] if len(o)>2 else .04*i%.3);cz=b[2]+o[1]+.03*S(t*2.1+i);T.ball(cx,cy,cz,r,c,sub=4,sq=(1.,1.,1.13),em=.10);T.ball(cx-r*.36,cy-r*.73,cz+r*.52,r*.13,'#ffffff',sub=2,sq=(1.,.55,1.3),em=.6);T.lathe(cx,cy,cz-r*1.24,[(r*.13,0),(r*.03,r*.12),(r*.08,r*.16)],c,n=10)
        q=cz-r*1.22;T.tube([(b[0]+(cx-b[0])*u+.05*S(u*6+t*2+i)*u*(1-u)*3,b[1]+(cy-b[1])*u,b[2]+(q-b[2])*u) for u in np.linspace(0,1,9)],.008+.006*(r>.5),'#f7f3ff',5)
    return [T.at()] if n else []
def dil(b,o,k,t,c=PK):
    """heart balloon"""
    T=Thing();w=.05*S(t*1.7);P=[(.062*16*S(q)**3/2.,(13*C(q)-5*C(2*q)-2*C(3*q)-C(4*q))*.031) for q in np.linspace(0,6.283,40)[:-1]];Z=b[2]+o[1]+.03*S(t*2.1);X=b[0]+o[0]+w
    for d,g in((.10,1.),(.16,.93),(.20,.80)):T.poly([(x*k*g,y*k*g) for x,y in P],d*2*k,c,y=0,em=.12)
    M=Thing();q=Z-.52*k;M.tube([(b[0]+(X-b[0])*u,b[1]+.1*u,b[2]+(q-b[2])*u) for u in np.linspace(0,1,8)],.008,'#f7f3ff',5);return [T.at((X,b[1]+.1,Z),Rz(.25*S(t*1.3))),M.at()]
inf=lambda t,t0,r=1.:r*max(0,bounce(t-t0,2.2,7)) if t>t0 else 0.
def phat(p,u,c,n=16,k=1.):return [q for q in [tukde([(q_,(w_[0],w_[1],.012),v_) for q_,w_,v_ in fling(n,p,u,3,speed=(1.5*k,5.*k),up=(-1.*k,3.*k),size=(.06*k,.13*k)) if q_[1]>p[1]-1.3],(c,c,'#ffffff'))] if q] if 0<u<1.1 else []
def pat(L):
    """rocks: (x,y,z,r,seed)"""
    T=Thing();[T.ball(x,y,q,r,('#9a93a8','#837c94','#aca5ba')[i%3],'concrete',3,sq=(1,1,.82),rough=.16,f=2.+i%4) for x,y,q,r,i in L];return T
def jeb(rip=0.,khali=False,col=None):
    """two patch pockets full of rocks. rip 0..1 tears the one on the right of the picture and lets the rocks sink out; khali: turned inside out"""
    rip=float(rip);col=col or ('#9c2a26' if khali else '#245f9c')
    def f(p,T):
        c=p.c;R=T['HR'];v=T['hp']-T['ch'];n=T['nn'] if T['nn'][0]>=0 else -T['nn'];sn,cs=math.sin(T['yaw']),abs(math.cos(T['yaw']));L=np.hypot(*v);fs=min(1.,L/(.44*T['Sk'])+.05);v=v/(L+1e-6)
        if T['back']:return
        def sh(co):c.set_source_rgb(*hx(co));c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(p.lw*.8/(.6+.4*fs));c.stroke()
        for sg in(-1,1):
            if abs(sn)>.72 and sg*sn>0:continue      # the far one is hidden in side view
            o=T['ch']+v*L*.72+n*R*(.50*sg*cs*(.8 if abs(sn)>.5 else 1.)+.16*sn);c.save();c.translate(*o);c.transform(cairo.Matrix(n[0]*(.55+.45*cs),n[1]*(.55+.45*cs),v[0]*fs,v[1]*fs,0,0));r=.30*R;q_=rip if sg>0 else 0.
            if not khali and q_<.98:
                for dx,dy,q,co in((-.42,-.55,.46,'#9a93a8'),(.40,-.52,.50,'#837c94'),(0,-.86,.44,'#aca5ba')):c.new_path();c.arc(dx*r,(dy+1.25*q_)*r,q*r,0,7);sh(co)
            c.new_path();c.move_to(-1.*r,-.42*r);c.line_to(1.*r,-.42*r);c.curve_to(1.15*r,.9*r,.7*r,1.1*r,0,1.1*r);c.curve_to(-.7*r,1.1*r,-1.15*r,.9*r,-1.*r,-.42*r);c.close_path();sh(col)
            if khali:c.new_path();c.move_to(-.72*r,-.46*r);c.curve_to(-.85*r,.6*r,-.62*r,1.55*r,0,1.6*r);c.curve_to(.62*r,1.55*r,.85*r,.6*r,.72*r,-.46*r);c.close_path();sh('#ffffff');c.new_path();c.move_to(-.2*r,.2*r);c.line_to(-.16*r,1.1*r);c.move_to(.25*r,.1*r);c.line_to(.2*r,.9*r);c.set_source_rgb(.72,.68,.84);c.set_line_width(p.lw*.6);c.stroke()
            if q_>.05:
                k=min(1.,q_*1.4);c.new_path();c.move_to(-.62*k*r,1.12*r);c.line_to(-.30*k*r,(1.1-.85*k)*r);c.line_to(-.02*r,(1.1-.45*k)*r);c.line_to(.28*k*r,(1.1-.98*k)*r);c.line_to(.62*k*r,1.10*r);c.close_path();sh('#1c1240')
            c.restore()
    return f
JB_=lambda:jeb(col='#9c2a26')
def aansu(t,f=None):
    def g(p,T):
        if f:f(p,T)
        c=p.c;R=T['HR'];x,y=T['hc']
        for sg,o in((-1,0.),(1,.55)):
            u=(t*.55+o)%1.1
            if u>1:continue
            X,Y=x+sg*.42*R,y+(.22+.62*u)*R;Z=.10*R*min(1,u*5+.3);c.new_path();c.move_to(X,Y-Z*1.6);c.curve_to(X+Z*1.1,Y-Z*.1,X+Z*.8,Y+Z*.9,X,Y+Z*.9);c.curve_to(X-Z*.8,Y+Z*.9,X-Z*1.1,Y-Z*.1,X,Y-Z*1.6);c.set_source_rgb(*hx('#7cc6ff'));c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(p.lw*.6);c.stroke()
    return g
def topiyan(p,T):
    """three hats on top of each other"""
    c=p.c;R=T['HR'];x,y=T['hc'];c.save();c.set_line_join(cairo.LINE_JOIN_ROUND)
    for i,(co,bw) in enumerate((('#2f9e8f','#ffe08a'),('#e5383b','#ffffff'),('#ffc21a','#7a4bb0'))):
        c.save();c.translate(x+.05*R*(-1)**i,y-(.70+.62*i)*R);c.rotate(.09*(-1)**i);c.scale(R*(1.35-.2*i),R*(1.35-.2*i))
        def sh(q):c.set_source_rgb(*hx(q));c.fill_preserve();c.set_source_rgb(.135,.02,.40);c.set_line_width(.06);c.stroke()
        c.new_path();c.move_to(-.52,-.02);c.curve_to(-.54,-.62,-.40,-.76,0,-.66);c.curve_to(.40,-.76,.54,-.62,.52,-.02);c.close_path();sh(co);c.new_path();c.rectangle(-.53,-.24,1.06,.20);sh(bw);c.new_path();c.save();c.scale(.95,.16);c.arc(0,0,1,0,7);c.restore();sh(co);c.restore()
    c.restore()
def hawa(t,k=1.):
    """hangs in the air, legs paddle"""
    q=dict(air=1,lean=.04*S(t*2),side=.08*S(t*1.6),head=(.06*S(t*1.3),0,.08*S(t*1.7)),string=S(t*3),hL=dict(p=(-.42,.10,1.02+.10*k*S(t*7)),hand='open',dir=(-1,.2,.2)),hR=dict(p=(.42,.10,1.02-.10*k*S(t*7)),hand='open',dir=(1,.2,.2)),fL=dict(p=(-.13,.12*k*S(t*6),-.03),pitch=.3),fR=dict(p=(.13,-.12*k*S(t*6),-.03),pitch=.3));return q
def girna(t):return dict(air=1,squash=1.05,head=(0,.2,0),hL=dict(p=(-.30,.05,1.52),hand='open',dir=(-.3,0,1)),hR=dict(p=(.30,.05,1.52),hand='open',dir=(.3,0,1)),fL=dict(p=(-.16,.1*S(t*14),.06),pitch=.4),fR=dict(p=(.16,-.1*S(t*14),.06),pitch=.4))
def cup():T=Thing();T.lathe(0,0,0,[(.09,0),(.17,.05),(.20,.11),(.185,.11),(.15,.06),(0,.05)],'#ffffff',n=30);T.cyl(0,0,.075,.172,.012,'#7fae3a',n=30);[T.ball(.09*C(i*2.2),.09*S(i*2.2),.09,.028,('#5d8a22','#c9d84a')[i%2],sub=2) for i in range(5)];return T
zameen_=lambda t:{**zameen(t),'aage':.85}
class Kahani(Film):
    def people(s):
        gp=dict(size=1.0,hair='ganja',hair_col='#bdb6d0',age='boodha',top='sweater',trim='#ffffff',bottom='suit',bottom_col='#4a4668',mooch='badi',mooch_col='#d9d4e6',glasses='#33304a',wide=1.2)
        s.fa=Thing();fence(s.fa,0,-3.6,0,.0);s.toot=Thing();[(s.toot.box(-.9+.42*i,-1.75-.35*(i%3),.02+.02*(i%2),.75,.09,.05,'#ffffff',bevel=.012,rz=.5*i+.2),s.toot.cyl(-.7+.5*i,-1.35-.3*((i+1)%3),.03,.05,.06,'#ffffff',n=10)) for i in range(5)];s.fn=Thing();fence(s.fn,0,1.2,0,8.);[s.fn.box(0,.2+i*.2,.634,.035,.12,.20,'#ffffff',bevel=.01) for i in range(5)];s.fn.box(0,.6,.70,.045,.95,.045,'#ffffff',bevel=.01)
        s.cup=cup();s.dv=Thing();s.dv.box(0,3.29,1.10,4.75,.05,1.56,'#c98a4a','wood',.02);s.dv.box(0,3.262,1.17,4.58,.02,1.42,'#e8c48f',bevel=0);poster(s.dv,-1.45,3.235,1.40,1.15,.95,'pahad');poster(s.dv,.05,3.235,1.40,.95,1.0,'rocket');poster(s.dv,1.45,3.235,1.40,1.10,.95,'phal');s.razai=Thing();s.razai.ball(0,0,0,.36,'#2f7dc0','cloth',4,sq=(1.35,1.15,.62));s.razai.ball(.16,-.42,-.03,.26,'#2f7dc0','cloth',4,sq=(1.0,1.7,.55));s.razai.ball(-.18,-.42,-.03,.26,'#2f7dc0','cloth',4,sq=(1.0,1.7,.55));s.oont=Thing();mohra(s.oont,0,0,0,1,'#4a4668',1.15);s.vase=Thing();s.vase.lathe(0,0,0,[(0,0),(.11,0),(.12,.03),(.17,.11),(.19,.20),(.185,.24)],'#38a8ff',n=26);s.vase.cyl(0,0,.13,.186,.045,'#ffffff',n=26);[s.vase.box(.17*C(i*.79),.17*S(i*.79),.22,.10,.02,.05+.07*(i%2),'#38a8ff',bevel=.004,rz=i*.79+P0/2) for i in range(8)]
        s.gala=Thing();s.gala.lathe(0,0,0,[(.075,0),(.055,.07),(.06,.13),(.10,.17),(.085,.17),(.045,.12),(.045,.06),(.06,0)],'#38a8ff',n=20);s.phul=Thing();[(s.phul.tube([(0,.05*i,.02),(.16,-.02+.09*i,.05),(.34,-.06+.12*i,.045)],.014,'#3f9a2f',6),[s.phul.ball(.36+.05*C(k*1.257),-.06+.12*i+.05*S(k*1.257),.06,.036,('#ff6f91','#ffc21a','#ff8a3a')[i],sub=2) for k in range(5)],s.phul.ball(.36,-.06+.12*i,.075,.03,'#fff3dc',sub=2)) for i in range(3)];s.pani=Thing();s.pani.cyl(0,0,0,.30,.006,'#8fd0ff',n=26);s.pani.cyl(.22,.08,0,.16,.005,'#8fd0ff',n=20);s.shard=Thing();[s.shard.box(.46*C(i*1.3)*(.6+.13*(i%4)),.30*S(i*1.3),.012,.13+.04*(i%3),.09,.022,('#38a8ff','#8fd0ff')[i%2],bevel=.004,rz=i*.8) for i in range(9)]
        return dict(golu=Toon('golu',size=.80),ammi=Toon('ammi',hair='bob',hair_col='#5a2f1c',top='shirt',top_col='#2f9e8f',trim='#ffffff',bottom='jeans',bottom_col='#3a4a86',lash=True,acc=('apron',)),
            dada=Toon('dada',**gp,top_col='#2f7dc0'),bhai=Toon('bhai',**gp,top_col='#d6433b',beard='lambi'),
            zara=Toon('zara',size=.90,hair='ponytail',hair_col='#c2461e',top='jacket',top_col='#6a4bc4',inner='#ffe08a',bottom='jeans',bottom_col='#2b3f7a',lash=True,shoe='#ffcf3a'),
            zara0=Toon('zara0',size=.90,hair='kuch_nahi',top='jacket',top_col='#6a4bc4',inner='#ffe08a',bottom='jeans',bottom_col='#2b3f7a',lash=True,shoe='#ffcf3a'),
            rocco=Toon('rocco',size=1.08,hair='spiky',hair_col='#33304a',top='jacket',top_col='#b3202c',inner='#33304a',trim='#ffffff',bottom='jeans',bottom_col='#2b2438',brow=1.4,wide=1.35),
            sir=Toon('sir',size=1.04,hair='side',hair_col='#8d86a0',age='boodha',top='suit',top_col='#4b5a78',inner='#ffffff',trim='#d6433b',bottom='suit',bottom_col='#3a4560',mooch='badi',mooch_col='#8d86a0',glasses='#33304a',wide=1.1),
            dukan=Toon('dukan',size=1.0,hair='curly',hair_col='#3a2230',top='shirt',top_col='#ffffff',pattern='dhari_khadi',pat_col='#e5533d',bottom='suit',bottom_col='#33304a',mooch='badi',mooch_col='#3a2230',acc=('apron',),wide=1.25),
            bilal=Toon('bilal',size=.92,hair='afro',hair_col='#33201a',top='shirt',pattern='check',top_col='#e5533d',pat_col='#ffe08a',bottom='jeans',bottom_col='#3f8a4a'),
            nani=Toon('nani',size=.9,hair='juda',hair_col='#cfc9de',age='boodha',top='frock',top_col='#c84f9a',trim='#ffffff',glasses='#ffcf3a',lash=True),
            nila=Toon('nila',size=.86,hair='lambe',hair_col='#2a2340',top='tshirt',top_col='#ffc21a',bottom='skirt',bottom_col='#2f7dc0',lash=True),
            omar=Toon('omar',size=1.02,hair='fade',hair_col='#2a2340',top='coat',top_col='#c98a4a',inner='#fff3dc',bottom='suit',bottom_col='#4a4668',beard='chhoti'))
    def gire(s):return pat([(-1.75+.19*i%.8-.1*(i%2),-.30-.17*(i%3),.075,.085,i) for i in range(6)]).at()
    def bol(s,line,mood,sh='talk',**k):
        m=s.mouth(s.now,line);return face(mood,**{**dict(mouth=sh if m>.08 else {'gussa':'frown','bore':'flat','dukhi':'frown','dara':'wavy','hairan':'o'}.get(mood,'smile'),k=.25+.75*m),**k})
    def go(s,t,T,W,H,pl,e,l,f,li,ac,b=(),pr=(),r=0.,ez=E3,**k):
        """e and l: one point or (from, to)"""
        q=ez(t/T);v=lambda p:lerp(p[0],p[1],q) if isinstance(p[0],tuple) else np.array(p,float);return s.scene(pl,(v(e),v(l),lerp(*f,q) if isinstance(f,tuple) else f,r),li,ac,props=[*gb(b,t),*pr],W=W,H=H,**k)
    def g0(s,p,sz=1.,h=.95):return (p[0],p[1]+.12,(p[2] if len(p)>2 else 0)+h*sz)
def bg(p,r=.85,o=(.0,2.05),c=VI,sz=1.,i=0):return (Kahani.g0(None,p,sz),o,r,c,i)
W3=lambda s,t,T,W,H,L,pl,e,l,f,li,**k:s.go(t,T,W,H,pl,e,l,f,li,[(n,chal(t*1.05+i*.4),fc,(x+v*t,y),P0+(.8 if v>0 else -.8)) for i,(n,fc,x,v,y,*_) in enumerate(L)],[(s.g0((x+v*t,y),s.T[n].size),o,r,c,i*3+j) for i,(n,fc,x,v,y,B) in enumerate(L) for j,(o,r,c) in enumerate(B)],**k)
o1=(.05,1.25);o2=(-.32,1.05);o3=(.42,1.08);o4=(-.10,1.62);o5=(.30,1.52)
# ================= hook
@shot(z('k1',.06))
def _(s,t,T,W,H):p=(0.,0.,10.+.15*S(t*2));return s.go(t,T,W,H,'padosi',((0,-7.4,10.9),(.3,-6.2,11.2)),((0,0,12.0),(0,0,11.9)),64,'din',[('dada',{**hawa(t*1.3),'extra':jeb(1)},face('dara',mouth='shout',k=.8,sweat=.2+t*.3),p,P0+.1)],[bg(p,.95,(0,2.0))])
@shot(z('g1',.10))
def _(s,t,T,W,H):p=(0.,0.,10.+.1*S(t*2));return s.go(t,T,W,H,'padosi',((1.0,-2.5,13.0),(.6,-2.1,12.7)),(.0,.3,10.85),66,'din',[('golu',haath_hilao(t),face('hairan',look=(0,-1)),(-.6,-1.,0),P0),('dada',{**hawa(t*1.6),'extra':jeb(1)},s.bol('g1','dara','shout',sweat=.3+t*.3),p,P0+.15)],[bg(p,.85,(-.9,1.9,.9))],r=.06*S(t*3))
@shot(a('n1',1.75))
def _(s,t,T,W,H):p=(1.9,1.2,5.0+.45*t);return s.go(t,T,W,H,'padosi',((-1.0,-5.2,.55),(-1.1,-4.9,.5)),((.3,0,3.3),(.4,0,3.8)),82,'din',[('dada',{**hawa(t),'extra':jeb(1)},face('dara'),p,P0),('golu',{**khada(t),'head':(-.1,.22,0),'hR':dict(p=(.46,.10,1.38),hand='open',dir=(.2,.2,1),z='top')},face('hairan',look=(.4,-1)),(-.9,-1.6),P0+.5)],[bg(p,1.05,(0,2.2))])
@shot(a('n2',-.12))
def _(s,t,T,W,H):return W3(s,t,T,W,H,(('nani',face('bore'),-2.7,.5,.5,((o1,.24,PK),(o2,.17,YL))),('omar',face('normal'),1.0,-.45,1.2,((o1,.28,BL),(o2,.2,RD))),('bilal',face('soch'),-1.2,.4,1.4,((o1,.2,GN),(o3,.22,OR))),('nila',face('normal'),2.7,-.5,.2,((o1,.22,VI),(o2,.18,YL)))),'bazaar',((-.6,-4.6,1.0),(.5,-4.4,1.3)),((0,.8,1.75),(0,.8,1.85)),66,'din')
# ================= dinner
PP=(-1.86,.86);MP=(-.92,.92);CU=(-1.90,.20,.62)
sit=lambda t:{**baitha(t,mez=.62),'hL':dict(p=(-.30,.27,.665),hand='flat',dir=(.5,.8,0)),'hR':dict(p=(.30,.27,.665),hand='flat',dir=(-.5,.8,0))}
def khana(s,t,T,W,H,e,l,f,ac,b=(),pr=(),**k):return s.go(t,T,W,H,'ghar',e,l,f,'ghar_shaam',ac,b,[s.cup.at(CU),*pr],**k)
KB=(-1.86,1.0,.80)
@shot(z('n2',.18))
def _(s,t,T,W,H):return khana(s,t,T,W,H,((-1.7,-3.5,2.0),(-1.65,-2.8,1.85)),((-1.4,.6,1.0),(-1.45,.6,1.0)),58,[('golu',sit(t),face('normal',look=(0,.6)),PP,P0+.05),('ammi',{**khada(t),'lean':.10,'hR':dict(p=(.32,.34,.86),hand='open',dir=(.4,.6,0),z='top')},face('khush',eyes='happy'),MP,P0-.45)])
@shot(z('m1',.14))
def _(s,t,T,W,H):return khana(s,t,T,W,H,((-1.35,-1.25,1.35),(-1.25,-.85,1.38)),(-.92,.92,1.42),50,[('ammi',{**khada(t),'lean':.10,'hL':dict(p=(-.06,.30,1.0),hand='flat',dir=(.6,.2,.6),z='top'),'hR':dict(p=(.06,.30,1.0),hand='flat',dir=(-.6,.2,.6),z='top')},s.bol('m1','khush',brow=(.12,-.2)),MP,P0-.35)],main='ammi')
@shot(z('k2',.10))
def _(s,t,T,W,H):return khana(s,t,T,W,H,((-1.7,-1.35,1.12),(-1.78,-1.0,1.10)),(-1.86,.86,1.02),46,[('golu',{**sit(t),'head':(0,0,.06)},s.bol('k2','khush','grin',eyes='squeeze' if t<.5 else 'dot',sweat=.1+t*.5,brow=(.08,-.25)),PP,P0)],main='golu')
@shot(a('n3',.75))
def _(s,t,T,W,H):
    g=inf(t,.35,.20);im=khana(s,t,T,W,H,((-1.5,-1.9,1.35),(-1.6,-1.65,1.45)),((-1.80,.86,1.25),(-1.80,.86,1.40)),50,[('golu',{**sit(t),'head':(-.3*E3((t-.5)/.3),.15*E3((t-.5)/.3),0)},face('khush') if t<.4 else face('hairan',look=(.4,-.9)),PP,P0)],[(KB,(.34,.98),g,GN,1)]);x,y=s.px((-1.5,1.,1.8));return FX.pop(im,x,y,t-.35,110)
@shot(z('n3',.12))
def _(s,t,T,W,H):return khana(s,t,T,W,H,((-1.15,-1.15,1.75),(-1.25,-.95,1.75)),(-1.68,.9,1.42),58,[('golu',{**sit(t),'head':(-.35,.2,0)},face('dara',look=(.6,-.9),mouth='line'),PP,P0)],[(KB,(.34,.98),.20,GN,1)])
@shot(z('k3',.05))
def _(s,t,T,W,H):return khana(s,t,T,W,H,((-1.35,-2.5,1.45),(-1.37,-2.1,1.45)),(-1.38,.9,1.32),54,[('golu',{**sit(t),'head':(-.2,0,.05)},s.bol('k3','khush','grin',look=(-.6,-.1),sweat=.2+t*.2),PP,P0+.25),('ammi',ishara((.8,.3,.35),'R',t) if s.now<z('m2',.1) else kamar(t),s.bol('m2','soch',look=(-.7,-.3)),MP,P0-.4)],[(KB,(.10,1.02),.20,GN,1)])
@shot(a('n4',.75))
def _(s,t,T,W,H):
    g=inf(t,.12,.30);u=.07*E3((t-.3)/.5);p=(*PP,u);im=khana(s,t,T,W,H,((-1.7,-2.2,1.2),(-1.65,-2.0,1.3)),((-1.55,.9,1.32),(-1.55,.9,1.42)),56,[('golu',{**sit(t),'air':1},face('dara',look=(-.2,-.8),sweat=.3),p,P0+.1),('ammi',kamar(t),face('soch',look=(-.6,-.6),brow=(.1,.2),brow2=(-.05,.2)),MP,P0-.4)],[(KB,(.14,.95),.20,GN,1),(KB,(-.28,1.12),g,YL,2)]);x,y=s.px((-2.12,1.,1.92));return FX.pop(im,x,y,t-.12,150)
@shot(a('k4',-.05))
def _(s,t,T,W,H):return khana(s,t,T,W,H,((-1.95,-1.0,1.05),(-1.90,-.55,1.06)),(-1.86,.86,1.05),46,[('golu',{**sit(t),'headoff':(.006*S(t*50),0,0)},face('dara',eyes='dot',look=(.7*S(t*4),.1),mouth='wavy',sweat=.3+t*.3,laal=.35*t/T),PP,P0)],[(KB,(.14,.95),.20,GN,1),(KB,(-.28,1.12),.30,YL,2)],main='golu')
@shot(z('k4',.10))
def _(s,t,T,W,H):return khana(s,t,T,W,H,((-1.6,-1.6,.95),(-1.7,-1.25,1.0)),(-1.80,.86,1.15),56,[('golu',{**sit(t),'lean':.12,'hR':dict(p=(.50,.12,1.02),hand='open',dir=(.8,.2,.8),z='top'),'hL':dict(p=(-.50,.12,1.02),hand='open',dir=(-.8,.2,.8),z='top')},s.bol('k4','dard','shout',eyes='squeeze',mouth='shout'),(*PP,.12),P0+.1)],[(KB,(.34,.9),.20,GN,1),(KB,(-.40,1.0),.30,YL,2)],ez=lambda q:out(q*2),main='golu')
@shot(a('m3',-.05))
def _(s,t,T,W,H):
    A,B=(-1.72,1.,1.75),(-2.14,1.,1.92);im=khana(s,t,T,W,H,((-1.45,-2.5,1.45),(-1.42,-2.3,1.45)),(-1.40,.9,1.35),56,[('golu',sit(t),face('dara',eyes='wide',mouth='line') if t<.6 else face('sharm',look=(.5,-.2)),PP,P0+.2),('ammi',chaunk(t) if t<.35 else khada(t),face('hairan',mouth='o'),MP,P0-.35)],([(KB,(.14,.95),.20,GN,1)] if t<.10 else [])+([(KB,(-.28,1.12),.30,YL,2)] if t<.34 else [])+[((MP[0],1.05,.95),(.28,1.23),inf(t,.62,.24),RD,1)],[*phat(A,t-.10,GN),*phat(B,t-.34,YL)]);im=FX.pop(im,*s.px(A),t-.10,120);im=FX.pop(im,*s.px(B),t-.34,160);return FX.pop(im,*s.px((MP[0]+.28,1.05,2.18)),t-.62,130)
@shot(z('m3',.15))
def _(s,t,T,W,H):
    q=1.05;p=(MP[0]+.28,1.05,2.18);im=khana(s,t,T,W,H,((-1.25,-1.55,1.45),(-1.15,-1.35,1.50)),(-.88,.92,1.62),56,[('ammi',{**khada(t),'head':(0,0,.10*S(t*5)),'hR':dict(p=(.10,.28,1.0),hand='flat',dir=(-.5,.1,.7),z='top')},s.bol('m3','khush','open',eyes='happy'),MP,P0-.15)],[((MP[0],1.05,.95),(.28,1.23),.24,RD,1)] if t<q else [],phat(p,t-q,RD));return FX.pop(im,*s.px(p),t-q,150)
@shot(a('n5',-.10))
def _(s,t,T,W,H):return khana(s,t,T,W,H,((-1.0,-2.7,1.4),(-1.2,-2.5,1.4)),(-1.38,.9,1.2),54,[('golu',{**sit(t),'squash':1+.03*S(t*18)},face('hasna'),PP,P0+.3),('ammi',{**khada(t),'lean':.10,'squash':1+.02*S(t*17)},face('hasna'),MP,P0-.4)])
# ================= the town
@shot(z('n5',.22))
def _(s,t,T,W,H):return W3(s,t,T,W,H,(('omar',face('bore'),-3.0,.55,1.6,((o1,.30,BL),(o2,.2,RD))),('nani',face('soch'),-1.5,.30,.2,((o1,.22,PK),(o2,.18,YL))),('bilal',face('normal'),1.6,-.28,.6,((o1,.24,GN),(o3,.2,OR))),('nila',face('bore'),3.4,-.40,1.8,((o1,.26,VI),(o2,.18,YL))),('rocco',face('gussa'),.05,.06,2.4,())),'sadak',((-1.4,-5.6,2.6),(.2,-4.9,1.6)),((0,.8,1.7),(0,.8,1.75)),64,'subah',pr=dil((.05+.06*t,2.5,1.0),(.05,1.5),.6,t))
@shot(z('z1',.08))
def _(s,t,T,W,H):return s.go(t,T,W,H,'mall',((.5,-3.1,1.25),(.25,-2.6,1.35)),((.05,0,1.65),(0,0,1.62)),62,'ghar_din',[('zara0',{**kamar(t),'side':.10*S(t*3),'head':(.1*S(t*3),0,-.08),'baal':topiyan},s.bol('z1','ghamand','talk',eyes='happy' if t>.6 else 'dot'),(0,0),P0+.2)])
@shot(a('t1',-.75))
def _(s,t,T,W,H):
    q=a('s1')+.55-s.t0;g=inf(t,q,.42);u=.75*E3((t-q-.15)/.9);p=(.75,.1,u);im=s.go(t,T,W,H,'mall',((.2,-3.9,1.2),(.25,-3.7,1.45)),((.2,0,1.7),(.2,0,2.25)),66,'ghar_din',[('zara0',{**khada(t),'head':(-.2,.15*E3((t-q)/.5),0),'baal':topiyan},face('khush') if t<q+.3 else face('hairan',look=(.6,-.7)),(-.75,.1),P0+.6),('dukan',{**(hawa(t*.7) if u>.03 else khada(t)),'hR':dict(p=(.28,.25,1.05),hand='thumb',dir=(.3,.2,.1),z='top',flip=1)},s.bol('s1','khush','grin',sweat=.2+t*.3,look=(-.4,0) if t<q+.3 else (0,.9)),p,P0-.35)],[(s.g0(p),(.25,1.5),g,RD,2),(s.g0(p),(-.2,1.25),.18,YL,3)]);return FX.pop(im,*s.px((1.0,.2,2.5)),t-q,170)
@shot(z('t1',.12))
def _(s,t,T,W,H):return s.go(t,T,W,H,'kaksha',((-1.6,-.6,1.25),(-1.45,-.1,1.3)),(-1.25,2.4,1.48),52,'ghar_din',[('sir',{**kamar(t),'head':(.15*S(t*2),0,0)},s.bol('t1','ghamand','talk',look=(.5*S(t*3),.2)),(-1.25,2.4),P0+.05)],main='sir')
CL=(('golu',(-.34,.30),YL),('nila',(.34,.30),VI),('bilal',(2.16,.30),GN),('zara',(-2.16,.30),PK))
def kaksha(s,t,T,W,H,e,l,f,tt):
    A,B=[],[]
    for i,(n,p,c) in enumerate(CL):g=inf(t,tt[i],.22+.03*(i%3));A.append((n,{**sit(t+i),'head':(.05*S(t+i),0,.04)},face('bore' if i%2 else 'normal',look=(.6*S(t*2.4+i),0) if g<.05 else (0,-.9),mouth='line',blink=blink(t*1.4+i)),p,P0));B.append(((p[0],p[1]+.14,.82),(.05*(-1)**i,1.05),g,c,i))
    return s.go(t,T,W,H,'kaksha',e,l,f,'ghar_din',A,B,[s.dv.at()],hide=chhupao)
@shot(a('n6',.35))
def _(s,t,T,W,H):
    im=kaksha(s,t,T,W,H,((.1,-2.7,1.3),(.1,-2.5,1.4)),((.0,.5,1.25),(.0,.5,1.45)),58,(.55,.95,9,1.3,9));[im:=FX.pop(im,*s.px((x,.45,1.85)),t-q,130) for x,q in((-.3,.55),(.3,.95))];return im
@shot(a('t2',-.08))
def _(s,t,T,W,H):return kaksha(s,t,T,W,H,((-1.0,-3.7,2.0),(-.2,-3.6,1.7)),(-.1,.8,1.35),68,(-2,-2,-2,-2,.2))
@shot(a('n7',-.12))
def _(s,t,T,W,H):
    q=a('t2')+.9-s.t0;p=(-.95,2.5,2.5);im=s.go(t,T,W,H,'kaksha',((-1.0,-.9,1.35),(-1.05,-.6,1.4)),(-1.2,2.4,1.72),56,'ghar_din',[('sir',{**haath_baandh(t),'squash':1+(.03*S(t*18) if t>q else 0)},s.bol('t2','khush','open',eyes='half' if t<q else 'happy'),(-1.25,2.4),P0+.05)],[((-1.25,2.5,1.),(.30,1.55),.26,OR,1)] if t<q else [],phat(p,t-q,OR));return FX.pop(im,*s.px(p),t-q,150)
@shot(a('n7',1.25))
def _(s,t,T,W,H):return s.go(t,T,W,H,'schoolyard',((-1.4,-3.5,1.0),(-.9,-3.2,1.1)),((0,-.2,1.6),(0,-.2,1.75)),58,'din',[('rocco',{**haath_baandh(t)},face('gussa',look=(.5,0)),(0,-.2),P0+.15)],pr=dil((0,-.1,1.0),(.10,1.55),.75,t))
@shot(a('z2',-.05))
def _(s,t,T,W,H):return s.go(t,T,W,H,'schoolyard',((.9,-3.8,1.45),(.7,-3.6,1.45)),((.65,-.2,1.55),(.75,-.2,1.5)),60,'din',[('rocco',{**khada(t),'head':(-.3,0,0)},face('sharm',look=(.8,0)) ,(0,-.2),P0+.45),('zara',chal(t*1.05),face('khush'),(2.6-.75*t,.0),P0-.85)],[(s.g0((2.6-.75*t,.0),.9),(.12,1.2),.2,PK,3)],pr=dil((0,-.1,1.0),(.05,1.45),.75,t))
@shot(z('z2',.08))
def _(s,t,T,W,H):return s.go(t,T,W,H,'schoolyard',((.2,-2.3,1.35),(.45,-1.9,1.35)),(1.25,-.1,1.35),52,'din',[('zara',{**kamar(t),'head':(.1,.12,.10)},s.bol('z2','khush','talk',look=(-.6,-.5)),(1.3,-.1),P0-.40)],[(s.g0((1.3,-.1),.9),(.32,1.1),.2,PK,3)],main='zara')
@shot(a('n8',-.10))
def _(s,t,T,W,H):
    q=.25;g=.75+.75*max(0,bounce(t-q,2,6))*(t>q);u=1.1*inn((t-q-.15)/1.1,2);p=(0,-.2,u);return s.go(t,T,W,H,'schoolyard',((.9,-4.3,1.1),(.9,-5.2,1.3)),((.6,-.2,1.7),(.6,-.2,2.5)),(64,70),'din',[('rocco',hawa(t*1.6) if u>.03 else dar(t),s.bol('r1','dara','shout',laal=.7,sweat=.3+t*.2),p,P0+.3),('zara',{**khada(t),'head':(-.1,.25*E3(t),0)},face('hairan',look=(-.6,-.6)) if t<.9 else face('shaitan',look=(-.5,-.9)),(1.45,-.1),P0-.5)],[(s.g0((1.45,-.1),.9),(.2,1.2),.2,PK,3)],pr=dil((0,-.1,1.0+u),(.05,1.6),g,t))
# ================= the price
@shot(z('n8',.12))
def _(s,t,T,W,H):
    B=((o1,.25,RD,-1),(o3,.24,BL,-1),(o2,.22,YL,.4),(o4,.25,GN,.9),(o5,.22,PK,1.4));x=-.6+.45*t;h=.10*E3((t-1.2)/.8);return s.go(t,T,W,H,'sadak',((-.4,-4.2,1.25),(.0,-3.9,1.4)),((-.2,0,1.7),(.2,0,1.9)),62,'din',[('omar',{**chal(t*1.05),'air':1},face('normal' if t<1.3 else 'hairan',look=(.3,-.8 if t>1.3 else 0)),(x,0,h),P0+.6)],[(s.g0((x,0,h),1.02),o,inf(t,q,r),c,i) for i,(o,r,c,q) in enumerate(B)])
@shot(z('n9',.20))
def _(s,t,T,W,H):
    B=((o1,.27,RD),(o2,.24,YL),(o3,.26,BL),(o4,.27,GN),(o5,.24,PK));p=(.55,0,.15+.75*t);p2=(-1.8,1.,2.4+.4*t);return s.go(t,T,W,H,'sadak',((-.2,-3.6,.6),(-.3,-3.9,.7)),((.2,0,1.8),(0,0,3.2)),(64,70),'din',[('nani',hawa(t+2),face('bore'),p2,P0+.3),('omar',hawa(t*1.4),face('dara',look=(0,.9),sweat=.2),p,P0-.1),('nila',{**khada(t),'head':(0,.12,0)},face('hairan',look=(.5,-1)),(-1.2,-.4),P0+.35)],[(s.g0(p,1.02),o,r,c,i) for i,(o,r,c) in enumerate(B)]+[(s.g0(p2,.9),o,.25,c,i+4) for i,(o,c) in enumerate(((o1,PK),(o2,YL),(o3,GN),(o4,BL)))]+[(s.g0((-1.2,-.4),.86),(-.05,1.2),.24,VI,9),(s.g0((-1.2,-.4),.86),(-.42,1.0),.18,YL,11)])
RK=[(-.78+.26*i,.74+.05*(i%2),.90,.14,i) for i in range(7)]+[(-.52+.26*i,.80,1.10,.13,i+7) for i in range(5)]
@shot(z('n10',.12))
def _(s,t,T,W,H):return s.go(t,T,W,H,'dukaan',((1.2,-3.1,1.7),(.6,-2.5,1.5)),((0,.9,1.1),(0,.9,1.15)),60,'ghar_din',[('dukan',{**khada(t),'hR':dict(p=(.45,.35,1.05),hand='open',dir=(.7,.4,.3),z='top'),'hL':dict(p=(-.45,.35,1.05),hand='open',dir=(-.7,.4,.3),z='top')},face('chamak'),(0,1.65),P0),('bilal',{**khada(t),'head':(-.2,0,0)},face('soch'),(1.15,-.1),P0-1.9)],[((1.15,.02,.9),(.05,1.2),.25,GN,1),((1.15,.02,.9),(-.3,1.0),.2,OR,2),((0,1.78,1.),(.10,1.35),.22,RD,5),((0,1.78,1.),(-.32,1.2),.18,YL,6)],[pat(RK).at()])
@shot(z('s2',.12))
def _(s,t,T,W,H):
    b=.05*abs(S(t*8));return s.go(t,T,W,H,'dukaan',((-.3,-1.6,1.25),(-.15,-1.1,1.3)),(0,1.6,1.45),58,'ghar_din',[('dukan',{**khada(t),'lean':.08,'hR':dict(p=(.50,.30,1.12+b),hand='flat',dir=(.7,.5,.05),z='top'),'hL':dict(p=(-.40,.30,1.10),hand='open',dir=(-.5,.3,1),z='top')},s.bol('s2','chamak','shout',mouth='shout' if s.mouth(s.now,'s2')>.08 else 'grin'),(0,1.65),P0)],[((0,1.78,1.),(.12,1.35),.22,RD,5),((0,1.78,1.),(-.32,1.2),.18,YL,6)],[pat(RK).at(),pat([(0,0,0,.20,2)]).at((-.60,1.28,1.36+b),Rz(.3))])
def bojh(t,i=0):return {**khada(t+i),'lean':.12,'hip':(0,0,-.08),'hL':dict(p=(-.12,.36,.72),hand='open',dir=(.3,.7,.2),z='top'),'hR':dict(p=(.12,.36,.72),hand='open',dir=(-.3,.7,.2),z='top')}
def patthar(p,h,sz=1.,i=1,r=.20):d=np.array([-S(h),C(h)]);return pat([(p[0]+d[0]*.44,p[1]+d[1]*.44,.86*sz,r,i)]).at()
@shot(a('n11',1.75))
def _(s,t,T,W,H):
    A,B,Q=[],[],[]
    for i,(n,x,v,y,c) in enumerate((('omar',-2.6,.22,.6,(RD,BL)),('nani',-1.15,.16,-.2,(PK,YL)),('nila',1.15,-.16,.2,(VI,YL)),('bilal',2.6,-.22,1.1,(GN,OR)))):
        p=(x+v*t,y);h=P0+(.7 if v>0 else -.7);q=bojh(t,i);w=chal(t*.7+i*.3,.6);A.append((n,{**w,'lean':.16,'hip':(0,0,-.07),'hL':q['hL'],'hR':q['hR']},face('thaka',sweat=.1+t*.2),p,h));Q.append(patthar(p,h,s.T[n].size,i));B+=[(s.g0(p,s.T[n].size),o,.24,c2,i+j) for j,(o,c2) in enumerate(((o1,c[0]),(o2,c[1])))]
    return s.go(t,T,W,H,'bazaar',((.4,-4.6,1.1),(-.2,-4.2,1.2)),(0,.5,1.55),64,'din',A,B,Q)
@shot(z('n11',.35))
def _(s,t,T,W,H):
    u=E3((t-.7)/.3)-E3((t-1.7)/.3);A,B=(-.75,0),(.75,0);h1,h2=P0-.35+.5*u,P0+.35-.2*u;return s.go(t,T,W,H,'bazaar',((.2,-4.0,1.3),(0,-3.2,1.35)),(0,0,1.52),58,look('din',mul=(.97,.94,.98)),[('bilal',{**bojh(t),'head':(-.25*u,0,.05)},face('dukhi',look=(.8*u-.4*(1-u),.1),mouth='o' if .9<t<1.5 else 'frown',k=.3),A,h1),('nani',{**bojh(t,2),'head':(.10*u,0,-.05)},face('dukhi',look=(-.8*u+.4*(1-u),.1),mouth='frown'),B,h2)],[(s.g0(A,.92),o1,.24,GN,1),(s.g0(A,.92),o2,.24,OR,2),(s.g0(B,.9),o1,.24,PK,4),(s.g0(B,.9),o2,.24,YL,5)],[patthar(A,h1,.92,1,.19),patthar(B,h2,.9,2,.19)])
# ================= grandpa
GA=(-2.1,.2);BA=(2.1,.2)
def dada(t,**k):return {**khada(t),'extra':jeb(),**k}
def bagh(s,t,T,W,H,e,l,f,ac,b=(),pr=(),li='din',fn=True,**k):return s.go(t,T,W,H,'padosi',e,l,f,li,ac,b,[*([s.fn.at()] if fn and fn!='toot' else []),*([s.fa.at()] if fn and fn!='toot' else []),*([s.toot.at()] if fn=='toot' else []),*pr],**k)
@shot(a('n12',1.55))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((-5.6,-5.2,1.6),(-4.9,-5.5,1.7)),((-2.5,.3,1.95),(-2.4,.3,2.15)),66,[('dada',dada(t,hL=dict(p=(-.30,.30,.95),hand='hold',dir=(0,1,0),z='top')),face('shant',blink=blink(t+2)),(-2.3,.2),P0+.1)],[bg((-2.3,.2),.95,(0,2.15))])
@shot(z('n12',.25))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((-2.6,-2.6,.35),(-2.5,-2.9,.35)),((-2.1,.2,1.9),(-2.1,.2,2.6)),(66,72),[('golu',{**khada(t),'head':(-.1,.16,0)},face('hairan',look=(.5,-.9),eyes='wide'),(-3.2,-.5),P0+.55),('dada',dada(t),face('ghamand'),GA,P0+.1)],[bg(GA,1.0,(0,2.2))])
@shot(z('k5',.10))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((-1.6,-2.6,1.25),(-1.9,-2.3,1.25)),(-2.65,-.1,1.25),54,[('golu',{**khada(t),'head':(-.1,.22,0)},s.bol('k5','khush','talk',look=(.6,-.5)),(-3.15,-.3),P0+.55),('dada',dada(t,head=(.2,-.15,0)),face('normal',look=(-.6,.4)),GA,P0-.4)],[bg(GA,.95,(0,2.1))])
@shot(a('n13',-.35))
def _(s,t,T,W,H):
    q=z('g2')-s.t0+.08;g=inf(t,q,.22);im=bagh(s,t,T,W,H,((-2.35,-2.3,1.45),(-2.3,-2.0,1.5)),((-2.05,.2,1.5),(-1.98,.2,1.58)),54,[('dada',dada(t,head=(-.15,0,.05)),s.bol('g2','bore','talk',look=(.7,-.1)) if t<q+.2 else face('dara',look=(.7,-.8),mouth='wavy',eyes='dot'),GA,P0+.2)],[bg(GA,.95+g,(-.15,2.1+g*.6))]);return FX.pop(im,*s.px((-2.1,.3,2.35)),t-q,300)
@shot(a('n13',1.75))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((-2.3,-1.35,.95),(-2.15,-1.15,.92)),((-2.1,.2,.80),(-2.1,.2,.76)),46,[('dada',{**dada(t),'kat':1,'hL':dict(p=(-.42,.12,.80)),'hR':dict(p=(.42,.12,.80))},face('shant'),GA,P0)])
@shot(z('n13',.22))
def _(s,t,T,W,H):x=-4.0+.42*t;ph=t*.75;return bagh(s,t,T,W,H,((-3.2,-4.0,.7),(-2.6,-3.8,.8)),((-3.3,.0,1.5),(-2.9,.0,1.6)),62,[('dada',{**chal(ph,.8),'lean':.12,'hip':(0,0,-.05-.03*abs(S(ph*6.28))),'extra':jeb()},face('thaka',sweat=.1+t*.15),(x,-.2),P0+.85)],[bg((x,-.2),.95,(-.25,2.1))])
@shot(a('n14',1.95))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((-1.9,-5.0,1.8),(.0,-5.4,2.0)),((-1.2,.3,1.9),(0.,.3,2.2)),(62,70),[('dada',{**dada(t),'head':(0,0,0)},face('bore',look=(-.6,0)),GA,P0-.45),('bhai',{**khada(t+1),'extra':JB_()},face('bore',look=(.6,0)),BA,P0+.45)],[bg(GA,.95,(0,2.15),i=0),bg(BA,.95,(0,2.15),i=3)])
@shot(z('n14',.25))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((1.3,-2.4,1.2),(1.5,-2.0,1.25)),((2.05,.2,1.7),(2.05,.2,1.6)),58,[('bhai',{**haath_baandh(t),'extra':JB_()},face('gussa',look=(.7,0) if t<1. else (-.8,0)),BA,P0+.2)],[bg(BA,.95,(0,2.1),i=3)])
@shot(z('k6',.12))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((-2.6,-2.3,1.2),(-2.5,-2.0,1.2)),(-2.6,-.1,1.25),54,[('golu',{**ishara((-.9,.35,.75),'L',t),'head':(-.1,.18,0)},s.bol('k6','soch','talk',look=(.6,-.6),brow=(.1,.05)),(-3.1,-.3),P0+.4),('dada',dada(t),face('bore',look=(-.8,0)),(-2.05,.2),P0-.5)],[bg((-2.05,.2),.95,(0,2.1))])
@shot(a('n15',-.10))
def _(s,t,T,W,H):
    q=z('g3')-s.t0;r=.95+.35*max(0,bounce(t-q,2,5))*(t>q);u=.12*(t>q)*abs(S((t-q)*3));return bagh(s,t,T,W,H,((-3.1,-3.0,1.3),(-2.9,-3.4,1.5)),((-2.35,.2,1.6),(-2.3,.2,1.92)),62,[('golu',{**khada(t),'head':(0,.3*(t>q),0)},face('hairan',look=(.4,-1)) if t>q else face('soch',look=(.7,-.4)),(-3.15,-.2),P0+.4),('dada',{**dada(t),'head':(0,-.05,0)},s.bol('g3','gussa','talk',look=(-.6,.1)) if t<q+.15 else face('dara',eyes='dot',mouth='line',look=(0,-.8)),(*GA,u),P0-.15)],[bg((*GA,u),r,(0,2.1+.4*(r-.95)))])
@shot(a('n15',2.05))
def _(s,t,T,W,H):
    lf=[q for q in [tukde([((-.6+.35*i+.5*t*.4,.1+.25*(i%4),1.15-.22*t-.05*(i%3)+.03*S(t*3+i)),(.08,.05,.008),(t+i,.5*i,1.)) for i in range(5)],('#e0a13c','#c96a2a'))] if q];return bagh(s,t,T,W,H,((-1.0,-1.5,1.55),(-.75,-1.05,1.35)),((-.05,.6,.72),(-.08,.6,.70)),46,[],pr=lf,li=look('din',mul=(1,.96,.9)))
@shot(z('n15',.30))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((-.9,-2.6,1.5),(-1.3,-4.6,2.3)),((0,.6,.9),(0,.6,1.5)),(52,64),[('dada',{**dada(t)},face('dukhi',look=(-.5,.2)),(-2.3,.7),P0-1.2),('bhai',{**khada(t+1),'extra':JB_()},face('dukhi',look=(.5,.2)),(2.3,.7),P0+1.2)],[bg((-2.3,.7),.95,(0,2.15)),bg((2.3,.7),.95,(0,2.15),i=3)])
chhupao=lambda c,k:(c[:,1]>3.2)&(c[:,1]<3.297)&(abs(c[:,0])<2.45)&(c[:,2]>1.115)&(c[:,2]<2.62)
def patte(t,n=14,x0=-6.,y0=.5):return [q for q in [tukde([((x0+(i*1.7)%6+4.2*t,y0+(i*.77)%2.4,.6+(i*.53)%2.6+.25*S(t*5+i)),(.12,.07,.01),(t*5+i,t*3,1.)) for i in range(n)],('#7bc950','#e0a13c','#c96a2a'))] if q]
@shot(a('n16',1.35))
def _(s,t,T,W,H):x=-3.4+.4*t;return bagh(s,t,T,W,H,((-4.6,-4.4,1.4),(-3.8,-4.2,1.4)),((-3.2,0,1.7),(-2.8,0,1.8)),64,[('dada',{**chal(t*.8,.7),'lean':.26,'head':(0,-.1,0),'extra':jeb()},face('dard',eyes='squeeze'),(x,0),P0+.85)],[bg((x,0),.95,(.75,1.95))],patte(t),li='badal',r=.03)
@shot(z('n16',.30))
def _(s,t,T,W,H):
    q=.35;rp=min(1.,max(0.,(t-q)/.45));L=[]
    for i in range(4):
        u=t-q-.22-.17*i
        if u>0:L.append((-1.945+.035*(-1)**i,-.24-.03*i,.66-1.9*u*u,.052+.012*min(1,u*6),i))
    return bagh(s,t,T,W,H,((-2.35,-1.5,.95),(-2.15,-1.15,.80)),((-2.05,0,.82),(-1.98,0,.66)),50,[('dada',{**khada(t),'kat':1,'extra':jeb(rp),'hL':dict(p=(-.44,.10,.80)),'hR':dict(p=(.44,.10,.80))},face('shant'),(-2.1,0),P0)],pr=patte(t,8,-5)+([pat(L).at()] if L else []),li='badal')
@shot(a('g4',-.10))
def _(s,t,T,W,H):
    L=[];h=.9*inn((t-.40)/.95,2)
    for i in range(6):
        u=t+.18-.16*i
        if u>0:x=-1.90+.11*((i*2)%5-1.6)*min(1,u*2.2);L.append((x,-.26-.09*(i%3),max(.075,.64+(h if i>2 else 0)-4.2*u*u),.085,i))
    return bagh(s,t,T,W,H,((-2.6,-4.2,.75),(-2.5,-4.0,.85)),((-2.0,0,.98),(-2.0,0,1.35)),58,[('dada',{**(hawa(t*1.3) if h>.01 else khada(t)),'extra':jeb(1)},face('normal',look=(0,1),mouth='o') if h<.05 else face('hairan',look=(0,1)),(-2.05,.0,h),P0+.1)],[bg((-2.05,0,h),.95,(0,2.1))],pr=[pat(L).at()]+patte(t,6,-6),li='badal')
@shot(a('k7',-.45))
def _(s,t,T,W,H):p=(-2.05,0,.9+.8*t);return bagh(s,t,T,W,H,((-1.2,-1.9,2.3),(-1.1,-2.0,2.9)),((-2.05,0,2.45),(-2.05,0,2.98)),62,[('dada',{**hawa(t),'extra':jeb(1)},s.bol('g4','dara','o',eyes='wide',sweat=.2,look=(0,.8)),p,P0)],[bg(p,.95,(0,2.1))],patte(t,8,-6),li='badal')
@shot(a('n17',-.10))
def _(s,t,T,W,H):
    j=abs(S(min(t,.9)/.9*P0))*.45;p=(-1.9,0,2.0+.9*t);return bagh(s,t,T,W,H,((-3.4,-6.0,.8),(-3.3,-6.4,.8)),((-2.2,0,2.4),(-2.1,0,2.9)),74,[('dada',{**hawa(t*1.4),'extra':jeb(1)},face('dara',look=(-.2,1)),p,P0-.1),('golu',{**khada(t),'air':1,'head':(0,.3,0),'hL':dict(p=(-.46,.10,1.48),hand='open',dir=(-.4,0,1)),'hR':dict(p=(.46,.10,1.48),hand='open',dir=(.4,0,1))},s.bol('k7','dara','shout',mouth='shout'),(-2.3,-.3,j),P0+.15)],[bg(p,.95,(0,2.1))],[s.gire()],li='badal')
@shot(z('n17',.15))
def _(s,t,T,W,H):p=(-1.0,.35,8.3+.15*t);return bagh(s,t,T,W,H,((-1.6,-2.2,12.6),(-1.6,-2.2,13.1)),((-1.5,-.15,8.6),(-1.5,-.15,8.8)),76,[('golu',{**khada(t),'head':(0,.4,0)},face('dukhi',look=(0,-1)),(-2.45,-.45),P0),('dada',{**hawa(t*1.2),'extra':jeb(1)},face('dara',look=(-.4,.9)),p,P0-.1)],[bg(p,.85,(.9,1.8,1.))],[s.gire()],li=look('badal',expo=.86))
# ================= the idea
KG=(-2.4,-.4)
@shot(z('n18',.25))
def _(s,t,T,W,H):q=.75;return bagh(s,t,T,W,H,((-2.2,-2.3,1.0),(-2.3,-1.85,1.05)),(-2.4,-.4,1.14),48,[('golu',{**khada(t),'head':(0,.25*(1-E3((t-q)/.25)),0),'hR':dict(p=(.18+.30*E3((t-q)/.2),.24,.98+.30*E3((t-q)/.2)),hand='open',dir=(.15,.1,1),z='top') if t>q-.1 else dict(p=(.285,.05,.635))},face('dukhi',look=(.2,-1)) if t<q else face('chamak'),KG,P0)],li='badal',main='golu')
@shot(z('n19',.18))
def _(s,t,T,W,H):
    k=E3(t/T);return bagh(s,t,T,W,H,((-2.6,-2.6,1.15),(-2.45,-1.35,1.12)),(-2.4,-.4,1.12),46,[('golu',{**khada(t),'hL':dict(p=(-.12,.28,1.0),hand='fist',dir=(.4,.1,1),z='top'),'hR':dict(p=(.12,.28,1.0),hand='fist',dir=(-.4,.1,1),z='top'),'headoff':(.004*S(t*45)*k,0,0)},face('soch',eyes='closed' if t<1.6 else 'squeeze',mouth='line',brow=(-.06,.2)),KG,P0)],li=look('badal',expo=1.05),main='golu')
@shot(a('n21',-.10))
def _(s,t,T,W,H):
    im=s.go(t,T,W,H,'ghar',((.35,-3.7,1.75),(.38,-3.4,1.6)),(.42,.0,.80),58,'ghar_din',[('golu',{**khada(t),'hL':dict(p=(-.10,.26,1.0),hand='flat',dir=(.6,.1,.8),z='top'),'hR':dict(p=(.10,.26,1.0),hand='flat',dir=(-.6,.1,.8),z='top')},face('dara',look=(.6,.8),mouth='wavy'),(.0,.3),P0+.3)],[((.0,.42,.76),(-.1,1.05),inf(t,.55,.24),BL,1)],[s.pani.at((.72,-.45,.012)),s.shard.at((.72,-.45,.015)),s.vase.at((.62,-.52,.22),Rx(-1.12)@Rz(.4),1.2),s.gala.at((1.12,-.55,.10),Rx(1.45)@Rz(.5),1.15),s.phul.at((.70,-.72,.01),Rz(.1),1.1)]);return FX.pop(im,*s.px((-.1,.4,1.81)),t-.55,140)
@shot(a('n22',-.10))
def _(s,t,T,W,H):
    def cp(c,r):
        c.save();c.rotate(1.57);c.scale(-1,1);R=r*4.2;c.new_path();c.rectangle(-R*.62,-R*1.5,R*1.24,R*1.6);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(.135,.02,.40);c.set_line_width(.2*r);c.stroke();c.set_source_rgb(.90,.18,.20);c.set_line_width(.34*r);c.set_line_cap(cairo.LINE_CAP_ROUND);c.move_to(-R*.12,-R*.30);c.line_to(-R*.12,-R*1.08);c.line_to(R*.26,-R*1.08);c.move_to(-R*.12,-R*.72);c.line_to(R*.16,-R*.72);c.stroke();c.new_path();c.arc(.02*R,-.70*R,.50*R,0,6.28);c.set_line_width(.18*r);c.stroke();c.restore()
    im=s.go(t,T,W,H,'kaksha',((-.45,-2.7,1.5),(-.42,-2.45,1.5)),(-.40,.35,1.42),58,'ghar_din',[('golu',{**sit(t),'hR':dict(p=(.46,.36,.86),hand='hold',dir=(0,0,1),z='top',over=cp)},face('dukhi',look=(.7,.4)),(-.34,.30),P0)],[((-.34,.44,.82),(-.28,1.05),inf(t,.5,.24),YL,1)],[s.dv.at()],hide=chhupao);return FX.pop(im,*s.px((-.62,.4,1.87)),t-.5,140)
@shot(a('n23',-.12))
def _(s,t,T,W,H):
    im=s.go(t,T,W,H,'kamra',((.5,-1.9,1.55),(.2,-1.5,1.5)),(-1.35,1.1,1.25),58,look('ghar_raat',mul=(1.,.90,.88),expo=1.2),[('golu',{**baitha(t,z=.50),'head':(-.25,0,0),'hL':dict(p=(-.14,.26,.80),hand='fist',dir=(.4,.1,.6),z='top'),'hR':dict(p=(.14,.26,.80),hand='fist',dir=(-.4,.1,.6),z='top')},face('dara',look=(.8 if t<.8 else -.7,0),mouth='wavy'),(-1.70,.75),P0+.45)],[((-1.70,.87,.76),(-.15,1.18),inf(t,.75,.24),GN,1)],[s.razai.at((-1.70,.42,.50),Rz(-.35))])
    x,y=s.px((-1.0,2.25,.86));k=W/1920;Y,X=np.mgrid[0:H,0:W].astype('f4');g=np.exp(-(((X-x*k)/(520*k))**2+((Y-y*k)/(420*k))**2))[...,None];g2=np.exp(-(((X-x*k)/(120*k))**2+((Y-y*k)/(105*k))**2))[...,None];f=im.astype('f4');im=np.clip(f+f*g*np.array([1.05,.62,.18],'f4')+g2*np.array([95,70,25],'f4'),0,255).astype(np.uint8);return FX.pop(im,*s.px((-1.85,.85,1.95)),t-.75,140)
@shot(z('n23',.35))
def _(s,t,T,W,H):im=s.go(t,T,W,H,'ghar',((-.7,-3.4,1.8),(-1.0,-3.0,1.75)),(-1.40,.5,1.32),62,look('ghar_raat',expo=1.35,mul=(.88,.82,.95)),[('golu',{**sit(t),'head':(-.15,-.08,.10)},face('dukhi',look=(.8,-.1),mouth='line') if t<.75 else face('dukhi',look=(-.3,-.9),mouth='line'),PP,P0+.25)],[(KB,(-.30,1.22),inf(t,.65,.40),RD,7)],pr=[s.cup.at(CU),s.cup.at((-.98,.30,.62))]);return FX.pop(im,*s.px((-2.16,1.,2.02)),t-.65,220)
KQ=((o1,.26,BL),(o2,.25,YL),(o3,.25,GN))
def kb(p,big=.52,n=3,skip=0):
    """the four balloons of the hero"""
    b=Kahani.g0(None,p,.8);return [(b,(o[0]*1.25,o[1]*.95),r,c,i) for i,(o,r,c) in enumerate(KQ) if i>=skip and i<n]+([(b,(.02,1.95),big,RD,7)] if big>0 else [])
@shot(a('k8',-1.75))
def _(s,t,T,W,H):
    q=.15;g=.52;h=2.0*inn((t-q-.25)/1.1,2);p=(*KG,h);im=bagh(s,t,T,W,H,((-3.2,-4.2,.7),(-3.1,-4.5,.8)),((-2.4,-.4,1.8),(-2.4,-.4,2.8)),(62,68),[('golu',hawa(t*1.4) if h>.02 else khada(t),face('soch',eyes='closed',mouth='line') if t<q+.15 else face('hairan',look=(0,.9)) if h<.6 else face('chamak'),p,P0+.05)],kb(p,g),li=look('badal',expo=1.+.22*E3((t-.5)/1.1)));return im
@shot(a('k8',-.10))
def _(s,t,T,W,H):p=(-1.6+.3*t,.0,3.+4.0*t);e=np.array((-.6,-5.2,2.6+4.2*t));g=lambda li:s.go(t,T,W,H,'padosi',tuple(e),(-1.4+.2*t,0,4.3+4.1*t),66,li,[('golu',{**hawa(t),'hL':dict(p=(-.40,.15,1.25),hand='flat',dir=(-1,.2,.4)),'hR':dict(p=(.40,.15,1.25),hand='flat',dir=(1,.2,.4))},face('hasna'),p,P0+.35)],kb(p),r=.05*S(t*2),pr=[s.fn.at(),s.fa.at()]);q=E3(t/1.1);im=g('din');return im if q>=1 else np.clip(im.astype('f4')*q+g(look('badal',expo=1.22)).astype('f4')*(1-q),0,255).astype(np.uint8)
# ================= in the sky
Z=10.2
fl=lambda t,i=0:.10*S(t*1.6+i*1.9)
def sky(s,t,T,W,H,e,l,f,ac,b=(),pr=(),li='din',**k):
    up=lambda p:tuple(np.array(p)+[0,0,Z]) if not isinstance(p[0],tuple) else tuple(up(q) for q in p)
    return s.go(t,T,W,H,'padosi',up(e),up(l),f,li,ac,b,pr,**k)
GS=lambda t:(-.35,0,Z+fl(t));KS=lambda t:(-2.0,-.1,Z+.15+fl(t,1));BS=lambda t:(2.3,.2,Z+fl(t,2))
GH=lambda t,**k:{**hawa(t*.6,.6),'extra':jeb(1),**k}
BH=lambda t,**k:{**hawa(t*.6+1,.6),'extra':jeb(khali=True),**k}
@shot(z('k8',.10))
def _(s,t,T,W,H):g,k=GS(t),KS(t);return sky(s,t,T,W,H,((-1.2,-4.9,1.3),(-1.2,-4.5,1.4)),(-1.15,0,1.8),64,[('golu',hawa(t),s.bol('k8','gussa','shout',brow=(.05,-.1),mouth='shout' if s.mouth(s.now,'k8')>.08 else 'o'),k,P0+.7),('dada',GH(t),face('dara',look=(-.7,.1)),g,P0-.5)],[bg(g,.95,(.2,2.05)),*kb(k,.45)])
@shot(z('g5',.10))
def _(s,t,T,W,H):g=GS(t);return sky(s,t,T,W,H,((-.9,-2.6,1.5),(-.75,-2.1,1.5)),(-.35,0,1.5),50,[('dada',GH(t,head=(-.1*E3(t),-.10,0)),s.bol('g5','dukhi','talk',look=(.5*E3((t-.9)/.4),.3)),g,P0-.25)],[bg(g,.95,(.2,2.05))],main='dada')
@shot(a('n24',-.12))
def _(s,t,T,W,H):k=KS(t);return sky(s,t,T,W,H,((-1.6,-2.4,1.35),(-1.7,-1.9,1.35)),(-2.0,0,1.38),50,[('golu',hawa(t,.6),s.bol('k9','soch','talk',look=(.7,-.2)) if t<1.1 else face('hairan',look=(.9,-.1)),k,P0+.4)],kb(k,.45),main='golu')
CLD=Thing()
from sets.parts import cloud as _cl
_cl(CLD,0,0,0,1.0,3)
@shot(z('n24',.45))
def _(s,t,T,W,H):
    g,k,b=GS(t),KS(t),BS(t);x=2.75+3.2*E3((t-.30)/(T-.30));return sky(s,t,T,W,H,((-.6,-6.2,1.6),(.2,-6.3,1.6)),((-.2,0,1.7),(.25,0,1.75)),66,[('golu',hawa(t),face('hairan',look=(.9,0)),k,P0+.8),('dada',GH(t),face('hairan',look=(.9,0)),g,P0+.7),('bhai',BH(t),face('dukhi',look=(-.7,.1)),b,P0-.6)],[bg(g,.95,(0,2.05)),bg(b,.95,(.1,2.05),i=3),*kb(k,.45)],[CLD.at((x,-1.0,Z+1.25),k=.88)])
@shot(a('n25',1.95))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((2.6,-.9,1.25),(3.2,.0,1.0)),(4.1,2.75,.35),50,[],pr=[pat([(3.9+.27*(i%4)+.13*(i//4%2),2.65+.05*(i%3),.22+.20*(i//4),.15,i) for i in range(4)]+[(4.05+.27*i,2.65,.44,.15,i+4) for i in range(3)]+[(4.18+.27*i,2.65,.66,.14,i+7) for i in range(2)]+[(4.32,2.65,.86,.12,3)]).at()],li='subah')
@shot(a('g6',-.20))
def _(s,t,T,W,H):b=BS(t);return sky(s,t,T,W,H,((1.9,-3.1,1.0),(2.0,-2.7,1.25)),((2.3,.2,.95),(2.3,.2,1.45)),54,[('bhai',BH(t),face('dukhi',look=(-.8,0),mouth='line',blink=blink(t+1.3)),b,P0-.25)],[bg(b,.95,(.1,2.05),i=3)])
@shot(z('g6',.55))
def _(s,t,T,W,H):g=GS(t);return sky(s,t,T,W,H,((-.7,-2.3,1.42),(-.6,-1.9,1.42)),(-.35,0,1.42),46,[('dada',GH(t,head=(-.12,0,0)),s.bol('g6','dukhi','talk',look=(.8,0),mouth='talk' if s.mouth(s.now,'g6')>.08 else 'line'),g,P0+.35)],[bg(g,.95,(0,2.05))],main='dada')
@shot(a('g7',-.10))
def _(s,t,T,W,H):g,b=GS(t),BS(t);return sky(s,t,T,W,H,((1.0,-7.8,1.4),(1.0,-7.2,1.5)),(1.0,0,1.75),58,[('dada',GH(t),face('dukhi',look=(.6,.2),mouth='line'),g,P0+.7),('bhai',BH(t),face('dukhi',look=(-.6,.2),mouth='line'),b,P0-.7)],[bg(g,.95,(0,2.05)),bg(b,.95,(0,2.05),i=3)])
@shot(z('g7',.18))
def _(s,t,T,W,H):g=GS(t);return sky(s,t,T,W,H,((-.4,-2.9,1.3),(-.35,-2.5,1.35)),(-.1,0,1.5),52,[('dada',GH(t,hR=dict(p=(.12,.28,1.05),hand='fist',dir=(-.4,.1,1),z='top')),s.bol('g7','sharm','talk',look=(.7,.1),eyes='dot',sweat=.2),g,P0+.4)],[bg(g,.95,(0,2.05))],main='dada')
@shot(z('b1',.30))
def _(s,t,T,W,H):b=BS(t);return sky(s,t,T,W,H,((2.0,-2.5,1.4),(2.1,-2.1,1.42)),(2.3,.2,1.45),48,[('bhai',BH(t),s.bol('b1','bore','talk',look=(-.7,0)),b,P0-.3)],[bg(b,.95,(0,2.05),i=3)],main='bhai')
@shot(a('n26',1.25))
def _(s,t,T,W,H):g,k,b=GS(t),KS(t),BS(t);return sky(s,t,T,W,H,((.2,-6.6,.5),(.2,-6.6,.8)),((.2,0,2.2),(.2,0,2.4)),68,[('golu',hawa(t,.5),face('soch',look=(.5,-.9)),k,P0+.4),('dada',GH(t),face('normal',look=(0,-1)),g,P0+.2),('bhai',BH(t),face('normal',look=(0,-1)),b,P0-.2)],[bg(g,.98,(0,2.05)),bg(b,.98,(0,2.05),i=3),*kb(k,.45)])
@shot(z('n26',.55))
def _(s,t,T,W,H):g=GS(t);return sky(s,t,T,W,H,((-.4,-2.9,1.45),(-.38,-2.4,1.5)),(-.35,0,1.58),50,[('dada',GH(t,head=(0,-.12+.1*E3((t-1.)/.5),0)),face('dukhi',look=(.1,.8-1.*E3((t-1.)/.5)),mouth='line',blink=blink(t+1.9)),g,P0+.25)],[bg(g,.95,(0,2.05))],main='dada')
@shot(z('g8',.10))
def _(s,t,T,W,H):g=GS(t);return sky(s,t,T,W,H,((-.3,-2.5,1.5),(-.28,-2.1,1.52)),(-.35,0,1.60),50,[('dada',GH(t,head=(0,0,.05),extra=aansu(t,jeb(1))),s.bol('g8','dukhi','talk',brow=(.1,-.45),look=(.5,0),mouth='talk' if s.mouth(s.now,'g8')>.08 else 'wavy'),g,P0+.3)],[bg(g,.95,(0,2.05))],main='dada')
@shot(a('b2',-.10))
def _(s,t,T,W,H):
    g,k,b=GS(t),KS(t),BS(t);q=.12;p=(g[0],g[1]+.12,g[2]+3.0);im=sky(s,t,T,W,H,((.1,-6.4,1.4),(.2,-6.0,1.5)),(.2,0,1.95),66,[('golu',hawa(t,.5),face('hairan',look=(.5,-.6)),k,P0+.5),('dada',GH(t),face('hairan',eyes='squeeze' if t<.4 else 'wide'),g,P0+.4),('bhai',BH(t),face('hairan',look=(-.6,-.4)),b,P0-.5)],([bg(g,.95*(1+.15*t/q),(0,2.05))] if t<q else [])+[bg(b,.95,(0,2.05),i=3),*kb(k,.45)],phat(p,t-q,VI,34,1.7));im=FX.pop(im,*s.px(p),t-q,420);return FX.flash(im,.7*(1-(t-q)/.10)) if q<t<q+.10 else im
@shot(z('b2',.15))
def _(s,t,T,W,H):b=BS(t);return sky(s,t,T,W,H,((2.1,-2.2,1.38),(2.15,-1.8,1.4)),(2.3,.2,1.43),46,[('bhai',BH(t,head=(0,0,-.05),extra=aansu(t,jeb(khali=True))),s.bol('b2','pyaar','talk',eyes='dot',brow=(.1,-.45),look=(-.6,0),mouth='talk' if s.mouth(s.now,'b2')>.08 else 'smile'),b,P0-.3)],[bg(b,.95,(0,2.05),i=3)],main='bhai')
@shot(a('n27',-.10))
def _(s,t,T,W,H):
    g,b=GS(t),BS(t);q=.10;p=(b[0],b[1]+.12,b[2]+3.0);k=KS(t);im=sky(s,t,T,W,H,((.4,-6.6,1.2),(.4,-6.2,1.4)),(.35,0,1.95),66,[('golu',hawa(t,.5),face('hasna') if t>.4 else face('hairan',look=(.6,-.5)),k,P0+.7),('dada',GH(t),face('hasna' if t>.4 else 'hairan',eyes='happy' if t>.4 else 'wide'),g,P0+.6),('bhai',BH(t),face('hasna' if t>.4 else 'hairan',eyes='squeeze' if t<.4 else 'happy'),b,P0-.6)],([bg(b,.95*(1+.15*t/q),(0,2.05),i=3)] if t<q else [])+kb(k,.45),phat(p,t-q,VI,34,1.7));im=FX.pop(im,*s.px(p),t-q,420);return FX.flash(im,.7*(1-(t-q)/.10)) if q<t<q+.10 else im
JH=lambda t:(.35,0,Z+.02*S(t*3));JB=lambda t:(1.45,.05,Z+.02*S(t*3+1))
@shot(a('n27',1.45))
def _(s,t,T,W,H):
    u=E3(t/.7);g=lerp(GS(0),JH(t),u);b=lerp(BS(0),JB(t),u);A={**hawa(t,.4),'hL':dict(p=(-.30,.42,1.0),hand='flat',dir=(-.4,.8,.2),z='top')};B={**hawa(t+1,.4),'hR':dict(p=(.30,.42,1.0),hand='flat',dir=(.4,.8,.2),z='top')};return sky(s,t,T,W,H,((.35,-4.9,1.5),(.5,-4.4,1.45)),((.15,0,1.62),(.3,0,1.55)),60,[('dada',{**A,'extra':jeb(1)},face('pyaar',eyes='happy'),tuple(g),P0+.6),('bhai',{**B,'extra':jeb(khali=True)},face('pyaar',eyes='happy'),tuple(b),P0-.6),('golu',hawa(t,.5),face('khush',eyes='happy'),KS(t),P0+.7)],kb(KS(t),.45))
@shot(a('g9',-.06))
def _(s,t,T,W,H):
    d=E3((t-.55)/.3);f=lambda sg:face('khush',eyes='happy') if t<.3 else face('normal',look=(0,1. if t>.6 else 0),eyes='wide' if t>.8 else 'dot',mouth='line');return sky(s,t,T,W,H,((.0,-5.0,2.0),(.1,-4.7,2.5)),((.25,0,1.45),(.3,0,1.25)),62,[('dada',{**hawa(t*.1,.1),'head':(0,-.30*d,0),'extra':jeb(1)},f(1),JH(0),P0+.45*(1-d)),('bhai',{**hawa(t*.1+1,.1),'head':(0,-.30*d,0),'extra':jeb(khali=True)},f(-1),JB(0),P0-.45*(1-d)),('golu',hawa(t,.5),face('khush') if t<.7 else face('dara',look=(.8,.3)),KS(t),P0+.8)],kb(KS(t),.45))
@shot(z('g9',.10))
def _(s,t,T,W,H):return sky(s,t,T,W,H,((.5,-2.0,1.45),(.48,-1.75,1.45)),(.35,0,1.42),46,[('dada',{**hawa(0,.1),'head':(0,.05,0)},s.bol('g9','dara','talk',eyes='wide',pupil=.6,look=(0,0),mouth='talk' if s.mouth(s.now,'g9')>.08 else 'grit'),JH(0),P0)],main='dada')
@shot(a('n28',-.12))
def _(s,t,T,W,H):
    u=max(0.,(t-.06)/(T-.06));y=-2.0*u**1.7;f=E3(u/.80);g=(lerp(.35,.10,f),0,Z+y);b=(lerp(1.45,1.70,f),.05,Z+y-.02);k=tuple(lerp(np.array((-3.6,-.2,Z+1.8)),np.array((.90,-.05,Z-2.0+1.10)),inn(u/.86,1.6)))
    k=(k[0],k[1],k[2]+.55*S(P0*min(1,u/.86)));c=.90;gr=u>.84;hl=lambda x,z_:dict(world=(x,-.02,z_),hand='fist',z='top');A=girna(t);B=girna(t+.3);K={**udo(t),'tilt':-.15,'air':1,'hL':dict(p=(-.42,.30,.55),hand='open',dir=(-.6,.4,-.7),z='top'),'hR':dict(p=(.42,.30,.55),hand='open',dir=(.6,.4,-.7),z='top')}
    if gr:K={**hawa(t),'hL':hl(c+.32,k[2]+.40),'hR':hl(c-.32,k[2]+.40)};A={**A,'hL':hl(c-.32,k[2]+.40)};B={**B,'hR':hl(c+.32,k[2]+.40)}
    im=s.go(t,T,W,H,'padosi',(.8,-6.2,Z+2.0+y*.55),(.75,0,Z+1.75+y*.8),66,'din',[('dada',{**A,'extra':jeb(1)},face('dara',mouth='shout',k=1.),g,P0+.1),('bhai',{**B,'extra':jeb(khali=True)},face('dara',mouth='shout',k=.9),b,P0-.1),('golu',K,face('gussa',mouth='grit'),k,P0+(.4 if not gr else 0))],kb(k,.5),r=.05*S(t*9)*math.exp(-t));return FX.speedlines(im,960,1350,.65*min(1,t*3),int(t*15))
# hero holds both: positions relative to a height h
def teeno(s,t,h,fk,fg,fb,big=.55,skip=0,i=0,shk=0.):
    """the hero holds one hand of each man; h = height of the men's feet"""
    kz=h+1.10+.02*S(t*3);k=(0,-.05,kz);j=.02*S(t*40)*shk;hh=kz+.42;gx=(-.80+j,0,h);bx=(.80+j,0,h);w=lambda x:dict(world=(x,-.03,hh-.07),hand='fist',dir=(0,0,1),z='top');wk=lambda x:dict(world=(x,-.05,hh+.05),hand='fist',dir=(0,0,-1),z='top');fr=lambda sg:dict(p=(sg*.44,.08,.86+.06*S(t*4+sg)),hand='open',dir=(sg*.8,.1,-.3))
    A=[('dada',{**hawa(t*.9,.7),'hL':w(-.33),'hR':fr(1),'side':.06*S(t*2),'extra':jeb(1)},fg,gx,P0+.12),('bhai',{**hawa(t*.9+1,.7),'hR':w(.33),'hL':fr(-1),'side':.06*S(t*2+1),'extra':jeb(khali=True)},fb,bx,P0-.12),('golu',{**khada(t),'air':1,'side':.03*S(t*2),'hL':wk(.33),'hR':wk(-.33),'fL':dict(p=(-.10,.05*S(t*5),-.02),pitch=.3),'fR':dict(p=(.10,-.05*S(t*5),-.02),pitch=.3)},fk,k,P0)]
    return A,kb(k,big,skip=skip),k
@shot(a('n28',1.75))
def _(s,t,T,W,H):
    h=8.2-.35*S(t*7)*math.exp(-2.6*t);A,B,k=teeno(s,t,h,face('dard',eyes='squeeze',mouth='grit',sweat=.2+t*.3) if t<.9 else face('thaka',mouth='grit'),face('hairan'),face('hairan'));return s.go(t,T,W,H,'padosi',((.4,-6.6,h+1.2),(.2,-6.2,h+1.5)),((0,0,h+1.9),(0,0,h+2.0)),66,'din',A,B)
@shot(a('k11',-.06))
def _(s,t,T,W,H):
    h=8.2;A,B,k=teeno(s,t,h,face('soch',look=(0,-1) if t<.7 else (0,1),mouth='line'),face('dara',look=(.4,-.6)),face('dara',look=(-.4,-.6)));return s.go(t,T,W,H,'padosi',((.5,-3.2,h+3.9),(.4,-3.3,h+4.3)),((0,0,h+1.6),(0,0,h+1.4)),62,'din',A+[('ammi',{**khada(t),'head':(0,.4,0)},face('hairan',look=(0,-1)),(.6,-2.2),P0)],B)
def kaho(s,t,T,W,H,line,h,skip,mood,**k):
    A,B,q=teeno(s,t,h,s.bol(line,mood,'shout',mouth='shout' if s.mouth(s.now,line)>.08 else 'line',**k),face('hairan',look=(.5,-.7)),face('hairan',look=(-.5,-.7)),skip=skip);return s.go(t,T,W,H,'padosi',((.3,-4.1,h+2.2),(.15,-3.6,h+2.3)),((0,0,h+2.2),(0,0,h+2.25)),64,'din',A,B)
def gira(s,t,T,W,H,h0,h1,skip,c,gr=False):
    """a balloon bursts, everybody drops from h0 to h1"""
    q=.34;h=lerp(h0,h1,back(min(1,max(0,t-q-.05)/.45),1.2));o=KQ[skip][0];p=(o[0]*1.25,-.15,h0+1.10+.76+o[1]*.95);A,B,k=teeno(s,t,h,face('dara',look=(.5*np.sign(o[0]),-1),mouth='wavy') if t<q else face('dara',mouth='shout',k=.9),face('dara',mouth='wavy' if t<q else 'shout',k=.8),face('dara',mouth='wavy' if t<q else 'shout',k=.8),skip=skip+(t>q),shk=t>q)
    if t<q:B=[(b,o_,r*(1+.45*E3(t/q)) if i==0 else r,c_,n) for i,(b,o_,r,c_,n) in enumerate(B)]
    im=s.go(t,T,W,H,'padosi',(.4,-6.4,h*.7+h0*.3+1.6),(0,0,h*.8+h0*.2+2.2),66,'din',A,B,phat(p,t-q,c,26,1.0));im=FX.pop(im,*s.px(p),t-q,260);return FX.speedlines(im,960,1300,.4*(1-(t-q)/(T-q)),int(t*15)) if t>q+.05 else im
def neeche(s,t,T,W,H,line,k,f):
    """mom in the garden looks up"""
    return bagh(s,t,T,W,H,((.9-.3*k,-4.3+.45*k,2.0),(.85-.3*k,-4.0+.45*k,1.95)),(.6,-2.2,1.46),54-4*k,[('ammi',{**khada(t),'head':(0,.30,0),'hL':dict(p=(-.235,.05,.74),hand='fist',dir=(1,.2,-.2),pole=(-1,-.3,.1)),'hR':dict(p=(.235,.05,.74),hand='fist',dir=(-1,.2,-.2),pole=(1,-.3,.1))},f,(.6,-2.2),P0+.05)],main='ammi')
@shot(z('k11',.08))
def _(s,t,T,W,H):return kaho(s,t,T,W,H,'k11',8.2,0,'dard',eyes='squeeze')
@shot(a('m4',-.04))
def _(s,t,T,W,H):return gira(s,t,T,W,H,8.2,6.2,0,BL)
@shot(a('k12',-.08))
def _(s,t,T,W,H):return neeche(s,t,T,W,H,'m4',0,s.bol('m4','hairan','talk',look=(0,-.8)))
@shot(z('k12',.08))
def _(s,t,T,W,H):return kaho(s,t,T,W,H,'k12',6.2,1,'dard',eyes='squeeze')
@shot(a('m5',-.04))
def _(s,t,T,W,H):return gira(s,t,T,W,H,6.2,4.2,1,YL)
@shot(a('k13',-.08))
def _(s,t,T,W,H):return neeche(s,t,T,W,H,'m5',.9,s.bol('m5','gusse_me_chillana','shout',look=(0,-1),mouth='shout' if s.mouth(s.now,'m5')>.08 else 'flat'))
@shot(z('k13',.08))
def _(s,t,T,W,H):return kaho(s,t,T,W,H,'k13',4.2,2,'rona',eyes='squeeze')
@shot(a('n29',-.08))
def _(s,t,T,W,H):return gira(s,t,T,W,H,4.2,1.0,2,GN)
MM=(1.75,-.5)
@shot(z('n29',.28))
def _(s,t,T,W,H):
    h=.30+.04*S(t*3);A,B,k=teeno(s,t,h,face('normal',look=(0,-1)),face('normal',look=(.4,-.8)),face('normal',look=(-.4,-.8)),skip=3);return bagh(s,t,T,W,H,((-.9,-6.0,1.4),(-.5,-5.7,1.6)),((.2,0,2.3),(.3,0,2.7)),66,A+[('ammi',{**khada(t),'head':(0,.2,0)},face('soch',look=(-.6,-.7)),MM,P0-.6)],B,li=look('din',mul=(1.,.985,.96)))
@shot(z('k14',.22))
def _(s,t,T,W,H):
    h=.30;A,B,k=teeno(s,t,h,s.bol('k14','dukhi','talk',look=(.7,.4),brow=(.05,-.35)),face('shant'),face('shant'),skip=3);return bagh(s,t,T,W,H,((.45,-2.6,2.85),(.30,-2.15,2.87)),(.0,0,2.95),48,[A[2]],B,li=look('din',mul=(1.,.985,.96)),main='golu')
@shot(a('m6',-.10))
def _(s,t,T,W,H):
    q=.16;lt=.40;h=.30;A,B,k=teeno(s,t,h,face('dara'),face('hairan'),face('hairan'),skip=3,big=.55 if t<q else 0);p=(.02,.1,h+1.10+.76+1.95);u=min(1,max(0,(t-q-.03)/lt));l=u>=1;tl=t-q-.03-lt;G=[]
    for n,a0,a1,e,sg in(('dada',(-.80,0,h),(-1.05,-.80,0),jeb(1),1),('bhai',(.80,0,h),(-.12,-.95,0),jeb(khali=True),-1)):
        if t<q:G=A[:2];break
        if not l:G.append((n,{**girna(t),'extra':e},face('dara',mouth='shout',k=.9),tuple(lerp(np.array(a0),np.array(a1),u)+[0,0,.35*S(u*P0)]),P0+.15*sg))
        else:G.append((n,{**zameen_(t+sg),'extra':e,'squash':1-.28*math.exp(-9*tl)*C(tl*26)},face('dard') if tl<.40 else face('hasna'),a1,P0+.35*sg))
    w=min(1,max(0,(t-q-.03)/.55));w_=E3(w);kp=tuple(lerp(np.array((0,-.05,h+1.10)),np.array((1.10,-.60,.0)),w_)+[0,0,.55*S(w*P0)])
    kd=A[2] if t<q else ('golu',{**(hawa(t) if w<1 else khada(t)),**(dict(air=1) if w<1 else {}),'lean':.12*w,'hL':dict(p=(-.15,.40,.95),hand='flat',dir=(-.2,.8,.2)),'hR':dict(p=(.15,.40,.95),hand='flat',dir=(.2,.8,.2))},face('dara',eyes='squeeze') if w<1 else face('shant',eyes='closed'),kp,P0+.65)
    pr=phat(p,t-q,RD,24,1.2)
    if l:pr+=[dhool([((-.6+.75*C(i*.7)*(.5+1.6*min(1,tl*2.5)),-.95+.45*S(i*.7)*(.5+1.6*min(1,tl*2.5)),.10+.10*(i%3)),.17*(1-min(1,tl*1.7))) for i in range(9)])] if tl<.55 else []
    if l and tl<1.:pr+=[tukde([(q_,(w_2[0],.07,.045),v_) for q_,w_2,v_ in fling(9,(-.55,-1.1,.35),tl+.03,8,speed=(.6,2.2),up=(2.6,4.4),size=(.35,.65))],('#ffffff',))]
    im=bagh(s,t,T,W,H,((-.3,-5.6,1.5),(.0,-5.2,1.4)),((.2,0,1.9),(.2,-.4,1.15)),(64,58),[*G,('ammi',{**khada(t),'lean':.10*w_,'hL':dict(p=(-.14,.42,.85),hand='flat',dir=(.3,.7,.1),z='top'),'hR':dict(p=(.14,.42,.85),hand='flat',dir=(-.3,.7,.1),z='top')},face('hairan',look=(-.6,-.4)) if w<1 else face('dukhi',look=(-.4,.6),mouth='smile'),(1.75,-.68),P0-.7),kd],B,[q_ for q_ in pr if q_],li=look('din',mul=(1.,.985,.96)),fn='toot' if l else True);im=FX.pop(im,*s.px(p),t-q,300);return FX.pop(im,*s.px((-.6,-.9,.2)),tl,420) if l else im
@shot(z('m6',.90))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((1.0,-3.6,1.25),(1.12,-3.0,1.28)),(1.33,-.55,1.24),50,[('ammi',{**khada(t),'hip':(0,0,-.10),'lean':.16,'head':(0,-.14,.10),'hL':dict(p=(-.16,.34,.80),hand='flat',dir=(.5,.6,.1)),'hR':dict(world=(.86,-.52,.86),hand='flat',dir=(-.6,-.2,.4))},s.bol('m6','pyaar','talk',eyes='closed' if t>.9 else 'dot',look=(-.5,.5)),(1.56,-.46),P0-.55),('golu',{**khada(t),'lean':.12,'head':(0,0,.14),'hL':dict(p=(-.10,.30,.80),hand='flat',dir=(.3,.7,.1)),'hR':dict(world=(1.42,-.78,.80),hand='flat',dir=(1,.1,.15),z='top')},face('shant',eyes='closed'),(1.05,-.66),P0+.62)],li=look('din',mul=(1.,.985,.96)),fn='toot')
@shot(a('n30',-.15))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((-1.3,-4.6,1.0),(-1.1,-4.2,1.0)),(-.58,-.85,.72),50,[('dada',{**zameen_(t),'extra':jeb(1),'squash':1+.025*S(t*15),'head':(-.25,0,.08)},face('hasna'),(-1.05,-.80),P0+.35),('bhai',{**zameen_(t+1),'extra':jeb(khali=True),'squash':1+.025*S(t*14+1),'head':(.25,0,-.08)},face('hasna'),(-.12,-.95),P0-.35)],li=look('din',mul=(1.,.985,.96)),fn='toot')
# ================= the next day
CD,CB=(-1.12,.60),(1.12,.60)
def shatranj(t,i=0,**k):return {**baitha(t+i),'extra':jeb(khali=True) if i else jeb(1),'desk':1,'hL':dict(p=(-.15,.42,.72),hand='flat',dir=(.5,.7,0)),'hR':dict(p=(.15,.42,.72),hand='flat',dir=(-.5,.7,0)),**k}
@shot(z('n30',.45))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((-.6,-3.4,1.4),(0.,-4.9,1.9)),((0,.6,1.0),(0,.8,1.45)),(56,64),[('dada',shatranj(t),face('khush',look=(.5,.4)),CD,P0+.95),('bhai',shatranj(t,1),face('khush',look=(-.5,.4)),CB,P0-.95),('golu',khada(t),face('khush',look=(0,.4)),(.0,1.75),P0)],pr=[s.oont.at((.05,.55,.634))],li='subah',fn=False)
@shot(z('r2',.22))
def _(s,t,T,W,H):
    q=.70;p=(0,0,2.55);im=s.go(t,T,W,H,'schoolyard',((.5,-4.4,1.25),(.45,-4.0,1.3)),(.50,-.2,1.85),62,'din',[('rocco',{**khada(t),'lean':.08,'hL':dict(p=(-.2,.1,.70),hand='fist'),'hR':dict(p=(.2,.1,.70),hand='fist')},s.bol('r2','sharm','shout',eyes='squeeze',laal=.7),(0,-.2),P0+.5),('zara',khada(t),face('normal',look=(-.6,-.1)),(1.25,-.1),P0-.5)],[(s.g0((1.25,-.1),.9),(.22,1.15),.2,PK,3)],pr=dil((0,-.1,1.0),(.0,1.55),.95,t) if t<q else phat(p,t-q,PK,20));return FX.pop(im,*s.px(p),t-q,220)
@shot(z('z3',.65))
def _(s,t,T,W,H):q=a('z3')+.30-s.t0;p=(1.40,.02,1.98);im=s.go(t,T,W,H,'schoolyard',((.6,-2.9,1.3),(.7,-2.6,1.3)),(.66,-.1,1.42),56,'din',[('rocco',khada(t),face('hairan',laal=.6,look=(.6,0)) if t<.9 else face('pyaar'),(.15,-.2),P0+.5),('zara',{**khada(t),'head':(.1,0,.12)},s.bol('z3','shaitan','talk',look=(-.5,0),blush=1),(1.28,-.1),P0-.35)],[(s.g0((1.28,-.1),.9),(.12,1.12),.2,PK,3)] if t<q else [],phat(p,t-q,PK,14));return FX.pop(im,*s.px(p),t-q,150)
@shot(z('n31',.55))
def _(s,t,T,W,H):
    k=E3(t/T);im=s.go(t,T,W,H,'sadak',((.8,-4.6,1.5),(.1,-2.5,1.22)),((0,0,1.35),(0,-.3,1.20)),(62,50),'din',[('omar',chal(t),face('hasna'),(-2.4+.6*t,1.6),P0+.8),('nani',chal(t+.3),face('khush'),(3.6-.4*t,1.9),P0-.8),('bilal',haath_hilao(t),face('hasna'),(1.45,1.0),P0-.2),('golu',{**khada(t),'head':(0,0,.08)},face('khush',brow=(.10,-.1),brow2=(-.02,.1),blink=blink(t+1.1)),(0,-.3),P0)],[((1.45,1.1,.9),(.0,1.2),.2,GN,1)]);return im
@shot(z('b3',.45))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((-.9,-1.6,1.45),(-.6,-1.45,1.45)),(.80,.6,1.10),56,[('bhai',shatranj(t,1,hR=dict(p=(.05,.62-.10*(t<.3),.86-.06*E3(t/.3)),hand='hold',dir=(0,.8,-.5),z='top')),s.bol('b3','ghamand','talk',look=(-.6,.1)),CB,P0-.60)],pr=[s.oont.at((.05,.55,.634))],li='din',fn=False)
@shot(z('b4',.35))
def _(s,t,T,W,H):
    if t<.62:return bagh(s,t,.62,W,H,((-.35,-.95,1.25),(-.62,-.62,1.05)),((.0,.55,.68),(-.52,.36,.70)),42,[],pr=[s.oont.at((-.56,.33,.62),k=1.25)],fn=False)
    u=t-.62;return bagh(s,u,T-.62,W,H,((.2,-1.7,1.35),(.35,-1.35,1.35)),(1.05,.6,1.12),50,[('bhai',shatranj(t,1,lean=.16),s.bol('b4','gussa','talk',eyes='half',look=(-.6,0),brow=(-.05,.3),brow2=(.12,.05)),CB,P0-.55)],pr=[s.oont.at((-.56,.33,.62),k=1.25)],fn=False,main='bhai')
@shot(z('g10',.18))
def _(s,t,T,W,H):return bagh(s,t,T,W,H,((-.7,-1.8,1.2),(-.85,-1.35,1.2)),(-1.12,.6,1.08),48,[('dada',shatranj(t,head=(.1,0,0)),s.bol('g10','sharm','talk',eyes='dot',look=(-.8,-.3) if t<.75 else (.5,0),sweat=.15+t*.2,mouth='talk' if s.mouth(s.now,'g10')>.08 else 'line'),CD,P0+.30)],pr=[s.oont.at((-.56,.33,.62),k=1.25)],fn=False,main='dada')
@shot(z('g10',4.3))
def _(s,t,T,W,H):
    q,q2=.30,1.35;r=inf(t,q,.24)+(.62*max(0,bounce(t-q2,2,6)) if t>q2 else 0);u=1.15*inn((t-q2-.35)/1.9,2);p=(CD[0],CD[1],u)
    f=face('normal',eyes='dot',mouth='line',look=(0,-.8)) if t<q2 else face('sharm',look=(.6,.2),mouth='grin',eyes='dot',sweat=.4);im=bagh(s,t,T,W,H,((.0,-4.4,1.35),(.0,-5.4,1.7)),((0,.6,1.5),(0,.6,2.45)),(60,74),[('dada',{**shatranj(t),'air':1},f,p,P0+.6),('bhai',{**shatranj(t,1),'head':(0,.25*E3((t-q2)/.4),0),**(dict(hL=dict(p=(.13,.21,.62),hand='rest',dir=(1,.1,.15),z='top'),hR=dict(p=(-.13,.23,.58),hand='rest',dir=(-1,.1,.15),z='top')) if t>q2+.6 else {})},face('bore',look=(-.6,-.1-.8*E3((t-q2)/1.5)),blink=blink(t+.6)),CB,P0-.6),('golu',{**khada(t),'head':(0,.1,0)},face('hairan',look=(-.6,-.6)) if t<2.4 else face('hasna'),(.0,1.9),P0)],[((p[0],.75,u+.85),(.0,1.15+.9*min(1,r)),r,RD,1)],[s.oont.at((-.56,.33,.62),k=1.25)],fn=False);return FX.pop(im,*s.px((CD[0],.7,2.15)),t-q,150)
# ----------------
for n,e,f in SH:setattr(Kahani,n,f)
Kahani.cuts=[(n,round(e,3)) for n,e,f in SH];Kahani.END=round(SH[-1][1],3)

# ================= music and sound
MUSIC=dict(raag='bilawal',sa=50,tempo=112,seed=NAAM,motif=[(0,.5),(2,.5),(4,1),(6,.5),(4,.5),(2,.5),(3,.5),(1,1)])
MIX=dict(sangeet=-13,asar=-15,fade_in=4,fade_out=5)
def _st(n):return ([0.]+[e for _,e,_ in SH])[n-1]
def music(M):
    b=lambda k,x,y,*q,**w:M.bed(k,x,y-.05,*q,**w)
    b('masti',0,_st(5),.5,.75);b('samjhao',_st(5),_st(8),.4,.5);b('rahasya',_st(8)+.3,_st(12),.35,.55,False);M.motif('bassoon',_st(10),0,.5,55,_st(12),2);b('masti',_st(13),_st(17),.45,.7)
    b('masti',_st(17),_st(20),.5,.75);b('samjhao',_st(20),_st(24),.35,.6,False);b('pyaar',_st(24),_st(27),.35,.5,False);b('masti',_st(27),_st(28),.5,.7,False)
    b('samjhao',_st(28),_st(30),.45,.65);b('masti',_st(30),a('n11',1.75),.5,.7);b('udaas',a('n11',1.8),_st(34),.3,.4,False)
    b('rahasya',_st(34),_st(39),.35,.5,False);M.motif('clarinet',_st(35),1,.5,55,_st(39),3);b('samjhao',_st(39),_st(43),.35,.5,False);b('udaas',_st(43),_st(46),.35,.55,False);M.motif('piano',_st(44),1,.75,52,_st(46),2)
    b('tanav',_st(46),_st(52),.4,.95);b('rahasya',_st(52),_st(54),.3,.5,False);b('raat',_st(54),_st(58),.3,.55,False);M.motif('musicbox',_st(54),1,.5,48,_st(58),3)
    b('jeet',_st(58)+.4,_st(60),.6,1.);M.motif('strings',_st(58)+.6,1,.5,70,_st(60),1)
    b('raat',_st(60),_st(63),.35,.5,False);b('pyaar',_st(63),_st(67),.35,.5,False);b('udaas',_st(67),_st(71),.3,.4,False);M.motif('piano',_st(67),1,1.,48,_st(71),2)
    M.motif('piano',_st(71),1,.75,50,_st(73)-.1,1);b('jeet',_st(73)+.15,_st(74),.4,.6,False);b('pyaar',_st(74),_st(77),.6,.9);M.motif('bansuri',_st(75),1,.5,64,_st(77),2)
    b('jung',_st(79),_st(80),.6,.9);b('samjhao',_st(80),_st(82),.45,.65);b('masti',_st(82),_st(90),.6,.9);b('udaas',_st(90),_st(92),.3,.45,False);b('pyaar',_st(92)+.3,_st(95),.55,.85);M.motif('strings',_st(93),1,.75,62,_st(95),1)
    b('pyaar',_st(95),_st(96),.45,.6);b('masti',_st(96),_st(98),.5,.65);b('samjhao',_st(98),_st(99),.4,.5);b('rahasya',_st(99),_st(102),.3,.45,False);b('masti',_st(102)+1.2,Kahani.END-.2,.6,.85,False)
def sound(A):
    P=lambda t,g=.26,p=0.,k=1.:A('pop-1',t,g,p,k);G=lambda t,g=.20,p=0.,k=1.4:A.slide(t,300*k,620*k,.16,g*.22)
    def F(t,g=.5,p=0.,k=1.):A('pop-1',t,g,p,k*.8);A('slap-1',t+.005,g*.45,p,1.3)
    A.amb('wind-1',0,_st(4),.05,0);A.amb('crowd-1',_st(4),_st(5),.03,0,200,2400);A('dishes-1',_st(5)+.35,.12,.1)
    P(_st(8)+.35,.3,.1,1.);A('spring-1',_st(9)+.2,.08,.1);P(_st(11)+.12,.32,-.1,.85);F(_st(14)+.10,.42,.1);F(_st(14)+.34,.5,-.2,.9);F(_st(15)+1.05,.42,.2)
    A.amb('bird-1',_st(17),_st(18),.05,.2);P(a('s1')+.55,.34,.2,.8);A('spring-1',a('s1')+.75,.16,.2);A.amb('clock_tick-1',_st(20)+.9,_st(22),.10);P(_st(21)+.55,.3,-.1,1.1);P(_st(21)+.95,.3,.1,1.25);P(_st(21)+1.30,.26,.3,.95);P(_st(22)+.2,.24,-.3,1.);F(a('t2')+.9,.4)
    A.heart(_st(25),_st(26),88,100);A('spring-1',_st(27)+.28,.26,-.1);A.slide(_st(27)+.45,260,700,.9,.05)
    A.amb('traffic-1',_st(28),_st(30),.03);[P(_st(28)+q,.24,.1*i,.9+.15*i) for i,q in enumerate((.4,.9,1.4))];A.slide(_st(29)+.1,240,520,1.8,.04)
    A('props-shop-bell',_st(30)+.1,.16);A('impactMining_000',_st(31)+.1,.16);A.steps([_st(32)+.25+.42*i for i in range(4)],'pakka',.20)
    A.slide(z('g2',.08),200,360,.4,.07);A.steps([_st(39)+.2+.62*i for i in range(3)],'ghaas',.35);A('impactMining_001',_st(39)+.25,.10);A.slide(z('g3'),180,330,.5,.07);A('creak-1',_st(45)+.5,.16)
    A.amb('wind-1',_st(46),_st(52),.12,0);A.amb('leaves-1',_st(46),_st(48),.08);A('cloth-1',_st(47)+.52,.5,.1,1.3);A('zipper-1',_st(47)+.52,.25,.1,1.4);[A('impactMining_00%d'%i,_st(48)+.22+.16*i,.22,.1) for i in range(5)];A.slide(_st(49),260,640,1.4,.05);A.to('whoosh-1',_st(50)+.5,.2)
    A('glass-1',_st(54)+.05,.26,.2);P(_st(54)+.55,.28,-.1,1.);A('page_turn-1',_st(55)+.05,.2);P(_st(55)+.5,.28,-.1,1.15);A.amb('crickets-1',_st(56),_st(58),.05);P(_st(56)+.75,.28,.1,1.3);A.amb('clock_tick-1',_st(57),_st(58),.10)
    P(_st(57)+.65,.42,0,.65);A.slide(_st(58)+.6,220,760,1.1,.06);A.whoosh(_st(59),1.4,300,1200,.7,.12);A.amb('wind-1',_st(59),_st(79),.055,0);A.whoosh(_st(63),1.2,200,600,.5,.08)
    for n in(73,75):q=_st(n)+(.12 if n==73 else .10);A('impactPunch_heavy_000',q,.45,-.1 if n==73 else .15,.8);A('pop-1',q,.7,0,.5);A.sub(q,80,40,.7,2.,.35);A('chime-1',q+.25,.16)
    A.whoosh(_st(79)+.1,1.,1400,300,.6,.35);A.slide(_st(79)+.1,1100,300,.95,.08);A('cloth-1',_st(80)+.03,.4);A('creak-1',_st(80)+.4,.18)
    for n in(83,86,89):A.slide(_st(n)+.05,300,640,.28,.05);F(_st(n)+.34,.5);A.slide(_st(n)+.40,900,420,.4,.06)
    A.amb('bird-1',_st(84),_st(85),.05);F(_st(92)+.16,.55,0,.8);A.whoosh(_st(92)+.2,.4,900,300,.5,.15);A('impactSoft_heavy_000',_st(92)+.59,.45,-.2);A('impactWood_medium_000',_st(92)+.60,.30,-.1);A.amb('bird-1',_st(93),_st(96),.05)
    F(_st(96)+.70,.5,-.1,.9);A('chime-1',a('z3')-.1,.12);F(a('z3')+.30,.36,.2,1.1);A.amb('crowd-1',_st(98),_st(99),.03,0,200,2400);A('impactWood_light_000',_st(99)+.28,.26,.1);A.amb('bird-1',_st(99),Kahani.END-1,.04)
    P(_st(102)+.30,.32,-.2,1.);A('spring-1',_st(102)+1.35,.24,-.2);A.slide(_st(102)+1.7,240,640,1.8,.05)
