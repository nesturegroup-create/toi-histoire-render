"""Original test scene: the opening of 'Papa jo jaan boojh kar harte hain'. New set (khelghar), new people."""
from engine.studio import *
from engine.toon import hx
import cairo
from sets.parts import curtains
NAAM='papa-ki-haar'
P=dict(voice='purush',pitch=.94,speed=1.15)
LINES=[('l1','तुम्हारे पापा अभी अभी, टेबल टेनिस में हार गए।'),('l2','पाँच साल के बच्चे से।',dict(gap=.16)),('l3','जान बूझ कर!',dict(gap=.22)),('l4','और ये वो अगले दस साल, रोज़ करेंगे।',dict(gap=.30)),
 ('l5','आज तुम्हारी पाँचवीं सालगिरह है।',dict(gap=.42)),('l6','तुम आँखें बंद करके बैट घुमाते हो।',dict(gap=.16)),
 ('p1','उफ़! सूरज आँखों में आ गया!',{**P,'gap':1.75}),('l7','तुम खिड़की देखते हो।',dict(gap=.35)),('l8','रात के नौ बजे हैं!',dict(gap=.45)),
 ('l9','ग्यारह, नौ।',dict(gap=.55)),('l10','पापा दीवार पर, चॉक से एक लकीर लगाते हैं।',dict(gap=.18)),('l11','एक। ज़ीरो।',dict(gap=.35))]
PLANTS={'suraj wala bahana aur raat':('p1','l8'),'pehli lakeer':('l4','l11')}
def bat(col='#e5383b'):
    """table-tennis bat in the hand"""
    def f(c,r):
        c.set_line_join(cairo.LINE_JOIN_ROUND);c.rectangle(-1.0*r,-.30*r,2.9*r,.60*r);c.set_source_rgb(*hx('#c98a4a'));c.fill_preserve();c.set_source_rgb(.135,.02,.40);c.set_line_width(.16*r);c.stroke()
        c.save();c.translate(3.6*r,0);c.scale(2.15*r,1.95*r);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*hx(col));c.fill_preserve();c.set_source_rgb(.135,.02,.40);c.set_line_width(.18*r);c.stroke();c.save();c.translate(3.2*r,-.7*r);c.scale(.9*r,.45*r);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(1,1,1,.35);c.fill()
    return f
def lakeer(n,last=1.):
    """chalk tally marks on the green wall; last = how much of the newest one is drawn"""
    T=Thing()
    for i in range(n):
        g,j=divmod(i,5);x0=-3.10+(g%8)*.235;z0=2.12-(g//8)*.30;k=last if i==n-1 else 1.
        if j<4:h=.21*k;T.box(x0+j*.042,2.915,z0+.21-h,.016,.012,max(h,.004),'#fffdf4',bevel=0,em=.35)
        else:T.quads([(x0-.03,2.905,z0+.02),(x0-.03,2.905,z0+.045),(x0-.03+.19*k,2.905,z0+.045+.13*k),(x0-.03+.19*k,2.905,z0+.02+.13*k)],[(0,3,2,1)],'#fffdf4',em=.35)
    return T
def parda():
    """the red curtain, now a heap around papa"""
    T=Thing();r=np.random.default_rng(3);R=[]
    for z,q in((0,.66),(.10,.60),(.30,.47),(.48,.38),(.60,.30),(.66,.27)):R.append([(math.cos(a)*q*(1+.10*math.sin(a*7+z*9)),math.sin(a)*q*.85*(1+.10*math.sin(a*7+z*9)),z) for a in np.linspace(0,2*math.pi,44)[:-1]])
    T.ring(R,'#d6433b','cloth',caps=False);return T
ROSHAN=look('ghar_raat',k1=2.75,a=((.40,.33,.40),(.28,.22,.25)),mul=(1.,.96,.97),expo=1.12)
G=(-1.72,.10);D=(1.72,.15)
class Kahani(Film):
    cuts=[('s1',2.0),('s2',3.74),('s3',5.34),('s4',6.6),('s5',8.0),('s6',9.5),('s7',11.75),('s8',13.2),('s9',14.72),('s10',15.42),('s11',16.3),('s12',18.3),('s13',19.75),('s14',20.55),('s15',22.2),('s16',23.4),('s17',25.1),('s18',26.6),('s19',28.9)];END=29.2
    def people(s):
        s.ball=Thing();s.ball.ball(0,0,0,.045,'#fff8e6',sub=3,em=.25);s.par=parda();s.cur=Thing();curtains(s.cur,1.0,1.15,1.35,1.25,2.86,'#d6433b');s.L={n:lakeer(n) for n in(1,)};s.bada=lakeer(160)
        papa=dict(hair='side',hair_col='#3a2230',top='shirt',top_col='#3fa66a',trim='#ffffff',bottom='suit',bottom_col='#4a4668',mooch='chhoti',shoe='#7a4a2c',shoe_col='#5a3420',wide=1.12)
        return dict(golu=Toon('golu',size=.66),golu8=Toon('golu8',size=.80),papa=Toon('papa',size=1.06,**papa),maa=Toon('maa',hair='juda',hair_col='#7a3f1c',top='saree',top_col='#d1335b',inner='#1f8a7a',trim='#ffcf3a',lash=True,acc=('bindi','choodi')))
    def tay(s,t,side='R',up=0.):
        """ready stance with the bat"""
        q=khada(t);sg=1 if side=='R' else -1;q['h'+side]=dict(p=(sg*.24,.28,.92+up),hand='fist',dir=(sg*.25,.2,1),z='top',over=bat());q['h'+('L' if side=='R' else 'R')]=dict(p=(-sg*.26,.18,.84),hand='open',dir=(-sg*.4,.3,.8));q['lean']=.10;return q
    def ghutne(s,t):
        return dict(hip=(0,0,-.30),lean=-.10+.03*S(t*7),head=(.05*S(t*5),.18,.05*S(t*6)),hL=dict(p=(-.36,.12,1.08+.03*S(t*8)),hand='open',dir=(-.5,.2,1)),hR=dict(p=(.36,.12,1.08-.03*S(t*8)),hand='open',dir=(.5,.2,1)),fL=dict(p=(-.13,-.32,.02),pitch=1.1,pole=(0,1,-.4)),fR=dict(p=(.13,-.32,.02),pitch=1.1,pole=(0,1,-.4)))
    # 1-6  promise: he loses, on purpose, every day
    def s1(s,t,T,W,H):
        k=E3(t/T);return s.scene('khelghar',(lerp((-.9,-4.1,1.75),(-.1,-3.3,1.35),k),lerp((.2,.3,.95),(.45,.2,.92),k),62),ROSHAN,[('papa',s.ghutne(t),face('rona',mouth='shout',k=.7+.3*S(t*9)),(1.0,-1.0),math.pi+.25),('golu',{**khushi(t),'hR':dict(p=(.34,.05,1.42),hand='fist',dir=(.3,0,1),over=bat())},face('hasna'),(-.75,-1.0),muh((-.75,-1),(1,-1),.35))],W=W,H=H)
    def s2(s,t,T,W,H):
        k=out(t/T);return s.scene('khelghar',(lerp((1.75,-3.0,1.05),(1.35,-2.62,1.12),k)+shake(t,.03),(1.0,-1.0,1.05),46,.05-.03*k),ROSHAN,[('papa',{**s.ghutne(t+2),**{q:sir_pakad(t)[q] for q in('hL','hR')}},face('rona',mouth='wavy' if t<.5 else 'shout',k=.8),(1.0,-1.0),math.pi+.1)],W=W,H=H,focus=1.7,ap=.003,main='papa')
    def s3(s,t,T,W,H):
        k=E3(t/T);return s.scene('khelghar',(lerp((-1.35,-2.75,.34),(-.95,-2.35,.42),k),(-.75,-1.0,.72),50,-.06),ROSHAN,[('golu',{**kamar(t),'hR':dict(p=(.30,.16,1.02),hand='fist',dir=(.35,.1,1),z='top',over=bat())},face('ghamand',blink=blink(t+2.0)),(-.75,-1.0),math.pi-.12)],W=W,H=H,focus=1.6,ap=.0025,main='golu')
    def s4(s,t,T,W,H):
        k=out(t/.3,3);w=t>.45;im=s.scene('khelghar',(lerp((1.3,-3.3,1.0),(1.08,-2.42,1.02),k),(1.0,-1.0,1.02),42,.03),ROSHAN,[('papa',{**s.ghutne(t+3),'head':(-.12,.10,.10),'hR':dict(p=(.20,.30,1.10),hand='flat',dir=(-.6,.1,.8),z='top'),'hL':dict(p=(-.27,.1,.75))},face('dukhi',eyes='cry') if not w else face('shaitan',eyes=('half','closed'),mouth='smirk'),(1.0,-1.0),math.pi)],W=W,H=H,focus=1.5,ap=.003,main='papa');return FX.zoomblur(im,W*.5,H*.45,.05*(1-k))
    def s5(s,t,T,W,H):
        k=t/T;n=int(1+159*E3(k)**1.3);g=lakeer(n,1.);return s.scene('khelghar',(lerp((-2.75,1.35,1.95),(-2.2,.15,1.75),out(k,2)),lerp((-2.75,2.9,2.05),(-2.2,2.9,1.78),out(k,2)),52,.02*(1-k)),ROSHAN,[],props=[g.at()],W=W,H=H)
    def s6(s,t,T,W,H):
        i=min(2,int(t/T*3));u=t-i*T/3;x=(1.35,.9,1.55)[i];side=(1,-1,1)[i];q=udo(u,.25*side);f=(face('dard'),face('hairan'),face('rona',k=.9))[i];h=.55*math.sin(min(1,u/.42)*math.pi);im=s.scene('khelghar',((-.15,-3.95+.12*i,1.35),(-.05,.1,1.05),(66,64,66)[i],(.05,-.05,.07)[i]),(ROSHAN,'ghar_din','ghar_shaam')[i],[('papa',{**q,'air':1},f,((.75,1.15,.55)[i]+side*u*.75,-.95,h*.8),math.pi-.35*side),('golu8',s.tay(t,'R',.05*S(t*9)),face(('khush','bore','ghamand')[i]),(-1.35,-.75),muh((-1.35,-.75),(1.5,-.75),.5))],props=[lakeer((40,95,150)[i]).at()],W=W,H=H);return FX.whip(im,u/.12,.10) if u<.12 and i else im
    # 7-10  the first match
    def s7(s,t,T,W,H):
        k=E3(t/T);return s.scene('khelghar',(lerp((.5,-2.5,1.62),(.0,-4.05,1.42),k),lerp((.35,1.9,1.18),(0,.3,.98),k),lerp(50,64,k)),ROSHAN,[('golu',s.tay(t),face('khush',blink=blink(t+1)),G,muh(G,D,.6)),('papa',s.tay(t+1,'R'),face('khush',look=(-.4,.2)),D,muh(D,G,.6)),('maa',taali(t),face('hasna'),(.15,2.0),math.pi)],props=[s.cur.at()],W=W,H=H)
    def s8(s,t,T,W,H):
        k=E3(t/T);return s.scene('khelghar',(lerp((-1.0,-1.75,1.0),(-1.28,-1.25,1.02),k),(G[0],G[1],.92),46,-.04),ROSHAN,[('golu',{**s.tay(t,'R',.10),'head':(0,.05,.08*S(t*5))},face('neend',mouth='tongue',eyes='squeeze' if t>.35 else 'dot',brow=(.0,.2)),G,muh(G,D,.45))],W=W,H=H,focus=1.4,ap=.003,main='golu')
    def s9(s,t,T,W,H):
        a=E3((t-.55)/.35);b=inn((t-1.16)/.20,2);th=-1.*a*(1-b)+1.1*b;q=s.tay(t);q.update(twist=-.7*a*(1-b)+.9*b,hR=dict(p=(.34-.30*b,-.14*a*(1-b)+.10+.36*b,.98+.12*a),hand='fist',dir=(.5-1.0*b,.2+.5*b,.9),z='top',over=bat()),hip=(0,.05*b,-.04*a));bz=lerp((.75,.35,1.1),(-1.22,.10,.86),min(1,t/1.30));bz[2]+=.35*math.sin(min(1,t/1.30)*math.pi);im=s.scene('khelghar',(lerp((-2.2,-2.6,1.15),(-2.0,-2.2,1.0),t/T)+shake(t-1.3,.05),(-1.35,.1,.85),54,.03),ROSHAN,[('golu',q,face('dard',mouth='grit',sweat=0),G,muh(G,D,.62))],props=[s.ball.at(bz),s.cur.at()],W=W,H=H,main='golu');return FX.pop(im,*s.px((-1.22,.10,.86)),t-1.30,120)
    def s10(s,t,T,W,H):
        k=min(1,t/.50);p=lerp((-1.2,.10,.86),(1.16,.80,.65),k);p[2]+=.30*math.sin(k*math.pi);e=p+[-1.15,-.75,.35]
        if t>.50:u=t-.50;p=np.array([1.16+2.2*u,.80+.8*u,.65+1.6*u-4*u*u])
        im=s.scene('khelghar',(e+shake(t-.5,.04),lerp((.6,.6,.75),(1.16,.80,.70),k),50,.08*(1-k)),ROSHAN,[],props=[s.ball.at(p,k=1.25)]+([dhool(dust((1.16,.80,.60),t-.5,9,.06,2,.35))] if t>.5 else []),W=W,H=H);im=FX.pop(im,*s.px((1.16,.80,.62)),t-.50,130);x,y=s.px(p);return FX.streaks(im,x,y,-1,.05,9,int(t*15),(120,380),26,a=.6,w=5) if t<.5 else im
    def s11(s,t,T,W,H):
        k=out(t/.62,2);x=lerp(1.5,2.55,k);z=.75*math.sin(min(1,t/.62)*math.pi);return s.scene('khelghar',((1.35,-3.4,.75)+shake(t-.55,.13),(1.95,.2,lerp(1.50,1.05,k)),64,-.06),ROSHAN,[('papa',dict(air=1,roll=-1.05*k,pivot=(0,0,.9),head=(0,.05,.25),hL=dict(p=(-.40,.18,1.32),hand='open',dir=(-.5,.2,1),z='top'),hR=dict(p=(.40,.18,1.30),hand='fist',dir=(.4,.2,1),z='top',over=bat()),fL=dict(p=(-.26,-.05,.10),pitch=.5),fR=dict(p=(.22,.10,.18),pitch=.5),string=S(t*20)),face('hairan',mouth='shout',k=1.),(float(x)-.25,-.35,float(z)-.30*k),math.pi+.12)],props=[dhool(dust((2.5,-.4,0),t-.58,16,.30))] if t>.58 else [s.cur.at()],W=W,H=H)
    # 12-15  the excuse
    def s12(s,t,T,W,H):
        m=s.mouth(s.now,'p1');k=out(t/T);c=(2.35,-.35);return s.scene('khelghar',(lerp((1.6,-2.9,.95),(1.85,-2.45,.92),k)+shake(t,.05),(2.3,-.35,.78),50,.03),ROSHAN,[('papa',{**zameen(t),'head':(.10*S(t*6),.12,.10*S(t*5)),'hL':dict(p=(-.40,.16,1.18+.03*S(t*9)),hand='flat',dir=(.7,.1,.9),z='top'),'hR':dict(p=(.44,.12,1.02),hand='fist',dir=(.3,.1,1),z='top',over=bat())},face('dard',mouth='shout' if m>.10 else 'wavy',k=.3+.7*m,sweat=0,look=(0,0)),c,math.pi+.12)],props=[s.par.at((c[0],c[1]-.02,0))],W=W,H=H,focus=2.2,ap=.002,main='papa')
    def s13(s,t,T,W,H):
        k=E3(t/T);q=khada(t);q['head']=(.10-.75*E3((t-.25)/.45),.12,0);return s.scene('khelghar',(lerp((-1.2,-1.55,.98),(-1.0,-1.25,1.0),k),(-1.0+.0,.2,1.02),50),ROSHAN,[('golu',{**q,'hR':dict(p=(.27,.12,.70),hand='fist',dir=(.1,.3,-.9),over=bat())},face('normal',look=(.7,-.4),mouth='flat',blink=blink(t+1.6)),(-1.05,.0+-.55),math.pi+.35)],W=W,H=H,focus=1.0,ap=.0025,main='golu')
    def s14(s,t,T,W,H):
        k=out(t/T);return s.scene('khelghar',(lerp((.1,-.3,1.95),(.05,.55,2.05),k),lerp((.25,2.9,1.9),(.0,2.9,2.05),k),50,.02),ROSHAN,[],W=W,H=H)
    def s15(s,t,T,W,H):
        k=E3(t/T);u=t>.80;return s.scene('khelghar',(lerp((-1.0,-2.9,.98),(-.98,-2.55,.98),k),(-.80,-.6,.86),50),ROSHAN,[('golu',{**khada(t),'head':(0,0,.02),'hR':dict(p=(.27,.12,.70),hand='fist',dir=(.1,.3,-.9),over=bat())},face('bore',look=(0,0)) if not u else face('bore',eyes='half',mouth='side',brow=(.12,0),brow2=(-.02,.1)),(-1.05,-1.0),math.pi),('papa',{**zameen(t),'head':(.2,.1,.1)},face('khush',look=(-.8,0)) if u else face('dard',sweat=0),(-.02,-.62),math.pi+.35)],props=[s.par.at((-.02,-.64,0))],W=W,H=H,focus=1.7,ap=.002,main='golu')
    # 16-19  one line on the wall
    def s16(s,t,T,W,H):
        k=out(t/.4);im=s.scene('khelghar',(lerp((-1.5,-3.2,.30),(-1.25,-2.55,.36),k),(-1.05,-1.0,.86),52,-.05*k),ROSHAN,[('golu',{**khushi(t),'hR':dict(p=(.34,.05,1.42),hand='fist',dir=(.3,0,1),over=bat())},face('hasna'),(-1.05,-1.0),math.pi+.1)],W=W,H=H,main='golu');return FX.speedlines(im,960,520,.35*(1-t/T),int(t*12))
    def s17(s,t,T,W,H):
        k=E3(t/T);x=lerp(-1.75,-2.5,E3(t/1.0));w=t<1.1;q=chal(t*.95) if w else khada(t);q={**q,'hR':dict(p=(.10,.42,1.0+.45*E3((t-.75)/.4)),hand='hold',dir=(-.1,.8,.6),z='top')};return s.scene('khelghar',(lerp((-.7,-1.5,1.25),(-1.15,-.9,1.35),k),lerp((-1.7,2.1,1.30),(-2.3,2.4,1.42),k),58),ROSHAN,[('papa',q,face('khush',look=(.3,0)),(float(x),2.15),1.95),('golu',{**khada(t+1),'head':(.1,.35,0)},face('khush',look=(0,-.6)),(-1.0,1.75),1.95)],W=W,H=H)
    def s18(s,t,T,W,H):
        k=E3((t-.25)/.65);return s._chalk(t,T,k,2.33-.21*k,W,H)
    def _chalk(s,t,T,k,z,W,H):
        T_=Thing();T_.cyl(-3.095,2.86,z-.0,.013,.10,'#ffffff',n=10);im=s.scene('khelghar',(lerp((-2.55,1.85,2.02),(-2.78,1.95,2.12),t/T),(-2.95,2.9,2.16),48,-.04),ROSHAN,[],props=[T_.at()]+([lakeer(1,k).at()] if k>.02 else [])+([dhool([((-3.095+.02*S(i*9),2.86,z-.03-.05*i*k),.012) for i in range(4)],'#ffffff')] if .02<k<.98 else []),W=W,H=H);return im
    def s19(s,t,T,W,H):
        k=E3(t/T);u=t>1.05;return s.scene('khelghar',(lerp((-1.6,-.7,.95),(-2.0,-1.35,1.15),k),lerp((-2.3,2.6,1.55),(-2.15,2.5,1.45),k),56),ROSHAN,[('papa',{**kamar(t),'head':(-.1,-.10 if not u else 0,.06)},face('khush') if not u else face('shaitan',eyes=('half','closed'),mouth='smirk'),(-1.75,2.15),math.pi+.25),('golu',{**khada(t+1),'head':(0,.1,.05*S(t*6)),'hL':dict(p=(-.30,.05,1.35),hand='peace',dir=(-.2,0,1))},face('hasna'),(-2.55,2.0),math.pi-.15)],props=[lakeer(1).at()],W=W,H=H,main='papa')
MUSIC=dict(raag='khamaj',sa=50,tempo=108,seed=NAAM,motif=[(0,.5),(2,.5),(4,.5),(2,.5),(5,1),(4,1)])
MIX=dict(sangeet=-14,asar=-16,fade_in=5,fade_out=3)
def music(M):
    M.bed('masti',0,9.4,.4,.6);M.bed('samjhao',9.6,14.6,.4,.6,False);M.bed('masti',18.4,21.9,.35,.45,False);M.bed('masti',22.2,26.6,.5,.7);M.motif('bansuri',26.7,1,.5,55,29.)
def sound(A):
    A('gasp-1',2.0,.18,.2);A('pencil-1',6.7,.12);A.whoosh(8.0,.2,500,1800,.5,.15)
    A.amb('crickets-1',9.5,28.9,.02);A.whoosh(14.40,.16,500,2200,.7,.2);A('impactWood_medium_001',14.72,.45,-.2,1.6);A('impactWood_medium_002',15.22,.40,.2,1.7);A.whoosh(15.42,.5,300,1300,.6,.25);A('impactSoft_medium_001',16.02,.55,.3);A('cloth1',16.1,.35,.3);A('clock_tick-1',20.05,.25);A.chalk(25.35,26.0,.22)
