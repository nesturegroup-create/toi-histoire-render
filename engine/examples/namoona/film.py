"""NAMOONA: 'Jhooth ka sir' - a finished small story, also the template for new ones. Copy the ideas of the structure, not the story.
Order of work: LINES -> `kahani.py awaaz` -> cuts from the printed times -> shots -> `photo`, `patti`, `pura` -> sound -> render."""
from engine.studio import *
NAAM='jhooth-ka-sir'
PLANTS={'doodh ka gamla':('g1','g3'),'maa ka sir':('m1','l7')}
GOLU=dict(voice='purush2',pitch=1.30,speed=1.12);MAA=dict(voice='mahila',speed=1.12)
LINES=[('l1','सोचो, तुम्हारे हर झूठ पर, तुम्हारा सिर थोड़ा और बड़ा हो जाए!'),
 ('l2','सुबह, माँ ने पूछा।',dict(gap=.22)),('m1','दूध पिया?',{**MAA,'gap':.10}),('g1','पूरा पी लिया माँ!',{**GOLU,'gap':.22}),
 ('l3','स्कूल में, टीचर ने पूछा, होमवर्क कहाँ है?',dict(gap=.62)),('g2','कुत्ता खा गया सर!',{**GOLU,'gap':.18}),
 ('l4','और शाम होते होते, तुम ज़मीन पर थे ही नहीं।',dict(gap=.70)),
 ('l5','नीचे आने का, बस एक ही रास्ता था।',dict(gap=.45)),('l6','सच!',dict(gap=.22)),
 ('g3','माँ! दूध गमले में डाला था!',{**GOLU,'gap':.28}),
 ('l7','पर रुको। माँ का सिर, इतना बड़ा कैसे?',dict(gap=1.55))]

def gamla():
    """flower pot that got the milk"""
    T=Thing();T.lathe(0,0,0,[(.15,0),(.24,.30),(.27,.31),(.27,.37),(.22,.37),(.21,.33)],'#d9673c','plaster',28);T.cyl(0,0,.325,.21,.02,'#fdfdff',n=28);T.tube([(0,0,.33),(.01,0,.62),(-.02,0,.80)],.018,'#3f9a2f',8)
    for a,z in((.3,.50),(2.4,.58),(4.4,.66),(1.4,.74),(3.4,.80),(5.4,.82)):T.ball(math.cos(a)*.13,math.sin(a)*.13,z,.13,'#57b53a',sub=3,sq=(1.,.55,.35))
    return T
def gilas(k=1.):
    T=Thing();T.lathe(0,0,0,[(.055,0),(.075,.20),(.068,.20),(.05,.02)],'#dff3ff',n=24);k>0 and T.cyl(0,0,.012,.058,.17*k,'#ffffff',n=24);return T

class Kahani(Film):
    cuts=[('s1',1.9),('s2',3.05),('s3',4.65),('s4',6.03),('s5',7.08),('s6',8.42),('s7',8.95),('s8',10.5),('s9',11.75),('s10',13.2),('s11',13.95),('s12',15.35),('s13',17.1),('s14',18.5),('s15',19.7),('s16',20.5),('s17',22.5),('s18',24.0),('s19',25.2),('s20',26.6),('s21',28.4)];END=28.7
    def people(s):
        s.pot,s.gl=gamla(),gilas(.12)
        return dict(golu=Toon('golu'),maa=Toon('maa',hair='juda',hair_col='#7a3f1c',top='saree',top_col='#d1335b',inner='#1f8a7a',trim='#ffcf3a',lash=True,acc=('bindi','choodi')),
            sir=Toon('sir',hair='ganja',hair_col='#8d86a0',age='boodha',top='sweater',top_col='#3f6fc4',trim='#ffffff',bottom='suit',bottom_col='#4a4668',mooch='badi',glasses='#33304a',shoe='#4a4668'),
            pinky=Toon('pinky',size=.92,hair='choti',top='school',top_col='#ffffff',trim='#e5383b',bottom='skirt',bottom_col='#2c3a86',lash=True),raju=Toon('raju',size=.92,hair='spiky',hair_col='#7a3a14',top='school',top_col='#ffffff',trim='#e5383b',bottom='shorts',bottom_col='#2c3a86'),
            chacha=Toon('chacha',hair='chhote',hair_col='#2a1a3e',top='kurta',top_col='#f3e3c0',bottom='pyjama',bottom_col='#ffffff',mooch='chhoti',wide=1.15))
    # 1  the strangest moment of the story comes first
    def s1(s,t,T,W,H):
        k=inn(t/T,2.2);a=t*9;q=dict(hip=(0,0,0),tilt=-.10+.06*S(a*.5),air=1,sir=2.3+.05*S(a),head=(.1*S(a*.4),0,.05*S(a*.6)),hL=dict(p=(-.42,.12,1.12+.14*S(a)),hand='open',dir=(-1,0,.6)),hR=dict(p=(.42,.12,1.12-.14*S(a)),hand='open',dir=(1,0,.6)),fL=dict(p=(-.12,.16*S(a),.04)),fR=dict(p=(.12,-.16*S(a),.04)),string=S(a))
        z=9.6+.12*S(t*3);im=s.scene('sadak',(lerp((3.4,-9.2,11.6),(.75,-3.9,11.0),k),(0,0,lerp(10.0,10.9,k)),lerp(58,50,k),.10-.12*k),'din',[('golu',q,face('dara',sweat=.2+t*.3),(0,0,z),math.pi-.15)],W=W,H=H);return FX.zoomblur(im,W*.5,H*.42,.05*k*(1-k)*4)
    # 2  the street looks up
    def s2(s,t,T,W,H):
        k=out(t/T);A=[('chacha',{**ishara((.25,.2,1.),'R',t),'head':(0,.42,0)},face('hairan'),(-1.1,.7),math.pi-.35),('raju',{**chaunk(t),'head':(0,.45,0)},face('hairan',look=(0,-1)),(.35,.15),math.pi+.1),('pinky',{**khada(t),'head':(.1,.45,0),'hL':dict(p=(-.10,.28,.98),hand='flat',dir=(.5,.1,1),z='top')},face('hairan',mouth='o'),(1.45,.8),math.pi+.4)]
        return s.scene('sadak',(lerp((-.6,-2.9,.40),(-.2,-2.5,.46),k)+shake(t,.03),(.15,.4,1.45),56,-.05),'din',A,W=W,H=H)
    # 3  it grows
    def s3(s,t,T,W,H):
        g=1.25+.38*bounce((t-.18)/1.,3,7)*(t>.18)+.55*bounce(t-.82,3,7)*(t>.82);p=(0,0,9.4);q=dict(**{**khada(t),'sir':float(g)},air=1);im=s.scene('sadak',((.5,-3.5,10.7+.25*t),(0,0,10.6+.35*t),52,.04*S(t*3)),'din',[('golu',q,face('hairan',stretch=.06*S(t*20)*math.exp(-4*t),pupil=.8),p,math.pi-.1)],W=W,H=H);x,y=s.px((0,0,10.6+.22*(g-1)))
        for t0 in(.18,.82):im=FX.pop(im,x,y,t-t0,330*g*.62)
        return im
    # 4  morning, the question
    def s4(s,t,T,W,H):
        k=E3(t/T);return s.scene('ghar',(lerp((2.6,-3.5,1.55),(1.7,-3.0,1.35),k),lerp((.2,1.,1.05),(.3,.6,1.10),k),60),'ghar_din',[('maa',{**kamar(t),'lean':.05+.1*k},face('ghamand',brow=(0,.2),mouth='flat'),(1.55,.45),math.pi+1.0),('golu',khada(t),face('normal',look=(.7,0),blink=blink(t+2.4)),(-.35,.0),math.pi-.85)],W=W,H=H)
    def s5(s,t,T,W,H):
        k=t/T;m=s.mouth(s.now,'m1');return s.scene('ghar',(lerp((.15,-1.15,1.22),(.45,-.75,1.30),out(k)),(1.5,.45,1.36),44,-.05),'ghar_din',[('maa',{**ishara((-.5,1,.1),'R',t),'lean':.10+.06*m,'head':(0,0,.08)},face('gussa',mouth='talk' if m>.08 else 'flat',k=m,eyes='half',brow=(.02,.22)),(1.55,.45),math.pi+.75)],W=W,H=H,focus=1.5,ap=.0035)
    # 6  first lie, first pop
    def s6(s,t,T,W,H):
        m=s.mouth(s.now,'g1');t0=1.12;g=1+.30*bounce(t-t0,3,7)*(t>t0);q=khada(t);q.update(hL=dict(p=(-.30,.34,1.00),hand='thumb',dir=(-.3,.2,.15),z='top',flip=-1),sir=float(g),lean=-.04,head=(0,.04,.10*m));f=face('ghamand',mouth='open' if m>.10 else 'smirk',k=m) if t<t0 else face('hairan',stretch=.10*math.exp(-6*(t-t0))*math.cos((t-t0)*30));im=s.scene('ghar',(lerp((-1.25,-1.75,1.12),(-.95,-1.45,1.24),out(t/T)),(-.33,0,1.36),46,.05),'ghar_din',[('golu',q,f,(-.35,0),math.pi+.35)],W=W,H=H,focus=1.6,ap=.0032);return FX.pop(im,*s.px((-.35,0,1.44)),t-t0,400)
    # 7  the truth, half a second
    def s7(s,t,T,W,H):
        k=out(t/.22,2);im=s.scene('ghar',(lerp((1.2,-.9,1.0),(2.0,-.25,.72),k)+shake(t-.2,.01),lerp((1.0,1.,1.1),(2.25,.95,.42),k),44),'ghar_din',[],props=[s.pot.at((2.25,1.05,0),k=1.25),s.gl.at((1.86,.72,.0),Rx(-.0),1.3)],W=W,H=H,focus=1.6,ap=.003);return FX.whip(im,t/.22 if t<.22 else 1,.2)
    def cls(s,t,g,f,extra=()):
        A=[('golu',{**baitha(t,mez=.62),'sir':g},f,(-.34,.30),math.pi),('raju',{**baitha(t+1,mez=.62),'head':(-.45,0,0)},face('hasna') if g<1.5 else face('hairan'),(.34,.30),math.pi),('pinky',{**baitha(t+2,mez=.62),'head':(.5,0,0)},face('hairan' if g>1.5 else 'khush',look=(.6,0)),(-2.16,.30),math.pi)];return A+list(extra)
    def s8(s,t,T,W,H):
        k=E3(t/T);return s.scene('kaksha',(lerp((-3.4,-3.3,1.95),(-1.5,-3.0,1.50),k),lerp((.6,1.6,1.05),(-.25,.9,1.10),k),58),'ghar_din',s.cls(t,1.3,face('normal',look=(.5,-.3),blink=blink(t+2.2)),[('sir',{**chal(t*.9,.6),'head':(-.3,0,0)},face('bore'),(-2.6+.75*t,2.35),math.pi/2+math.pi+.4)]),W=W,H=H)
    def s9(s,t,T,W,H):
        k=out(t/.5);b=noise(t*1.2,2,.8);return s.scene('kaksha',(lerp((-.7,.10,1.02),(-1.0,.42,1.10),k),(-1.42,2.3,1.24),50,-.07),'ghar_din',[('sir',{**ishara((.55,.7,-.05),'R',t),'lean':.16*k,'head':(0,-.05,.04*b)},face('gussa',mouth='shout' if (t*5)%1>.42 else 'frown',k=.55),(-1.45,2.3),math.pi+.10)],W=W,H=H,focus=1.9,ap=.0025)
    # 10-11  second lie
    def s10(s,t,T,W,H):
        m=s.mouth(s.now,'g2');k=E3(t/T);return s.scene('kaksha',(lerp((.55,-1.75,1.25),(.25,-1.35,1.22),k),(-.30,.3,1.16),44,.03),'ghar_din',s.cls(t,1.3+.03*S(t*18)*k,face('ghamand',look=(.4*S(t*3),0),mouth='open' if m>.10 else 'smirk',k=m,sweat=.2+t*.2)),W=W,H=H,focus=1.8,ap=.0025)
    def s11(s,t,T,W,H):
        g=1.3+1.25*bounce(t-.04,2.6,6)*(t>.04);A=s.cls(t,float(g),face('hairan',pupil=.7,stretch=.05*S(t*26)*math.exp(-5*t)));p=out(t/.18);A[1]=('raju',{**baitha(t,mez=.62),'side':.45*p,'head':(-.3,0,.3*p)},face('hairan'),(.34+.42*p,.30),math.pi);im=s.scene('kaksha',((.15,-3.3+.35*out(t/.3),1.55)+shake(t,.10),(-.1,.3,1.35),58,.02),'ghar_din',A,W=W,H=H);im=FX.pop(im,*s.px((-.34,.3,1.65)),t,560,2);return FX.zoomblur(im,W*.47,H*.4,.05*(1-t/.2)) if t<.2 else im
    # 12-13  lift-off
    def udta(s,t,g=2.55,up=0.):
        a=t*5;return dict(air=1,sir=g,hip=(.02*S(a),0,0),side=.05*S(a*.7),head=(.08*S(a*.5),-.12,.05*S(a*.6)),hL=dict(p=(-.40,.14,1.02+.10*S(a*1.6)),hand='open',dir=(-1,.2,.3)),hR=dict(p=(.40,.14,1.02-.10*S(a*1.6)),hand='open',dir=(1,.2,.3)),fL=dict(p=(-.11,.13*S(a*1.8),.03),pitch=.4),fR=dict(p=(.11,-.13*S(a*1.8),.03),pitch=.4),string=S(a))
    def s12(s,t,T,W,H):
        z=1.9*inn((t-.25)/1.15,1.7);return s.scene('sadak',(lerp((-1.9,-3.9,.34),(-1.5,-3.6,.30),t/T),(.1,.0,1.12+z*1.0+.25*inn(t/T)),60,.03-.06*t/T),'shaam',[('golu',s.udta(t),face('hairan' if t>.35 else 'normal',look=(0,1)),(0,0,float(z)),math.pi-.45),('raju',{**ishara((-.1,.6,1),'R',t),'head':(0,.35,0)},face('hairan'),(2.0,2.2),math.pi+.9)],W=W,H=H)
    def s13(s,t,T,W,H):
        k=t/T;z=9.2+1.1*k;return s.scene('sadak',(lerp((-2.6,-3.4,13.2),(1.4,-4.6,14.4),E3(k)),(0,.5,z+.7),58,.08-.12*k),'shaam',[('golu',s.udta(t+1),face('dara',look=(0,1),sweat=.2+t*.3),(0,0,z),math.pi-.25+.3*k)],W=W,H=H)
    def s14(s,t,T,W,H):
        z=10.6;k=E3(t/T);return s.scene('sadak',(lerp((-1.0,-3.6,10.9),(-.5,-3.0,11.3),k),(0,0,z+1.45),50,-.05*k),'shaam',[('golu',{**s.udta(t+2),'hR':dict(p=(.30,.34,1.02),hand='fist',dir=(-.4,.2,1),z='top')},face('soch',look=(.5*S(t*4),1.),eyes='dot',brow=(.05,-.35),brow2=(.05,-.35),mouth='wavy',sweat=.3),(0,0,z),math.pi-.12)],W=W,H=H)
    # 15  what he sees
    def s15(s,t,T,W,H):
        k=E3(t/T);f=blink(t+2.1);return s.scene('sadak',(lerp((.3,-1.2,11.6),(.2,-1.0,9.4),k)+[.05*S(t*4),.05*S(t*3),0],(.1,.9,0),36,.10*S(t*2)),'shaam',[('maa',{**haath_hilao(t),'head':(0,.75,0)},face('hairan',blink=f),(.1,.8),math.pi),('chacha',{**khada(t),'head':(0,.7,0)},face('hairan'),(1.7,1.7),math.pi+.5),('pinky',{**khushi(t),'head':(0,.6,0)},face('chamak'),(-1.5,1.4),math.pi-.4)],W=W,H=H)
    def s16(s,t,T,W,H):
        z=10.6;k=out(t/.35,4);im=s.scene('sadak',(lerp((-.9,-4.2,11.4),(-.10,-1.75,12.05),k),(0,0,z+1.45),50),'shaam',[('golu',s.udta(t+3),face('normal',brow=(-.05,.30),mouth='flat',eyes='dot'),(0,0,z),math.pi)],W=W,H=H);x,y=s.px((0,-.5,z+1.45));im=FX.zoomblur(im,x*W/1920,y*W/1920,.09*(1-k));return FX.speedlines(im,x,y,.55*k,int(t*15))
    def s17(s,t,T,W,H):
        z=10.6;m=s.mouth(s.now,'g3');a=-.55+.9*E3(t/T);e=(3.5*math.sin(a),-3.5*math.cos(a),11.3);return s.scene('sadak',(np.array(e)+shake(t,.02,1,.5)*m*3,(0,0,z+1.25),54,.05*S(t*6)*m),'shaam',[('golu',{**s.udta(t+4),'hL':dict(p=(-.30,.24,1.05),hand='open',dir=(-.3,.3,1),z='top'),'hR':dict(p=(.30,.24,1.05),hand='open',dir=(.3,.3,1),z='top'),'sir':2.55*(1+.03*m)},face('rona',mouth='shout' if m>.08 else 'wavy',k=.35+.75*m),(0,0,z),math.pi)],W=W,H=H)
    # 18  a balloon let go
    def s18(s,t,T,W,H):
        L=1.32;k=min(t/L,1);a=k*13;r=2.3*(1-k)**.7;p=np.array([r*math.sin(a),.2+r*.4*math.cos(a),max(0,8.2*(1-k)**1.35+.5*S(a*1.3)*(1-k))]);g=1+1.55*(1-k)**1.2;h=t-L
        if h<0:q=dict(air=1,sir=g,roll=a*.9,pivot=(0,0,1.),hL=dict(p=(-.42,.1,1.25),hand='open'),hR=dict(p=(.42,.1,.85),hand='open'),fL=dict(p=(-.2,.2,.1)),fR=dict(p=(.2,-.2,.15)));f=face('hairan',eyes='wide',mouth='shout',k=.9)
        else:p[2]=0.;q={**zameen(t),'squash':1-.28*math.exp(-9*h)*math.cos(h*34)};f=face('dard',eyes='spiral',mouth='wavy')
        pr=[dhool(dust((p[0],p[1],0),h,16,.34))] if h>0 else [];im=s.scene('sadak',(lerp((-.6,-6.6,3.4),(-.3,-4.2,1.15),E3(k))+shake(h,.12),(0,.2,lerp(5.8,.75,E3(k**1.1))),58),'shaam',[('golu',q,f,p,math.pi-.2)],props=pr,W=W,H=H)
        if h<0:x,y=s.px(p+[0,0,1.]);v=np.array([math.cos(a),-.4+.8*k]);im=FX.streaks(im,x,y,-v[0],-v[1],14,int(t*15),(120,420),70,a=.8,w=7,curve=.3)
        return im
    # 19-21  the last surprise
    def s19(s,t,T,W,H):
        k=E3(t/T);d=E3((t-.35)/.5);return s.scene('sadak',(lerp((-1.3,-2.6,.85),(-1.0,-2.1,.80),k),(.0,.2,.78),48),look('shaam',mul=(1-.28*d,.90-.27*d,.87-.18*d)),[('golu',{**zameen(t),'head':(-.35*d,.40*d,.12*S(t*5)*(1-d))},face('thaka',eyes='spiral',mouth='wavy') if t<.45 else face('normal',look=(-.4,-1),mouth='o',k=.4,blink=blink(t+2.)),(0,.2),math.pi+.15)],W=W,H=H,focus=2.2,ap=.002)
    def maa_(s,t,z=0.,up=0.):
        c=cheez('chocolate');return ('maa',{**khada(t),'air':z>0,'sir':2.15+.04*S(t*5),'hL':dict(p=(-.37,.16,.80),hand='hold',dir=(-.75,.2,.7),over=c),'hR':dict(p=(.16,.30,1.0),hand='flat',dir=(-.8,.2,.3),z='top'),'fL':dict(p=(-.10,.12*S(t*8)*up,0)),'fR':dict(p=(.10,-.12*S(t*8)*up,0))},face('sharm',mouth='wavy',look=(.7*S(t*3),0),sweat=.2+t*.3,brow=(.05,-.30)),(1.25,1.1,z),math.pi+.25)
    def s20(s,t,T,W,H):
        k=out(t/.55);return s.scene('sadak',(lerp((-.2,-2.2,.50),(.25,-2.35,1.05),k)+shake(t,.03),(1.1,1.0,lerp(.9,1.62,k)),52,-.06),'shaam',[s.maa_(t)],W=W,H=H)
    def s21(s,t,T,W,H):
        k=E3(t/T);z=1.7*inn((t-.25)/1.5,1.6);u=E3((t-.75)/.3);return s.scene('sadak',(lerp((-1.6,-4.3,1.15),(-1.35,-3.9,1.25),k),(.35,.4,lerp(1.25,1.45,k)),54),'shaam',[s.maa_(t+1.4,float(z),1.),('golu',{**(khada(t) if t>.0 else {}),'head':(-.75*(1-u),.35*(1-u),.06*u),'hL':dict(p=(-.235,.05,.74),hand='fist',dir=(1,.2,-.2),pole=(-1,-.3,.1)),'hR':dict(p=(.235,.05,.74),hand='fist',dir=(-1,.2,-.2),pole=(1,-.3,.1))},face('normal',look=(-.5,-.8)) if u<.5 else face('ghamand',look=(0,0),blink=blink(t+1.5)),(-.55,-.1),math.pi+.05)],W=W,H=H)

MIX=dict(sangeet=-14,asar=-16,fade_in=5,fade_out=5)
MUSIC=dict(raag='khamaj',sa=50,tempo=116,seed=NAAM,motif=[(0,.5),(2,.5),(4,1),(3,.5),(2,.5),(6,1),(4,1)])
def music(M):
    M.bed('jung',0,4.5,.35,.6,False);M.motif('clarinet',.1,1,.32,62,4.4,3);M.bed('masti',4.65,8.1,.5,.7);M.bed('masti',8.95,13.1,.55,.8);M.bed('rahasya',13.95,17.0,.5,.8);M.motif('bansuri',14.2,2,.55,60,17.,2);M.bed('tanav',17.15,20.35,.4,.9);M.bed('jeet',20.5,23.7,.5,.9);M.bed('samjhao',24.4,26.5,.4,.6,False);M.bed('masti',26.6,28.5,.7,.8)
    for t in(8.15,13.24,25.2):M.hit(t,.55)
def sound(A):
    A.amb('wind-2',0,4.6,.10,0,90,1400);A.whoosh(0.,1.9,160,1500,.85,.35);A('gasp-1',1.95,.30,-.3);A('gasp-2',2.02,.26,.3);[(A('pop-1',t,.5,0,.7),A.whoosh(t,.22,500,1500,.4,.2)) for t in(3.23,3.87)]
    A.amb('bird-1',4.65,8.4,.05,.4);A.cloth(4.9);A.whoosh(6.0,.16,1500,700,.4,.14);A('impactSoft_medium_001',7.35,.2);A('pop-1',8.22,.6,0,.6);A.whoosh(8.40,.2,600,2400,.5,.25);A('drip-1',8.62,.4);A('drip-2',8.80,.3)
    A.amb('crowd-1',8.95,13.9,.045,0,200,2400);A.steps([9.1,9.6,10.1],'lakdi',.22,-.3);A('impactWood_medium_002',10.55,.22);A('pop-1',13.24,.8,0,.45);A('boom-hit-soft',13.24,.35);A('impactWood_medium_001',13.38,.35,.4);A('gasp-3',13.45,.3,-.3)
    A.amb('wind-1',14.1,22.5,.10,0,80,900);A.slide(14.2,240,620,1.1,.07);A.amb('crickets-1',14.,28.6,.03,-.4);A('crow-1',16.2,.12,.5);A.heart(17.2,19.6,80,110,.35);A.whoosh(19.68,.35,300,2600,.7,.35);A('chime-1',19.95,.16)
    A.whoosh(22.5,1.3,2400,260,.12,.45);[A.slide(22.5+i*.16,760-60*i,540-48*i,.16,.10,(-.4,.4)[i%2]) for i in range(8)];A('ground_slam-1',23.82,.45);A('boom-hit-soft',23.82,.35);A.debris(24.0,.08,8);A.sub(24.5,70,45,.9,3,.3);A.whoosh(25.18,.2,1500,600,.4,.15);A('pop-1',25.24,.35,0,.6);A.slide(26.9,200,520,1.4,.06,.3);A.cloth(27.4);A('ding-1',27.55,.14)
