"""One-minute English film: 'What if your hair showed how you really feel?' Ten kinds of living hair, eight places."""
from engine.studio import *
from engine.toon import hx
from lines import LINES
from sets.mall import hatobj
import cairo
NAAM='hair-tells-the-truth'
PLANTS={'mom volcano':('m1','m2'),'dad hat':('n3','n4'),'hat for mom':('n3','k3'),'rain':('d1','n5')};NIYAM=dict(raftar=(115,235),sfx_shuru=4,shot=(1.,2.6))
P0=math.pi
def topi(c,r):
    c.save();c.rotate(1.57);c.set_line_join(cairo.LINE_JOIN_ROUND)
    def sh(co):c.set_source_rgb(*hx(co));c.fill_preserve();c.set_source_rgb(.135,.02,.40);c.set_line_width(.2*r);c.stroke()
    c.new_path();c.arc(0,-1.6*r,2.9*r,P0,2*P0);c.close_path();sh('#2f7dc0');c.new_path();c.move_to(-3.1*r,-1.7*r);c.line_to(3.0*r,-1.7*r);c.curve_to(4.6*r,-1.6*r,4.6*r,-.9*r,3.2*r,-.9*r);c.line_to(-2.9*r,-1.1*r);c.close_path();sh('#256199');c.restore()
def hat2d(c,R,x,y,rot=0.,k=1.):
    """red hat with a white band, centre of the brim at x,y"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(R*k,R*k);c.set_line_join(cairo.LINE_JOIN_ROUND)
    def sh(co):c.set_source_rgb(*hx(co));c.fill_preserve();c.set_source_rgb(.135,.02,.40);c.set_line_width(.065);c.stroke()
    c.new_path();c.move_to(-.50,-.02);c.curve_to(-.52,-.62,-.40,-.74,0,-.62);c.curve_to(.40,-.74,.52,-.62,.50,-.02);c.close_path();sh('#e5383b');c.new_path();c.rectangle(-.51,-.24,1.02,.20);sh('#ffffff');c.new_path();c.save();c.scale(.92,.15);c.arc(0,0,1,0,7);c.restore();sh('#e5383b');c.restore()
def hathaat(c,r):c.save();c.rotate(1.57);hat2d(c,r*5.2,0,-1.2*r);c.restore()
def topwala(t,k,h=0.,rot=0.,show=True):
    """volcano with a hat pressed on it"""
    f=baal('jwalamukhi',t,k)
    def g(p,T):
        f(p,T)
        if show:c=p.c;R=T['HR'];x,y=T['hc'];hat2d(c,R,x+.0*R,y-(1.62+h)*R,rot,1.25)
    return g
def tapka(t):
    def f(p,T):
        c=p.c;R=T['HR'];x,y=T['hc']
        for sg,o in((-1,0.),(1,.45)):
            u=(t*1.1+o)%1.3
            if u>1:continue
            X,Y=x+sg*.97*R,y+(-.42+1.7*u*u)*R;z=.12*R*min(1,u*6+.3);c.new_path();c.move_to(X,Y-z*1.5);c.curve_to(X+z*1.1,Y-z*.1,X+z*.8,Y+z*.9,X,Y+z*.9);c.curve_to(X-z*.8,Y+z*.9,X-z*1.1,Y-z*.1,X,Y-z*1.5);c.set_source_rgb(*hx('#7cc6ff'));c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(p.lw*.7);c.stroke()
    return f
def kitten():
    T=Thing();o='#ff9f43';w='#fff3dc';T.ball(0,.10,.13,.13,o,sub=3,sq=(.85,1.25,.9));T.ball(0,-.10,.27,.125,o,sub=4);T.ball(0,-.20,.235,.055,w,sub=3,sq=(1.3,.7,.8))
    for q in(-1,1):T.lathe(q*.075,-.08,.355,[(.045,0),(.03,.04),(0,.09)],o,n=10);T.ball(q*.047,-.205,.285,.024,'#1c1626',sub=2);T.ball(q*.052,-.226,.293,.008,'#ffffff',sub=1);[T.ball(q*.065,y,.035,.04,w,sub=2) for y in(-.02,.22)]
    T.ball(0,-.238,.25,.014,'#ff6f91',sub=1);T.tube([(0,.26,.14),(.05,.34,.22),(.02,.36,.34),(.06,.35,.42)],.026,o,8);return T
def boond():T=Thing();T.lathe(0,0,0,[(0,0),(.028,.02),(.030,.04),(.012,.085),(0,.105)],'#4fb4ff',n=16,em=.35);return T
class Kahani(Film):
    cuts=[(f'a{i+1:02d}',e) for i,e in enumerate((1.55,2.85,4.3,6.3,8.3,9.95,10.75,11.78,13.12,13.68,15.68,17.08,19.05,21.25,23.1,25.12,26.2,27.1,28.12,31.0,33.45,35.55,36.5,37.8,39.95,41.4,43.25,45.2,47.7,49.15,50.95,52.4,53.95,55.5,56.4,57.2,58.35,60.0))];END=60.2
    def people(s):
        papa=dict(hair='kuch_nahi',top='sweater',top_col='#3fa66a',trim='#ffffff',bottom='suit',bottom_col='#4a4668',mooch='badi',mooch_col='#3a2230',wide=1.15,size=1.05)
        zara=dict(size=.92,hair='kuch_nahi',top='jacket',top_col='#6a4bc4',inner='#ffe08a',bottom='jeans',bottom_col='#2b3f7a',glasses='#ff4f7b',lash=True,shoe='#ffcf3a')
        sir=dict(size=1.04,hair='kuch_nahi',age='boodha',top='suit',top_col='#4b5a78',inner='#ffffff',trim='#d6433b',bottom='suit',bottom_col='#3a4560',mooch='badi',mooch_col='#8d86a0',glasses='#33304a',wide=1.1)
        rocco=dict(size=1.12,hair='kuch_nahi',top='jacket',top_col='#b3202c',inner='#33304a',trim='#ffffff',bottom='jeans',bottom_col='#2b2438',brow=1.45,wide=1.35)
        dadi=dict(size=.9,hair='kuch_nahi',age='boodha',top='saree',top_col='#18a5a0',inner='#ffb52e',trim='#ffffff',glasses='#ffcf3a',lash=True,acc=('choodi',))
        machh=dict(size=1.0,hair='kuch_nahi',top='tshirt',pattern='dhari',top_col='#ffffff',pat_col='#3f7de0',trim='#ff8a2a',bottom='jeans',bottom_col='#2b3f7a',mooch='badi',mooch_col='#7a3a14',acc=('apron',),wide=1.2)
        bilal=dict(size=.94,hair='kuch_nahi',top='shirt',pattern='check',top_col='#e5533d',pat_col='#ffe08a',bottom='shorts',bottom_col='#3f8a4a',acc=('basta','moze'))
        nana=dict(size=.98,hair='kuch_nahi',age='boodha',top='kurta',top_col='#f3e3c0',trim='#c98a4a',bottom='pyjama',bottom_col='#ffffff',beard='chhoti',mooch='badi',mooch_col='#c9c3d8',acc=('gamcha',),wide=1.15)
        s.cat=kitten();s.boond=boond();s.hat=Thing();hatobj(s.hat,0,0,0,'#e5383b',1.6,1);s.cap=Thing();hatobj(s.cap,0,0,0,'#2f7dc0',1.7,0);s.thaal=Thing();s.thaal.cyl(0,0,0,.20,.008,'#6fc6ff',n=26);s.thaal.cyl(.17,.07,0,.09,.007,'#6fc6ff',n=18);s.rick=auto()
        d=dict(golu=Toon('golu',size=.80),ammi=Toon('ammi',hair='kuch_nahi',top='kurti',top_col='#e0407f',trim='#ffcf3a',bottom='salwar',bottom_col='#ffe08a',lash=True,acc=('apron','bindi','choodi')),papa=Toon('papa',**papa,hat='cap',hat_col='#2f7dc0'),papa2=Toon('papa2',**papa))
        for n,q,h,hc in(('zara',zara,'cap','#ff4f7b'),('sir',sir,'hat','#c98a4a'),('rocco',rocco,'oon','#ffc21a'),('dadi',dadi,'hat','#ff9fb2'),('machh',machh,'cap','#ff8a2a'),('bilal',bilal,'oon','#2f9e8f'),('nana',nana,'pagdi','#e5383b')):d[n]=Toon(n,**q);d[n+'_h']=Toon(n+'_h',**q,hat=h,hat_col=hc)
        return d
    def meethi(s,t):
        q=khada(t);q.update(hL=dict(p=(-.05,.27,.88),hand='flat',dir=(.7,.2,.2),z='top'),hR=dict(p=(.05,.29,.89),hand='flat',dir=(-.7,.2,.2),z='top'),head=(0,0,.10));return q
    def bolta(s,line,mood,sh='talk',**k):
        """a face that speaks the line"""
        m=s.mouth(s.now,line);return face(mood,**{**dict(mouth=sh if m>.08 else {'gussa':'frown','bore':'flat'}.get(mood,'smile'),k=.25+.75*m),**k})
    def log(s,t,L):
        """walking crowd: (who, hair, face, x, speed, y)"""
        o=[]
        for i,(n,b,f,x,v,y) in enumerate(L):q=chal(t*1.1+i*.37) if v else khada(t+i);o.append((n,{**q,**({'baal':baal(b,t+i,1.)} if b else {})},f,(x+v*t,y),P0+(.75 if v>0 else -.75 if v<0 else .1*(-1)**i)))
        return o
    # ---- hook and rule
    def a01(s,t,T,W,H):
        k=E3(t/T);m=s.mouth(s.now,'m1');return s.scene('ghar',(lerp((1.62,-1.75,1.34),(1.50,-1.42,1.42),k)+shake(.02,.02,1.6),(1.45,.4,lerp(1.80,1.84,k)),66,.03*S(t*21)),'ghar_din',[('ammi',{**s.meethi(t),'baal':baal('jwalamukhi',t*1.3+.6,1.05+.35*k)},face('khush',mouth='open' if m>.08 else 'smile',k=.3+.7*m,blink=blink(t+1.6)),(1.45,.4),P0+.05)],W=W,H=H,focus=2.,ap=.002)
    def a02(s,t,T,W,H):
        k=E3(t/T);return s.scene('sadak',(lerp((.9,-3.6,.95),(.35,-3.0,1.15),k),lerp((.2,.4,1.35),(.1,.4,1.35),k),64,.03*(1-k)),'din',s.log(t,[('nana','jwalamukhi',face('gussa'),-1.9,.5,1.5),('dadi','chaand',face('thaka'),2.4,-.45,1.2),('zara','phool',face('khush'),1.35,.3,2.1)])+[('golu',{**khada(t),'head':(.5*S(t*3.2),.10,0)},face('hairan',look=(.6*S(t*3.2),-.3)),(0,-.5),P0)],W=W,H=H,main='golu')
    def a03(s,t,T,W,H):
        k=E3(t/T);return s.scene('bazaar',(lerp((-2.4,-3.9,1.0),(1.3,-3.6,1.5),k),lerp((-1.3,.8,1.4),(.7,.8,1.45),k),68),'din',s.log(t,[('sir','disco',face('gussa'),-2.9,.45,.4),('bilal','bijli',face('khush'),-1.35,.4,1.1),('dadi','phool',face('khush'),.5,-.3,.3),('nana','jwalamukhi',face('gussa'),1.75,-.4,1.2),('zara','chaand',face('neend'),3.0,-.35,.4)]),W=W,H=H)
    def a04(s,t,T,W,H):
        k=E3(t/T);h=abs(S(t*9));return s.scene('sadak',(lerp((-2.6,-3.4,.75),(-1.6,-2.7,.95),k)+shake(.05,.02,1.5),lerp((-.5,.2,1.35),(-.55,.2,1.68),k),64,.05),'din',[('nana',{**bol(t*1.8,1.4),'hR':dict(p=(.34,.16,1.14+.10*h),hand='fist',dir=(.2,.1,1),z='top'),'baal':baal('jwalamukhi',t*1.4,1.1+.3*k)},face('gusse_me_chillana',k=.5+.5*h,nas=1),(-.55,-.1),P0-.25)],props=[s.rick.at((1.15,.9,0),Rz(P0))],W=W,H=H)
    def a05(s,t,T,W,H):
        k=E3(t/T);return s.scene('schoolyard',(lerp((-3.6,.6,1.30),(-4.1,1.3,1.38),k),lerp((-4.95,4.3,1.10),(-4.95,4.3,1.40),k),58,.03),'subah',[('dadi',{**so(t),'baal':baal('chaand',t,1.)},face('neend'),(-5.2,4.15),P0+.10),('golu',{**khada(t),'head':(-.2,.12,0),'hL':dict(p=(-.02,.33,1.15),hand='point',dir=(.2,.1,1),z='top')},face('shant',eyes='dot',look=(-.6,-.4),mouth='o',k=.2),(-3.95,3.55),P0-.60)],W=W,H=H)
    # ---- school
    def a06(s,t,T,W,H):
        k=E3(t/T);return s.scene('schoolyard',(lerp((.9,-3.5,.45),(.55,-2.6,.55),k),lerp((0,-.4,1.35),(0,-.4,1.48),k),60,-.05),'din',[('rocco',{**kamar(t),'squash':1.02,'baal':baal('jelly',t,.25)},s.bolta('b1','ghamand','open'),(0,-.4),P0-.1)],W=W,H=H,focus=2.4,ap=.002)
    def a07(s,t,T,W,H):
        k=out(t/.4);return s.scene('schoolyard',(lerp((-.75,-2.7,.62),(-.45,-2.15,.52),k),(0,-.6,.30),44),'din',[],props=[s.cat.at((0,-.6,.0+.015*abs(S(t*7))),Rz(.1*S(t*4)),1.25)],W=W,H=H,focus=1.2,ap=.002)
    def a08(s,t,T,W,H):
        u=min(1,t/.30);j=.9*math.sin(u*P0) if u<1 else 0;return s.scene('schoolyard',(lerp((-1.0,-4.4,.75),(-.75,-4.0,.9),t/T)+shake(t-.3,.05),(.15,-.2,1.08),64,.05*S(t*24)),'din',[('rocco',{**(chaunk(t) if t<.3 else dar(t)),'baal':baal('jelly',t*1.3,1.9)},face('dara',mouth='shout',k=.9,sweat=.2+t*.4),(.95,.1),P0-.25),('golu',{**khada(t),'lean':-.02,'head':(-.3,.2,0)},face('bore',look=(.6,-.4)),(-.85,-.2),P0+.45)],props=[s.cat.at((.08,-1.0,0),Rz(.5),1.3)],W=W,H=H)
    def a09(s,t,T,W,H):
        k=out(t/.35);return s.scene('kaksha',(lerp((-1.6,-.2,1.05),(-1.35,.30,1.12),k)+shake(t,.03),(-1.25,2.4,lerp(1.55,1.86,k)),66,.05*S(t*7)),look('ghar_din',mul=(.90,.86,1.)),[('sir',{**haath_baandh(t),'hip':(.05*S(t*12.5),0,-.03*abs(S(t*12.5))),'side':.13*S(t*12.5),'head':(0,-.05,-.16*S(t*12.5)),'baal':baal('disco',t,1.)},s.bolta('t1','gussa','shout'),(-1.25,2.4),P0)],W=W,H=H)
    def a10(s,t,T,W,H):
        j=.10*S(t*13);R=[(n,{**baitha(t+i,mez=.62),'side':j*(1 if i%2 else 1),'head':(0,.05,-j*1.6),'baal':baal(b,t+i,1.)} if b else {**baitha(t+i,mez=.62),'side':j,'head':(0,.05,-j*1.6)},f,p,P0) for i,(n,b,f,p) in enumerate((('golu',None,face('khush'),(-.34,.30)),('bilal','disco',face('hasna'),(.34,.30)),('zara','disco',face('khush'),(2.16,.30))))];return s.scene('kaksha',(lerp((-.9,-3.0,1.4),(.0,-2.7,1.45),t/T),(.5,.5,1.15),62),look('ghar_din',mul=(1,.92,1.)),R,W=W,H=H)
    # ---- bazaar: the lie
    def a11(s,t,T,W,H):
        k=out(t/.5);return s.scene('bazaar',(lerp((.9,-.9,1.45),(.45,.05,1.45),k),(0,3.4,lerp(1.35,1.52,k)),62,.02),'din',[('machh',{**bol(t*1.3,1.3),'hR':dict(p=(.36,.20,1.16),hand='open',dir=(.4,.3,1),z='top'),'hL':dict(p=(-.36,.20,1.10),hand='open',dir=(-.4,.3,1),z='top'),'baal':baal('siren',t,.35 if t<.75 else 1.2)},s.bolta('s1','hasna','open',eyes='happy'),(0,3.42),P0)],W=W,H=H)
    def a12(s,t,T,W,H):
        k=E3(t/T);return s.scene('bazaar',(lerp((-.9,3.05,1.35),(-.6,2.75,1.35),k)*[1,-.0,1]+[0,-.55,0],(.0,1.25,1.42),54,-.03),'din',[('dadi',{**kamar(t),'lean':.10*k,'head':(0,0,.10),'baal':baal('bijli',t,1.)},s.bolta('g1','bore','talk',eyes='half',brow=(.12,.1),brow2=(-.04,.35)),(.05,1.2),P0-.15)],W=W,H=H,main='dadi') if False else s.scene('bazaar',(lerp((-1.0,-1.5,1.25),(-.72,-1.1,1.28),k),(.0,1.1,1.42),50,-.03),'din',[('dadi',{**kamar(t),'lean':.12*k,'head':(0,0,.12),'baal':baal('bijli',t,1.)},s.bolta('g1','bore','talk',eyes='half',brow=(.12,.1),brow2=(-.04,.35)),(.0,1.0),P0-.2)],W=W,H=H)
    def a13(s,t,T,W,H):
        k=E3(t/T);u=t>.30;return s.scene('bazaar',(lerp((.35,.20,1.42),(.10,.75,1.44),k),(0,3.4,lerp(1.42,1.50,k)),56),'din',[('machh',{**khada(t),'hip':(0,0,-.10*k),'hR':dict(p=(.10,.30,1.02),hand='flat',dir=(-.5,.1,.8),z='top'),'hL':dict(p=(-.10,.30,1.0),hand='flat',dir=(.5,.1,.8),z='top'),'head':(0,-.05,.10),'baal':baal('siren',t*.4,.5) if not u else baal('jelly',t*.7,.6)},s.bolta('s2','dukhi','talk',look=(.8 if t<.9 else -.2,0),sweat=.2+t*.3,mouth='talk' if s.mouth(s.now,'s2')>.08 else 'wavy'),(0,3.42),P0)],W=W,H=H)
    # ---- mall
    def a14(s,t,T,W,H):
        k=E3(t/T);b=min(1,max(0,(t-.75)/.95));return s.scene('mall',(lerp((1.6,-4.3,1.35),(1.15,-3.55,1.35),k),lerp((.75,.4,1.45),(.72,.2,1.62),k),60,-.02),'ghar_din',[('zara',{**haath_baandh(t),'head':(-.35*(t<1.2),.02,.05),'baal':baal('phool',t,b)},s.bolta('z1','bore','talk',look=(-.8,0),blush=1 if b>.4 else 0),(.05,-.3),P0+.15),('golu',{**haath_hilao(t),'head':(0,.12,.05)},face('khush') if t<1.1 else face('hairan',look=(-.5,-.7)),(1.45,-.2),P0-.55)],W=W,H=H)
    def a15(s,t,T,W,H):
        k=E3(t/T);L=(('sir','disco',-2.35,.5,'dara'),('rocco','jelly',-.95,-.2,'dukhi'),('machh','siren',.45,.6,'dard'),('zara','phool',1.75,-.1,'dara'),('dadi','bijli',2.85,.8,'dard'));return s.scene('schoolyard',(lerp((-.4,-4.6,2.7),(.35,-4.2,1.6),k),(.25,.6,1.35),66,.03),'din',[(n,{**dar(t+i),'hL':dict(p=(-.30,.10,1.50),hand='flat',dir=(.7,0,.7),z='top'),'hR':dict(p=(.30,.10,1.50),hand='flat',dir=(-.7,0,.7),z='top'),'baal':baal(b,t+i,1.)},face(f,sweat=.1+t*.3),(x,y),P0+.25*(-1)**i) for i,(n,b,x,y,f) in enumerate(L)],W=W,H=H)
    def a16(s,t,T,W,H):
        k=E3(t/T);R=[]
        for i,(n,b,x,y) in enumerate((('dadi','bijli',-2.2,-1.2),('machh','siren',2.5,-1.0),('rocco','jelly',-2.9,.5),('bilal','bijli',3.2,.6))):
            sg=1 if x<0 else -1;R.append((n,{**bhaag(t*2.+i*.3),'baal':baal(b,t+i,1.)},face('hasna' if i%2 else 'chamak'),(x+sg*1.0*t*(.72+.05*i),y+1.0*t),P0+sg*1.15))
        return s.scene('mall',(lerp((0,-6.2,2.6),(0,-3.9,1.75),k),lerp((0,4,2.4),(0,4,1.75),k),62),'ghar_din',R,W=W,H=H)
    def theek(s,t,T,W,H,place,who,line,light,e,l,p,h=0.,hand=None):
        """'I'm fine.' the same stiff smile everywhere"""
        k=out(t/.25);m=s.mouth(s.now,line);im=s.scene(place,(lerp(np.array(e)+[0,-.7,0],e,k),l,50,.0),light,[(who,{**khada(t),'head':(0,0,.10*S(t*2)),'hR':dict(p=(.30,.26,1.0),hand='thumb',dir=(.3,.2,.1),z='top',flip=1)},face('khush',mouth='grin',eyes='happy' if m>.08 else 'dot',brow=(.10,-.1),pupil=1.),p,P0+h)],W=W,H=H,focus=2.,ap=.002,main=who);return FX.whip(im,t/.12,.10) if t<.12 else im
    def a17(s,t,T,W,H):return s.theek(t,T,W,H,'mall','zara_h','f1','ghar_din',(.3,-2.5,1.25),(.0,0,1.30),(0,0),-.1)
    def a18(s,t,T,W,H):return s.theek(t,T,W,H,'schoolyard','rocco_h','f2','din',(-.3,-2.7,1.35),(0,0,1.45),(0,0),.1)
    def a19(s,t,T,W,H):return s.theek(t,T,W,H,'kaksha','sir_h','f3','ghar_din',(-1.0,.10,1.35),(-1.25,2.4,1.42),(-1.25,2.4),-.05)
    def a20(s,t,T,W,H):
        k=E3(t/T);L=(('machh_h',-2.5,.9),('dadi_h',-1.65,.1),('rocco_h',-.95,1.5),('bilal_h',.95,1.5),('zara_h',1.60,.1),('sir_h',2.6,.9),('nana_h',3.5,.2));return s.scene('bazaar',(lerp((0,-2.3,1.15),(0,-4.3,1.75),k),lerp((0,.5,1.25),(0,.7,1.35),k),66),look('badal',expo=1.18,mul=(.98,.98,1.)),[(n,khada(t+i,i),face('khush',mouth='grin',eyes='dot'),(x,y),P0) for i,(n,x,y) in enumerate(L)]+[('golu',{**khada(t),'head':(.55*S(t*2.0),.12,0)},face('soch',look=(.7*S(t*2.),-.4),mouth='line'),(0,-.35),P0)],W=W,H=H)
    # ---- dad
    PP=(-1.82,.86);GP=(-.98,.86,.30)
    def a21(s,t,T,W,H):
        k=E3(t/T);return s.scene('ghar',(lerp((-.4,-3.4,1.6),(-1.0,-2.3,1.40),k),lerp((-1.25,.7,1.15),(-1.5,.7,1.18),k),56,.02),'ghar_shaam',[('papa',{**baitha(t,mez=.62),'extra':tapka(t) if t>1.1 else None},face('khush',blink=blink(t+1.7)),s.PP,P0+.05),('golu',{**khada(t+1),'head':(0,-.05,0)},face('soch',look=(-.7,-.2),mouth='line'),s.GP,P0-.6)],W=W,H=H)
    def a22(s,t,T,W,H):
        k=E3(t/T);m=s.mouth(s.now,'d1');return s.scene('ghar',(lerp((-1.72,-1.25,1.18),(-1.76,-.85,1.18),k),(-1.82,.86,1.20),46,-.02),'ghar_shaam',[('papa',{**baitha(t,mez=.62),'extra':tapka(t+.55),'head':(0,.02,.04)},face('khush',mouth='talk' if m>.08 else 'smile',k=m,brow=(.05,-.34)),s.PP,P0)],W=W,H=H,focus=2.0,ap=.003,main='papa')
    def a23(s,t,T,W,H):
        k=t/T;u=min(1,(t-.05)/.42);p=[];c=(-2.0,-.06)
        if t<.47:p.append(s.boond.at((c[0],c[1],lerp(1.25,.64,max(0,u)**2)),k=1.35))
        g=.55+.45*E3((t-.47)/.3);p.append(s.thaal.at((c[0],c[1],.622),k=g));T_=Thing();L=max(0,t-.47)
        if 0<L<.4:[T_.ball(math.cos(a)*.42*L,math.sin(a)*.42*L,.65+1.1*L-4*L*L,.013,'#8fd0ff',sub=2,em=.3) for a in np.arange(7)*.9];p.append(T_.at((c[0],c[1],0)))
        return s.scene('ghar',(lerp((-1.72,-1.12,1.05),(-1.80,-.95,.98),k),(c[0]+.02,c[1]+.05,.74),46,.02),'ghar_shaam',[('papa',{**baitha(t,mez=.62),'kat':1},face('khush'),s.PP,P0)],props=p,W=W,H=H)
    def a24(s,t,T,W,H):
        k=E3(t/T);return s.scene('ghar',(lerp((-1.25,-1.15,1.42),(-1.20,-.75,1.42),k),(-.98,.86,1.42),46,.02),'ghar_shaam',[('golu',{**khada(t),'head':(.10,-.10+.18*E3((t-.35)/.4),.05)},face('soch',look=(-.6,.7-1.1*E3((t-.35)/.4)),brow=(.05,-.30),brow2=(.05,-.30),mouth='line'),s.GP,P0-.25)],W=W,H=H,focus=1.8,ap=.003,main='golu')
    def a25(s,t,T,W,H):
        k=E3(t/T);u=E3((t-.18)/.35);b=max(0,min(1,(t-.25)/.35));A=('papa',{**baitha(t,mez=.62),'extra':tapka(t+.8)}) if t<.22 else ('papa2',{**baitha(t,mez=.62),'head':(0,-.10*b,0),'baal':baal('badal',t,b)});hz=lerp(1.52,1.95,u);m=s.mouth(s.now,'k2');return s.scene('ghar',(lerp((-1.35,-1.95,1.32),(-1.40,-1.5,1.36),k),(-1.48,.86,lerp(1.28,1.45,u)),58,.02),'ghar_shaam',[(A[0],A[1],face('khush',brow=(.05,-.34)) if t<.45 else face('dukhi',mouth='wavy',look=(0,.5)),s.PP,P0+.05),('golu',{**khada(t),'hR':dict(world=(float(lerp(-1.60,-1.42,u)),.74,float(hz)),hand='hold',dir=(0,0,1),z='top',**({'over':topi} if t>=.22 else {}))},face('normal',look=(-.5,-.2)) if t<.35 else face('dukhi',look=(-.4,-.1),mouth='talk' if m>.08 else 'frown',k=m),s.GP,P0-.38)],W=W,H=H)
    def a26(s,t,T,W,H):
        k=E3(t/T);m=s.mouth(s.now,'d2');return s.scene('ghar',(lerp((-1.55,-1.45,1.10),(-1.68,-1.15,1.16),k),(-1.82,.86,lerp(1.38,1.40,k)),52,-.02),'ghar_shaam',[('papa2',{**baitha(t,mez=.62),'head':(.05,-.16+.08*k,.06),'baal':baal('badal',t+3,1.)},face('dukhi',mouth='talk' if m>.08 else 'line',k=m,look=(.2,.7-.7*k),blink=blink(t+1.5)),s.PP,P0)],W=W,H=H,focus=2.2,ap=.003)
    def gale(s,t,b,W,H,cam_):
        A=dict(hip=(0,.0,-.03),lean=.16,head=(.0,-.16,-.10),hL=dict(p=(-.02,.40,.70),hand='flat',dir=(.8,.4,.1),z='top'),hR=dict(p=(.20,.36,.84),hand='rest',dir=(-.2,.8,.1)),squash=1+.03*math.exp(-6*t)*C(t*25));q=min(1,max(0,b));return s.scene('ghar',cam_,look('ghar_shaam',mul=(1.,.93+.07*q,.90+.08*q),expo=1.02+.12*q),[('papa2',{**A,'baal':baal('badal',t+2,1.) if b<=.02 else baal('dhanak',t,q)},face('dukhi',blink=1. if t>.7 else 0) if b<=.02 else face('khush',eyes='happy',brow=(.05,-.3)),(.72,-.45),P0+.50),('golu',{**khada(t),'lean':.12,'hip':(0,0,-.07),'head':(0,0,.14),'hL':dict(p=(-.12,.40,.86),hand='flat',dir=(.3,.7,.1)),'hR':dict(p=(.16,.40,.80),hand='flat',dir=(-.3,.7,.1),z='top')},face('shant'),(1.33,-.58),P0-.62)],W=W,H=H)
    def a27(s,t,T,W,H):k=E3(t/T);return s.gale(t,0,W,H,(lerp((.2,-3.7,1.25),(.45,-3.1,1.30),k),(.95,-.5,1.34),56,.02*(1-k)))
    def a28(s,t,T,W,H):k=E3(t/T);return s.gale(t+1.9,(t-.15)/.9,W,H,(lerp((1.05,-2.85,1.25),(1.15,-3.25,1.35),k),lerp((.92,-.5,1.45),(.95,-.5,1.55),k),56,-.02))
    # ---- the next morning
    def a29(s,t,T,W,H):
        k=E3(t/T);x=1.3+1.05*t;return s.scene('ghar',(lerp((-2.0,-2.0,1.45),(-1.75,-2.2,1.45),k),lerp((-1.05,.5,1.10),(-.35,.6,1.22),k),lerp(54,60,k)),look('ghar_din',mul=(1.,.98,.94)),[('papa2',{**chal(t*1.0),'baal':baal('dhanak',t,1.)},face('khush'),(float(-.35+1.0*t),1.0),P0+.95)],props=[s.cap.at((-.88,-.08,.625),Rz(.5),.95)],W=W,H=H)
    def a30(s,t,T,W,H):
        k=E3(t/T);f=lambda i:face('hairan',look=(0,-.3));L=(('dadi_h',-1.9,1.0),('machh_h',-.85,1.7),('zara_h',1.05,1.6),('sir_h',2.1,.9));return s.scene('bazaar',(lerp((.4,-3.6,.85),(.15,-3.15,1.05),k),lerp((0,.3,1.45),(0,.3,1.60),k),62),'subah',[(n,{**khada(t+i),'head':(0,.05,.0)},f(i),(x,y),muh((x,y),(0,-.2+-.0),.5)) for i,(n,x,y) in enumerate(L)]+[('papa2',{**chal(t*1.0),'baal':baal('dhanak',t,1.)},face('khush'),(-.75+.55*t,-.35),P0+.35)],W=W,H=H)
    def a31(s,t,T,W,H):
        k=out(t/T,2);pr=[];R=[]
        for i,(n,b,x,y,t0) in enumerate((('dadi','chaand',-2.35,.5,.15),('machh','siren',-1.45,1.5,.40),('rocco','jelly',-.55,1.7,.95),('zara','phool',1.25,1.5,.60),('sir','disco',2.2,.6,.85),('nana','jwalamukhi',3.1,1.6,1.15))):
            u=t-t0;up=u>0;R.append((n if up else n+'_h',{**(khushi(t+i*.2) if up else khada(t+i)),**({'baal':baal(b,t+i,min(1.1,1.2*bounce(u,2.5,6)))} if up else {})},face('hasna') if up else face('normal',look=(0,-.5)),(x,y),P0+.1*(-1)**i))
            if up:a=Thing();hatobj(a,0,0,0,('#ff9fb2','#ff8a2a','#ffc21a','#ff4f7b','#c98a4a','#e5383b')[i],1.6,(1,0,2,0,1,2)[i]);pr.append(a.at((x+.35*u*(-1)**i,y-.2,1.7+4.6*u-4.2*u*u),Rx(u*5)@Ry(u*3*(-1)**i)))
        return s.scene('bazaar',(lerp((0,-3.5,1.0),(0,-4.7,1.35),k),lerp((0,.7,1.6),(0,.7,2.0),k),68),'subah',R+[('papa2',{**haath_hilao(t),'baal':baal('dhanak',t,1.)},face('hasna'),(.1,-.35),P0),('golu',taali(t),face('hasna'),(.98,-.6),P0-.2)],props=pr,W=W,H=H)
    # ---- mom
    def a32(s,t,T,W,H):
        k=E3(t/T);m=s.mouth(s.now,'m2');return s.scene('ghar',(lerp((1.15,-2.25,1.25),(1.30,-1.75,1.35),k)+shake(.02,.025,1.6),(1.45,.4,1.82),66,.03*S(t*23)),'ghar_din',[('ammi',{**kamar(t),'head':(0,0,-.08),'baal':baal('jwalamukhi',t*1.6,1.5)},face('khush',mouth='open' if m>.08 else 'smile',k=.3+.7*m,eyes='dot'),(1.45,.4),P0)],W=W,H=H)
    def a33(s,t,T,W,H):
        k=out(t/.4);m=s.mouth(s.now,'k3');return s.scene('ghar',(lerp((.0,-2.7,1.25),(.10,-2.2,1.20),k),(.0,-.2,1.18),54,-.03),'ghar_din',[('golu',{**khada(t),'lean':.08,'hR':dict(p=(-.02,.40,.90+.04*k),hand='hold',dir=(-.1,.1,1),z='top',over=hathaat),'hL':dict(p=(-.30,.10,.70))},face('khush',mouth='open' if m>.08 else 'grin',k=.3+.7*m,brow=(.10,-.3)),(-.05,-.35),P0+.30),('papa2',{**dar(t),'baal':baal('dhanak',t,1.)},face('dara',look=(.6,0),sweat=.1+t*.2),(-1.05,.45),P0+.4)],W=W,H=H)
    def a34(s,t,T,W,H):
        k=E3(t/T);m=s.mouth(s.now,'m3');j=.02+.05*k;return s.scene('ghar',(lerp((1.60,-1.95,1.35),(1.48,-1.60,1.42),k)+shake(.02,j*.7,1.7),(1.45,.4,1.72),62,.02*S(t*26)*k),'ghar_din',[('ammi',{**s.meethi(t),'headoff':(.012*S(t*60)*k,0,0),'baal':topwala(t,.12,.04*abs(S(t*22))*k,.07*S(t*31)*k)},face('khush',mouth='open' if m>.08 else 'smile',k=.3+.7*m,eyes='happy' if .25<t<1.25 else 'dot',laal=.55*E3((t-.9)/.6)),(1.45,.4),P0)],W=W,H=H)
    def a35(s,t,T,W,H):
        k=E3(t/T);return s.scene('ghar',(lerp((-.2,-2.5,1.15),(-.15,-2.05,1.15),k)+shake(.02,.03+.04*k,1.8),(-.45,.0,1.28),54,.02*S(t*30)),look('ghar_din',mul=(1,.95-.12*k,.92-.16*k)),[('papa2',{**dar(t),'baal':baal('dhanak',t,1.)},face('dara',look=(.8,-.1),sweat=.2+t*.4),(-.85,.05),P0+.5),('golu',dar(t+1),face('dara',look=(.8,-.5),sweat=.1+t*.4),(.0,-.35),P0+.5)],W=W,H=H)
    def a36(s,t,T,W,H):
        u=max(0,t-.10);h=9*u*u+3.2*u;im=s.scene('ghar',(np.array((1.2,-3.0,.75))+shake(t-.10,.16),(1.45,.4,lerp(1.75,2.05,out(u/.3))),70,.05*S(t*40)*math.exp(-3*u)),look('ghar_din',mul=(1,.92,.86)),[('ammi',{**s.meethi(t),'squash':1-.12*math.exp(-8*u)*C(u*30),'baal':topwala(t*2.4,.15 if t<.1 else 2.1,h,u*6,show=h<6)},face('shant',mouth='smile'),(1.45,.4),P0)],W=W,H=H);x,y=s.px((1.45,.4,2.5));im=FX.speedlines(im,x,y,.6*(1-t/T),int(t*15)) if t>.1 else im;return FX.flash(im,1-u/.12) if t>.10 else im
    def a37(s,t,T,W,H):
        z=7.2+5.6*out(t/T,2);T_=Thing();[T_.ball(.16*S(i*3.1+t*9),.1*C(i*2.3),-.25-.30*i-.10*S(t*20+i),.17*(1-i/9),('#ff5a1f','#ffc21a','#8d849e')[i%3],sub=2,em=.9 if i%3<2 else 0) for i in range(8)];p=(-.2+.35*S(t*2),4.0,z);return s.scene('sadak',(lerp((1.6,-5.6,8.2),(1.2,-6.4,9.9),out(t/T)),(0,4.0,z-.5),62,.10-.16*t/T),'din',[],props=[s.hat.at(p,Rz(t*9)@Rx(.3*S(t*8)),2.6),T_.at(p,k=1.5)],W=W,H=H)
    def a38(s,t,T,W,H):
        k=E3(t/T);l=t>.92;hz=lerp(4.6,1.35,min(1,t/.92)**2);G=(.98,-.62);q={**khada(t),'squash':1-.16*math.exp(-9*max(0,t-.92))*C(max(0,t-.92)*28)*l};return s.scene('ghar',(lerp((1.35,-4.0,1.25),(1.35,-3.45,1.30),k),(1.30,.0,1.48),62),'ghar_din',[('papa2',{**khada(t),'baal':baal('dhanak',t+1,1.)},face('normal',look=(.5,-.5),mouth='o',k=.3) if not l else face('hasna'),(.35,-.3),P0+.25),('golu_h' if False else 'golu',{**q,**({'baal':lambda p,T_:hat2d(p.c,T_['HR'],T_['hc'][0],T_['hc'][1]-.52*T_['HR'],.10,1.35)} if l else {})},face('normal',look=(.3,-1),mouth='line') if not l else face('bore',blink=blink(t+1.4)),G,P0+.10),('ammi',{**s.meethi(t),'baal':baal('phool',t,min(1.,.35+t*.7))},face('khush',eyes='happy'),(2.15,.05),P0-.10)],props=[] if l else [s.hat.at((G[0],G[1],float(hz)),Rx(.4*S(t*7)),1.5)],W=W,H=H)
MUSIC=dict(raag='khamaj',sa=50,tempo=118,seed=NAAM,motif=[(0,.5),(2,.5),(4,.5),(5,.5),(4,.5),(2,.5),(0,1)])
MIX=dict(sangeet=-13,asar=-15,fade_in=5,fade_out=5)
def music(M):
    M.bed('masti',0,8.3,.5,.7);M.bed('masti',8.35,13.65,.5,.75,False);M.motif('bassoon',8.4,0,.5,60,13.5,2);M.bed('masti',13.7,21.2,.5,.75);M.bed('samjhao',21.3,25.1,.6,.9,False)
    M.bed('samjhao',25.15,28.1,.4,.5,False);M.bed('rahasya',28.15,31.0,.35,.45,False);M.bed('udaas',31.05,41.4,.35,.55,False);M.motif('piano',31.6,1,.75,50,41.2,3);M.bed('pyaar',41.45,47.6,.45,.8,False);M.motif('bansuri',43.3,1,.5,62,47.6,2)
    M.bed('jeet',47.7,50.9,.4,.75);M.bed('masti',50.95,55.4,.5,.6);M.bed('tanav',55.5,56.45,.4,.9);M.hit(56.5,.6);M.bed('masti',57.3,60.,.6,.8,False)
def sound(A):
    A.amb('campfire-1',0,1.55,.05);A('explosionCrunch_001',.05,.26,.1,.7,None,2500);A.amb('crowd-1',1.55,6.2,.03,0,200,2400);A('car_horn-1',4.55,.16,.3);A('snore-1',6.7,.22,-.2)
    A('cat-1',10.0,.45);A('spring-1',10.80,.30,.2);A('chime-1',12.0,.14);A.amb('crowd-1',13.7,19.0,.035,0,200,2400);A('alarm-1',14.55,.12,0,1.2,None,3000,1.0);A('pop-1',17.38,.24,0,.8);A('pop-1',19.95,.25,-.1,1.1);A('pop-1',20.3,.2,.1,1.3)
    A.steps([23.2,23.4,23.6,23.8,24.0,24.2,24.4],'pakka',.16);A('props-shop-bell',24.75,.20)
    A('drip-1',32.4,.25);A('drip-2',34.5,.22);A('drip-1',36.02,.45);A('pop-1',38.05,.25,0,.8);A.amb('rain-1',38.2,43.4,.075);A('chime-1',44.0,.2);A.amb('bird-1',45.2,47.7,.05,.3);A('doorClose_000',47.2,.18,.4)
    A.amb('crowd-1',47.7,50.95,.03,0,200,2400);[A('pop-1',49.15+t0,.24,p,k) for t0,p,k in((.15,-.4,.9),(.40,-.2,1.05),(.60,.2,1.2),(.85,.3,.95),(.95,0,1.3),(1.15,.4,1.1))];A('applause-1',50.1,.16)
    A('explosionCrunch_001',51.0,.26,.1,.7,None,2500);A('creak-1',54.7,.22,.1);A.sub(55.5,38,58,.9,1.2,.35);A('explosionCrunch_001',56.5,.70,.1,.62,None,3200);A.sub(56.5,90,40,1.2,3,.4);A.to('whoosh-fast-hard',57.3,.3);A.slide(57.3,500,1300,.95,.07);A.slide(58.45,1200,420,.8,.06);A('pop-1',59.26,.35,0,.7)
