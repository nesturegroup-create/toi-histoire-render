"""Original 15 second film: 'Socho agar baal dil ka haal bata dein'. The hair is the meter: it shows what the mouth hides."""
from engine.studio import *
from engine.toon import hx
import cairo
NAAM='baal-dil-ka-haal'
M_=dict(voice='mahila');PA=dict(voice='purush',pitch=.92,speed=1.02)
LINES=[('a1','मैं नाराज़ नहीं हूँ।',{**M_,'speed':1.08,'gap':.15}),('n1','सोचो अगर बाल, दिल का हाल बता दें!',dict(gap=.30,speed=1.25)),('z1','मुझे क्या फ़र्क पड़ता है!',dict(voice='mahila2',pitch=1.16,speed=1.2,gap=.12)),('s1','मुझे शोर पसंद नहीं!',dict(voice='purush2',pitch=.86,speed=1.1,gap=.14)),
 ('n2','और पापा? हमेशा टोपी में।',dict(gap=.26,speed=1.2)),('p1','सब ठीक है बेटा।',{**PA,'gap':.16}),('a2','मैं अब भी नाराज़ नहीं हूँ!',{**M_,'speed':1.12,'gap':2.45})]
PLANTS={'ammi ka jwalamukhi':('a1','a2'),'papa ki topi':('n2','p1')};NIYAM=dict(sfx_shuru=5,shot=(1.,2.6))
def topi(c,r):
    c.save();c.rotate(1.57);c.set_line_join(cairo.LINE_JOIN_ROUND)
    def sh(co):c.set_source_rgb(*hx(co));c.fill_preserve();c.set_source_rgb(.135,.02,.40);c.set_line_width(.2*r);c.stroke()
    c.new_path();c.arc(0,-1.6*r,2.9*r,math.pi,2*math.pi);c.close_path();sh('#2f7dc0');c.new_path();c.move_to(-3.1*r,-1.7*r);c.line_to(3.0*r,-1.7*r);c.curve_to(4.6*r,-1.6*r,4.6*r,-.9*r,3.2*r,-.9*r);c.line_to(-2.9*r,-1.1*r);c.close_path();sh('#256199');c.restore()
def tapka(t):
    """rain that escapes from under the cap"""
    def f(p,T):
        c=p.c;R=T['HR'];x,y=T['hc']
        for sg,o in((-1,0.),(1,.45)):
            u=(t*1.1+o)%1.3
            if u>1:continue
            X,Y=x+sg*.97*R,y+(-.42+1.7*u*u)*R;z=.12*R*min(1,u*6+.3);c.new_path();c.move_to(X,Y-z*1.5);c.curve_to(X+z*1.1,Y-z*.1,X+z*.8,Y+z*.9,X,Y+z*.9);c.curve_to(X-z*.8,Y+z*.9,X-z*1.1,Y-z*.1,X,Y-z*1.5);c.set_source_rgb(*hx('#7cc6ff'));c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(p.lw*.7);c.stroke()
    return f
class Kahani(Film):
    cuts=[('c1',1.75),('c2',2.60),('c3',4.12),('c4',5.60),('c5',7.35),('c6',9.27),('c7',10.52),('c8',11.80),('c9',13.0),('c10',15.3)];END=15.4
    def people(s):
        papa=dict(hair='kuch_nahi',top='sweater',top_col='#3fa66a',trim='#ffffff',bottom='suit',bottom_col='#4a4668',mooch='badi',mooch_col='#3a2230',wide=1.15,size=1.05)
        return dict(golu=Toon('golu',size=.80),ammi=Toon('ammi',hair='kuch_nahi',top='kurti',top_col='#e0407f',trim='#ffcf3a',bottom='salwar',bottom_col='#ffe08a',lash=True,acc=('apron','bindi','choodi')),
            papa=Toon('papa',**papa,hat='cap',hat_col='#2f7dc0'),papa2=Toon('papa2',**papa),zara=Toon('zara',size=.92,hair='kuch_nahi',top='jacket',top_col='#6a4bc4',inner='#ffe08a',bottom='jeans',bottom_col='#2b3f7a',glasses='#ff4f7b',lash=True,shoe='#ffcf3a'),
            sir=Toon('sir',size=1.04,hair='kuch_nahi',age='boodha',top='suit',top_col='#4b5a78',inner='#ffffff',trim='#d6433b',bottom='suit',bottom_col='#3a4560',mooch='badi',mooch_col='#8d86a0',glasses='#33304a',wide=1.1),
            dadi=Toon('dadi',size=.9,hair='kuch_nahi',age='boodha',top='saree',top_col='#18a5a0',inner='#ffb52e',trim='#ffffff',glasses='#ffcf3a',lash=True,acc=('choodi',)),bilal=Toon('bilal',size=.94,hair='kuch_nahi',top='shirt',pattern='check',top_col='#e5533d',pat_col='#ffe08a',bottom='shorts',bottom_col='#3f8a4a',acc=('basta','moze')))
    def meethi(s,t):
        """sweet, much too calm: hands folded in front"""
        q=khada(t);q.update(hL=dict(p=(-.05,.27,.88),hand='flat',dir=(.7,.2,.2),z='top'),hR=dict(p=(.05,.29,.89),hand='flat',dir=(-.7,.2,.2),z='top'),head=(0,0,.10));return q
    def c1(s,t,T,W,H):
        k=E3(t/T);m=s.mouth(s.now,'a1');return s.scene('ghar',(lerp((1.62,-1.75,1.34),(1.50,-1.42,1.42),k)+shake(.02,.02,1.6),(1.45,.4,lerp(1.80,1.84,k)),66,.03*S(t*21)),'ghar_din',[('ammi',{**s.meethi(t),'baal':baal('jwalamukhi',t*1.3+.6,1.05+.35*k)},face('khush',mouth='open' if m>.08 else 'smile',k=.3+.7*m,blink=blink(t+1.75)),(1.45,.4),math.pi+.05)],W=W,H=H,focus=2.5,ap=.002)
    def c2(s,t,T,W,H):
        k=out(t/.3);T_=Thing();[T_.ball(-.9+.55*i+.1*S(i*9),-.4-.2*(i%2),2.5-3.4*((t*1.1+i*.27)%1.)**1.5,.055+.02*(i%2),('#ff5a1f','#ffc21a')[i%2],sub=2,em=1.) for i in range(5)];return s.scene('ghar',(lerp((-.45,-2.3,1.1),(-.35,-1.9,1.02),k)+shake(t,.05),(-.35,.0,1.02),52,-.05),'ghar_din',[('golu',{**dar(t),'hL':dict(p=(-.24,.10,1.36),hand='flat',dir=(.7,.1,.7),z='top'),'hR':dict(p=(.24,.10,1.36),hand='flat',dir=(-.7,.1,.7),z='top')},face('dara',look=(.6,-.5),sweat=.2+t*.4),(-.35,-.2),math.pi+.25)],props=[T_.at()],W=W,H=H,main='golu')
    def c3(s,t,T,W,H):
        k=E3(t/T);w=lambda x,v:x+v*t;P=[('dadi','chaand',face('khush'),w(-2.45,.45),.3,1),('sir','disco',face('gusse_me_chillana'),w(-1.35,.25),1.0,1),('bilal','bijli',face('khush'),w(.45,-.15),.15,-1),('zara','phool',face('bore'),w(1.65,-.40),1.1,-1),('ammi','jwalamukhi',face('shant'),w(2.75,-.55),.3,-1)];return s.scene('sadak',(lerp((-1.0,-3.75,.75),(.35,-3.55,1.15),k),lerp((-.1,.6,1.42),(.15,.6,1.42),k),68,.03*(1-k)),'din',[(n,{**chal(t*1.1+i*.37),'baal':baal(b,t+i,1.)},f,(float(x),y),math.pi+.75*d) for i,(n,b,f,x,y,d) in enumerate(P)],W=W,H=H)
    def c4(s,t,T,W,H):
        k=E3(t/T);m=s.mouth(s.now,'z1');b=min(1,max(0,(t-.12)/.85));return s.scene('kaksha',(lerp((-.30,-3.15,1.25),(-.20,-2.85,1.28),k),lerp((-.20,.0,1.40),(-.20,0,1.62),k),56,-.03),'ghar_din',[('zara',{**haath_baandh(t),'head':(-.25*(t<.9),.02,.05),'baal':baal('phool',t,b)},face('bore',look=(-.7,0),mouth='talk' if m>.08 else 'flat',k=m,blush=1 if b>.5 else 0),(-.75,-1.0),math.pi+.15),('golu',{**khada(t),'head':(.0,.12,.05)},face('hairan' if t>.6 else 'normal',look=(-.5,-.7)),(.45,-.95),math.pi-.55)],W=W,H=H)
    def c5(s,t,T,W,H):
        k=out(t/.35);m=s.mouth(s.now,'s1');im=s.scene('kaksha',(lerp((-1.6,-.2,1.05),(-1.35,.30,1.12),k)+shake(t,.03),(-1.25,2.4,lerp(1.55,1.86,k)),66,.05*S(t*7)),look('ghar_din',mul=(.90,.86,1.)),[('sir',{**haath_baandh(t),'hip':(.05*S(t*12.5),0,-.03*abs(S(t*12.5))),'side':.13*S(t*12.5),'head':(0,-.05,-.16*S(t*12.5)),'baal':baal('disco',t,1.)},face('gussa',mouth='shout' if m>.1 else 'frown',k=.3+.7*m),(-1.25,2.4),math.pi)],W=W,H=H);return im
    PP=(-1.82,.86);GP=(-.98,.86,.30)
    def c6(s,t,T,W,H):
        k=E3(t/T);return s.scene('ghar',(lerp((-.6,-3.2,1.55),(-1.05,-2.25,1.38),k),lerp((-1.3,.7,1.15),(-1.55,.7,1.18),k),56,.02),'ghar_shaam',[('papa',{**baitha(t,mez=.62),'extra':tapka(t)},face('khush',blink=blink(t+1.7)),s.PP,math.pi+.05),('golu',{**khada(t+1),'head':(.0,-.05,0)},face('soch',look=(-.7,-.2),mouth='line'),s.GP,math.pi-.6)],W=W,H=H)
    def c7(s,t,T,W,H):
        k=E3(t/T);m=s.mouth(s.now,'p1');return s.scene('ghar',(lerp((-1.72,-1.2,1.18),(-1.76,-.85,1.18),k),(-1.82,.86,1.20),46,-.02),'ghar_shaam',[('papa',{**baitha(t,mez=.62),'extra':tapka(t+.55),'head':(0,.02,.04)},face('khush',mouth='talk' if m>.08 else 'smile',k=m,brow=(.05,-.34)),s.PP,math.pi)],W=W,H=H,focus=2.0,ap=.003,main='papa')
    def c8(s,t,T,W,H):
        k=E3(t/T);u=E3((t-.18)/.35);b=max(0,min(1,(t-.25)/.35));A=('papa',{**baitha(t,mez=.62),'extra':tapka(t+.8)}) if t<.22 else ('papa2',{**baitha(t,mez=.62),'head':(0,-.10*b,0),'baal':baal('badal',t,b)});hz=lerp(1.52,1.95,u);return s.scene('ghar',(lerp((-1.35,-1.85,1.32),(-1.40,-1.55,1.36),k),(-1.48,.86,lerp(1.28,1.45,u)),58,.02),'ghar_shaam',[(A[0],A[1],face('khush',brow=(.05,-.34)) if t<.45 else face('dukhi',mouth='wavy',look=(0,.5)),s.PP,math.pi+.05),('golu',{**khada(t),'hR':dict(world=(float(lerp(-1.60,-1.42,u)),.74,float(hz)),hand='hold',dir=(0,0,1),z='top',**({'over':topi} if t>=.22 else {}))},face('normal',look=(-.7,-.2)) if t<.35 else face('dukhi',look=(-.7,-.1)),s.GP,math.pi-.5)],W=W,H=H)
    def c9(s,t,T,W,H):
        k=E3(t/T);b=max(0,(t-.32)/.5);j=lambda q:{**q,'side':.0};A=dict(hip=(0,.0,-.03),lean=.16,head=(.0,-.16,-.10),hL=dict(p=(-.02,.40,.70),hand='flat',dir=(.8,.4,.1),z='top'),hR=dict(p=(.20,.36,.84),hand='rest',dir=(-.2,.8,.1)),squash=1+.03*math.exp(-6*t)*C(t*25));return s.scene('ghar',(lerp((1.05,-3.3,1.15),(1.05,-2.95,1.30),k),lerp((.95,-.5,1.22),(.95,-.5,1.50),k),56,-.02),look('ghar_shaam',mul=(1.,.93+.07*min(1,b),.90+.08*min(1,b)),expo=1.02+.12*min(1,b)),[('papa2',{**A,'baal':baal('badal',t+2,1-b) if b<.12 else baal('dhanak',t,min(1,b))},face('dukhi') if b<.12 else face('khush',eyes='happy',brow=(.05,-.3)),(.72,-.45),math.pi+.50),('golu',{**khada(t),'lean':.12,'hip':(0,0,-.07),'head':(0,0,.14),'hL':dict(p=(-.12,.40,.86),hand='flat',dir=(.3,.7,.1)),'hR':dict(p=(.16,.40,.80),hand='flat',dir=(-.3,.7,.1),z='top')},face('shant'),(1.33,-.58),math.pi-.62)],W=W,H=H)
    def c10(s,t,T,W,H):
        m=s.mouth(s.now,'a2');k=E3(t/T);a=out((t-.05)/.4);g=E3((t-.5)/.9);sh=shake(max(0,t-.95),.05,1.4,.6) if t>.95 else 0;u=E3((t-1.0)/.35);d={**dar(t)};d['hip']=(d['hip'][0],0,-.05-.14*u);d.update(hL=dict(p=(-.14,.27,.86-.10*u),hand='fist',dir=(.3,.2,1),z='top'),hR=dict(p=(.14,.27,.86-.10*u),hand='fist',dir=(-.3,.2,1),z='top'));im=s.scene('ghar',(lerp((1.35,-3.9,1.25),(1.35,-3.55,1.30),k)+sh,(1.35,.0,lerp(1.38,1.52,k)),62,.02*S(t*30)*(t>.95)),look('ghar_shaam',mul=(1.,.92-.06*g,.88-.10*g)),[('papa2',{**d,'baal':baal('dhanak',t+1,1.)},face('khush') if t<.55 else face('dara',look=(.8,-.2),sweat=.2+t*.3),(.45,-.35),math.pi+.35),('golu',{**d},face('khush') if t<.4 else face('dara',look=(.7,-.3),sweat=.1+t*.3),(1.10,-.60),math.pi+.30),('ammi',{**s.meethi(t),'baal':baal('jwalamukhi',t*1.5,.9+.9*g)},face('khush',mouth='open' if m>.08 else 'smile',k=.3+.7*m),(float(lerp(3.6,2.25,a)),.1),math.pi-.12)],W=W,H=H);return im
MUSIC=dict(raag='khamaj',sa=50,tempo=120,seed=NAAM,motif=[(0,.5),(2,.5),(4,.5),(5,.5),(4,1)])
MIX=dict(sangeet=-13,asar=-15,fade_in=.4,fade_out=.5)
def music(M):
    M.bed('masti',0,7.3,.5,.7);M.bed('udaas',7.4,11.7,.4,.55,False);M.motif('piano',7.6,1,.55,52,11.6,2);M.bed('pyaar',11.75,13.05,.5,.7,False);M.motif('bansuri',11.9,1,.28,62,13.1);M.bed('masti',13.1,15.3,.6,.9,False);M.hit(13.95,.45)
def sound(A):
    A('explosionCrunch_001',.05,.30,.1,.7,None,2500);A.amb('campfire-1',0,1.75,.06);A('gasp-1',1.80,.25,-.2);A.whoosh(1.78,.4,1400,350,.3,.2);A('pop-1',4.45,.35,-.2,1.1);A('pop-1',4.72,.28,0,1.3);A('chime-1',5.62,.18)
    A('drip-1',8.0,.30);A('drip-2',9.75,.30);A('pop-1',10.78,.30,0,.8);A.amb('rain-1',10.9,12.2,.09);A('chime-1',12.35,.25);A('explosionCrunch_001',13.95,.45,.3,.6,None,2200);A.sub(13.95,80,40,1.1,3,.3)
