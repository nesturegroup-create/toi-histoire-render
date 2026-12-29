"""What If Every Shop Gave You Exactly What You Named, Ten Times Bigger?
Word-sync test: camera hits the exact spoken body part/object. Pip, mall/bazaar/schoolyard/padosi."""
from engine.studio import *
NAAM='wordsync-shops'
LINES=[('l01','Imagine your head under a hat bigger than a bus!'),('l02','Why? Every shop gives exactly what you name.'),('l03','Ten times bigger. No refunds. Ever.'),('l04',"List in hand: five gifts for Zara's birthday."),('l05','Eyes wide. Clock ticking. Zara waiting.'),('l06','Head first. "One hat, please!"'),('l07','Hat popped. Bigger than the fountain!'),('l08','Feet next. "Shoes!" you whispered.'),('l09','Shoes stomped. Crowds scattered everywhere.'),('l10','Bazaar now. Nose first. Something fishy...'),('l11','"Fish!" you shouted. Terrible idea.'),('l12','Belly rumbling? "Cake!" you begged.'),('l13','Cake towered over the fruit stall.'),('l14','Schoolyard. Hands full. "Book!" you cried.'),('l15','Book opened like a giant door.'),('l16','Ears ringing? Neighbour called, "Balloon!"'),('l17','Balloon lifted you over every roof.'),('l18','Below, everyone wanted something giant.'),('l19','Can one boy carry a whole street?'),('l20','Hat for the tall man.'),('l21','Shoes for the dancer.'),('l22','Fish for the hungry seller.'),('l23','Cake for Zara, obviously.'),('l24','Book for the teacher.'),('l25','One small balloon stayed yours.'),('l26','Zara smiled. "Home," she whispered.'),('l27','Door grew. Everybody ducked.')]
PLANTS={'list':('l04','l25'),'birthday':('l04','l23'),'balloon':('l16','l25')}
NIYAM=dict(shot=(.9,2.6),jumla=9,raftar=(135,235),sfx_min=40,sfx_shuru=4)
P=math.pi
def hat():
 T=Thing();T.cyl(0,0,0,.34,.035,'#e5383b',n=28);T.lathe(0,0,.02,[(.21,0),(.20,.16),(.13,.30),(0,.34)],'#e5383b',n=28);T.cyl(0,0,.05,.215,.05,'#ffd23a',n=28);T.ball(0,0,.37,.055,'#ffffff',sub=2);return T
def shoes():
 T=Thing()
 for x in(-.16,.16):
  T.box(x,0,0,.24,.52,.09,'#ffffff',bevel=.03);T.ball(x,-.05,.10,.16,'#2f7dc0',sub=3,sq=(.75,1.55,.62));T.box(x,.20,.10,.22,.10,.16,'#2f7dc0',bevel=.04);T.box(x,-.24,.05,.23,.06,.05,'#e5383b',bevel=.02)
 return T
def fish():
 T=Thing();T.ball(0,0,0,.30,'#7fd4e8',sub=3,sq=(1.7,.42,.62));T.add([(.42,0,0),(.72,0,.24),(.72,0,-.24)],[(0,1,2),(0,2,1)],'#2f9db8');T.ball(-.34,-.10,.07,.045,'#1c1c2e',sub=2);T.ball(-.05,0,.20,.16,'#2f9db8',sub=2,sq=(1.2,.25,.7));return T
def cake():
 T=Thing();T.cyl(0,0,0,.26,.04,'#ffffff',n=28);T.cyl(0,0,.04,.21,.17,'#ff8fab',n=28,bevel=.02);T.cyl(0,0,.21,.215,.05,'#ffffff',n=28,bevel=.015)
 for i in range(5):
  a=i*1.257;T.cyl(.11*math.cos(a),.11*math.sin(a),.26,.012,.11,'#2f7dc0',n=8);T.ball(.11*math.cos(a),.11*math.sin(a),.39,.023,'#ffc21a',sub=2,em=1.6)
 return T
def book():
 T=Thing();T.box(0,0,0,.52,.07,.68,'#7a4bd0',bevel=.02);T.box(0,.045,.015,.46,.02,.60,'#fff6e0',bevel=.01);T.box(0,-.045,.10,.30,.012,.10,'#ffd23a',bevel=.005);T.box(0,-.045,-.12,.34,.012,.05,'#ffffff',bevel=.005);return T
def balloon():
 T=Thing();T.ball(0,0,.42,.30,'#e5383b',sub=3,sq=(.92,.92,1.12));T.cyl(0,0,.02,.035,.07,'#b03a3a',n=10);T.tube([(0,0,.02),(.05,0,-.35),(-.04,0,-.72),(0,0,-1.05)],.008,'#5a4232',6);T.ball(-.10,-.24,.58,.07,'#ffffff',sub=2,sq=(1,.35,1.4));return T
def paper():
 T=Thing();T.box(0,0,0,.34,.015,.46,'#fff6e0',bevel=.008)
 for i,c in enumerate(('#e5383b','#2f7dc0','#2fbf71','#ff8a2a','#7a4bd0')):T.box(-.05,-.02,.12-i*.06,.20,.006,.028,c,bevel=0)
 return T
def clockp():
 T=Thing();T.cyl(0,0,0,.30,.06,'#e5383b',axis='y',n=32);T.cyl(0,-.035,0,.255,.02,'#ffffff',axis='y',n=32);T.box(0,-.05,.07,.025,.012,.17,'#2a2340',bevel=0);T.box(.07,-.05,0,.17,.012,.025,'#2a2340',bevel=0);T.ball(0,-.055,0,.03,'#e5383b',sub=2);return T
def doorp():
 T=Thing();T.box(0,0,0,1.05,.14,2.15,'#7a3f1c',bevel=.03);T.box(0,-.085,.10,.82,.03,1.85,'#2f9e8f',bevel=.02);T.box(0,-.105,.55,.55,.02,.65,'#bfeaff',bevel=.015);T.ball(.34,-.13,0,.055,'#ffd23a',sub=2);return T
CUTS=[1.70,3.04,4.30,5.61,6.80,8.06,9.50,10.95,11.60,13.40,14.40,15.47,16.35,17.51,18.10,19.70,20.90,22.20,22.90,24.68,25.80,27.00,27.85,29.22,30.20,31.20,32.40,33.64,34.60,35.60,36.70,37.92,39.00,40.10,41.00,42.61,43.95,44.73,46.29,47.53,49.06,50.68,52.11,53.20,54.23,55.40,56.50,57.80,59.60]
class Kahani(Film):
 cuts=[(f's{i+1:02d}',e) for i,e in enumerate(CUTS)];END=59.6
 def people(s):
  s.hat,s.shoes,s.fish,s.cake,s.book,s.balloon,s.paper,s.clock,s.door=hat(),shoes(),fish(),cake(),book(),balloon(),paper(),clockp(),doorp()
  return dict(
   pip=Toon('pip',size=.92,hair='spiky',hair_col='#0f7a7a',top='jacket',top_col='#ff8a2a',inner='#ffffff',trim='#ffd23a',bottom='jeans',bottom_col='#7a4bd0',shoe_col='#ffffff',acc=('basta',),badge=True),
   zara=Toon('zara',size=.84,hair='ponytail',hair_col='#5a2a6a',top='frock',top_col='#ff5f9e',trim='#ffffff',bottom='skirt',bottom_col='#ffd23a',lash=True,acc=('ribbon',)),
   seller=Toon('seller',size=1.0,wide=1.12,hair='side',hair_col='#2a1a3e',top='shirt',top_col='#2fbf71',bottom='suit',bottom_col='#33405e',mooch='chhoti',acc=('apron',)),
   tall=Toon('tall',size=1.10,hair='fade',hair_col='#14141f',top='suit',top_col='#33405e',inner='#ffffff',bottom='suit',bottom_col='#2a2f45'),
   dancer=Toon('dancer',size=.96,hair='juda',hair_col='#7a3f1c',top='kurti',top_col='#e5383b',bottom='salwar',bottom_col='#ffd23a',lash=True,acc=('choodi',)),
   fishman=Toon('fishman',size=1.02,wide=1.15,hair='ganja',hair_col='#c9c4d6',age='boodha',top='kurta',top_col='#7fe0ff',bottom='pyjama',bottom_col='#ffffff',mooch='badi',mooch_col='#c9c4d6',hat='topi',hat_col='#ffffff'),
   teacher=Toon('teacher',size=1.0,hair='bob',hair_col='#3a2a1c',top='sweater',top_col='#7a4bd0',bottom='skirt',bottom_col='#33405e',glasses='#2a2340',lash=True),
   neighbour=Toon('neighbour',size=1.04,wide=1.1,hair='curly',hair_col='#8d86a0',age='boodha',top='shirt',top_col='#ffb52e',bottom='jeans',bottom_col='#5b5470',beard='chhoti'),
   kid1=Toon('kid1',size=.78,hair='bowl',hair_col='#1c1c2e',top='jersey',top_col='#2f7dc0',trim='#ffffff',bottom='shorts',bottom_col='#e5383b'),
   kid2=Toon('kid2',size=.80,hair='choti',hair_col='#7a3f1c',top='tshirt',top_col='#2fbf71',bottom='skirt',bottom_col='#7a4bd0',lash=True),
   c1=Toon('c1',size=.94,hair='bob',hair_col='#b03a5b',top='sweater',top_col='#ffd23a',bottom='jeans',bottom_col='#33405e',lash=True),
   c2=Toon('c2',size=1.05,wide=1.18,hair='fade',hair_col='#14141f',top='coat',top_col='#2f9e8f',inner='#f6ead2',bottom='jeans',bottom_col='#3a3d52'),
   c3=Toon('c3',size=.88,hair='ponytail',hair_col='#3a1c5e',top='hoodie',top_col='#7fe0ff',bottom='jeans',bottom_col='#2c3a86',acc=('basta',)),
   grandma=Toon('grandma',size=.92,hair='juda',hair_col='#c9c4d6',age='boodha',top='saree',top_col='#2f9e8f',inner='#ffd23a',trim='#ffd23a',lash=True,acc=('bindi','choodi','glasses') if False else ('bindi','choodi'),glasses='#8a86a0'))
 def go(s,t,T,W,H,place,e0,e1,l0,l1,fov,actors,props=(),light='din',main=None,roll=0.,focus=None):
  k=E3(t/T);return s.scene(place,(lerp(e0,e1,k),lerp(l0,l1,k),fov,roll),light,actors,props=list(props),W=W,H=H,main=main,focus=focus,ap=.003 if focus else 0)
 def grow(s,t,T,a,b):return a+(b-a)*out(min(1,t/(T*.6)),3)
 # mall hook + rule
 def s01(s,t,T,W,H): # HEAD+HAT close crash zoom
  A=[('pip',{**chaunk(t),'head':(.15,.1,0)},face('hairan',sweat=.3), (0,0),P-.2)]
  im=s.go(t,T,W,H,'mall',(0,-3.4,1.55),(0,-1.55,1.5),(0,0,1.42),(0,0,1.45),42,A,[s.hat.at((0,0,1.62),k=3.6)],'ghar_din',main='pip',focus=1.8)
  return FX.zoomblur(im,W*.5,H*.42,.10*out(t/.4,4)*(1-t/T))
 def s02(s,t,T,W,H):
  A=[('pip',dar(t),face('dara'),(0,-.4),P-.25),('c1',chaunk(t),face('hairan'),(-3.2,-.8),P+.45),('c2',kamar(t),face('gussa'),(3.4,-.6),P-.45),('c3',haath_hilao(t),face('hairan'),(2.2,3.9,3.5),P),('seller',ishara((-.3,.2,.7),'R',t),face('hairan'),(-1.8,2.6),P+.3)]
  return s.go(t,T,W,H,'mall',(-4.8,-7.2,2.6),(-3.6,-6.6,2.3),(.3,.8,1.1),(.3,.8,1.15),58,A,[s.hat.at((0,-.4,1.55),k=3.6)],'ghar_din',roll=.04)
 def s03(s,t,T,W,H):
  A=[('seller',bol(t),face('ghamand',mouth='talk',k=.5),(0,2.7),P),('pip',khada(t),face('soch'),(-.9,.2),P-.5),('c1',chal(t*.8),face('normal'),(-4.5+.7*t,-1.2),P/2+P),('c2',baitha(t,.36),face('bore'),(-5,1.2),P+.3)]
  return s.go(t,T,W,H,'mall',(-5.5,-6.8,2.2),(-4.2,-6.2,2.0),(-.2,1.2,1.1),(-.1,1.2,1.1),56,A,[],'ghar_din')
 def s04(s,t,T,W,H): # over seller shoulder
  A=[('seller',ishara((.2,.3,.5),'R',t),face('normal'),(1.25,-.9),.25),('pip',chaunk(t),face('hairan'),(-.55,.35),P-.3)]
  return s.go(t,T,W,H,'mall',(1.9,-3.4,1.65),(1.65,-3.05,1.6),(-.45,.35,1.25),(-.45,.35,1.28),46,A,[s.hat.at((1.55,2.9,1.35),k=1.1)],'ghar_din',focus=2.6)
 def s05(s,t,T,W,H): # hands counting ten
  A=[('pip',{**bol(t),'hL':dict(p=(-.24,.30,1.02),hand='open',dir=(-.3,.3,.5),z='top'),'hR':dict(p=(.24,.30,1.02),hand='open',dir=(.3,.3,.5),z='top')},face('hairan',look=(0,.55)),(0,0),P-.15)]
  return s.go(t,T,W,H,'mall',(.5,-2.85,1.35),(.25,-2.5,1.3),(0,0,1.12),(0,0,1.14),42,A,[],'ghar_din',focus=1.9)
 def s06(s,t,T,W,H):
  A=[('seller',{**haath_baandh(t),'head':(.45*math.sin(t*7),0,0)},face('bore',mouth='flat'),(0,2.7),P),('pip',sir_pakad(t),face('dukhi'),(-1.1,.3),P-.4),('grandma',baitha(t,.36),face('normal'),(3.6,-.8),P-.3)]
  return s.go(t,T,W,H,'mall',(3.6,-4.6,1.5),(2.9,-4.1,1.45),(-.3,1.2,1.05),(-.3,1.2,1.08),50,A,[],'ghar_din')
 def s07(s,t,T,W,H): # LIST insert
  A=[('pip',pakad((.05,.34,.95),t),face('soch',look=(0,.6)),(-.75,-.2),P-.3)]
  im=s.go(t,T,W,H,'mall',(-.15,-3.05,1.4),(.05,-2.7,1.36),(-.28,-.35,1.05),(-.25,-.35,1.07),42,A,[s.paper.at((-.18,-.58,.92),Rz(-.18)@Rx(-.25),.95)],'ghar_din',focus=1.8)
  return FX.sparkle(im,*s.px((-.22,-.66,1.05)),90,.6)
 def s08(s,t,T,W,H): # Zara plant padosi porch
  A=[('zara',haath_hilao(t),face('khush'),(-5,2.6),P+.2),('neighbour',baitha(t,.62),face('shant'),(-.95,.6),P/2+P),('c3',chal(t*.9),face('normal'),(3.5-.6*t,-1.4),P/2)]
  return s.go(t,T,W,H,'padosi',(-7.5,-5.8,2.0),(-6.2,-5.2,1.9),(-3.4,1.6,1.0),(-3.2,1.6,1.05),54,A,[],'shaam')
 def s09(s,t,T,W,H): # EYES extreme close
  A=[('pip',{**khada(t),'head':(0,.05,0)},face('hairan',eyes='wide',pupil=.75), (0,0),P-.1)]
  return s.go(t,T,W,H,'mall',(.25,-1.55,1.48),(.1,-1.25,1.46),(0,0,1.42),(0,0,1.43),40,A,[],'ghar_din',main='pip',focus=1.4)
 def s10(s,t,T,W,H): # CLOCK insert
  A=[('pip',ishara((.3,.2,.8),'R',t),face('dara'),(-1.15,-.2),P-.45)]
  return s.go(t,T,W,H,'mall',(.55,-2.5,1.65),(.35,-2.05,1.6),(-.15,.1,1.45),(-.12,.1,1.46),40,A,[s.clock.at((.15,.25,1.48),k=1.5)],'ghar_din',focus=2.2)
 def s11(s,t,T,W,H): # HEAD close crash
  A=[('pip',{**ishara((0,.2,1),'R',t),'head':(.1,.25,0)},face('khush',mouth='open',k=.6),(0,0),P-.2),('seller',khada(t,2),face('normal'),(1.7,2.7),P+.3)]
  im=s.go(t,T,W,H,'mall',(-.4,-3.2,1.55),(-.15,-1.6,1.5),(0,0,1.42),(0,0,1.44),42,A,[],'ghar_din',main='pip',focus=1.8)
  return FX.zoomblur(im,W*.5,H*.42,.12*out(t/.35,4)*(1-t/T))
 def s12(s,t,T,W,H): # hat pop on head
  k=s.grow(t,T,.7,3.4);A=[('pip',chaunk(t),face('hairan',sweat=.4),(0,-.2),P-.2),('seller',chaunk(t+1),face('hairan'),(1.9,2.7),P+.35)]
  im=s.go(t,T,W,H,'mall',(-2.6,-4.4,1.7),(-2.0,-3.9,1.65),(.2,.4,1.25),(.2,.4,1.3),50,A,[s.hat.at((0,-.2,1.58),k=k)],'ghar_din')
  return FX.pop(im,*s.px((0,-.35,1.9)),t-.18,380)
 def s13(s,t,T,W,H): # HAT low hero fountain
  A=[('pip',dar(t),face('dara'),(-2.6,.2),P-.3),('c1',chaunk(t),face('hairan'),(-4.2,-.9),P+.4),('c2',ishara((-.4,.2,.8),'L',t),face('hairan'),(1.8,-1.0),P-.4)]
  return s.go(t,T,W,H,'mall',(-1.2,-5.6,.42),(-.7,-5.0,.5),(-2.2,.4,1.55),(-2.1,.4,1.6),52,A,[s.hat.at((-2.6,.2,1.55),k=3.6)],'ghar_din',roll=-.05)
 def s14(s,t,T,W,H): # gallery crowd
  A=[('c3',haath_hilao(t),face('hairan'),(-2.4,3.9,3.5),P),('kid1',khushi(t),face('hasna'),(.2,3.9,3.5),P),('c1',ishara((-.3,.2,.6),'R',t),face('hairan'),(2.8,3.9,3.5),P),('pip',khada(t),face('dukhi'),(-.6,-.6),P-.2)]
  return s.go(t,T,W,H,'mall',(4.8,-6.4,3.4),(3.8,-5.8,3.2),(0,2.2,2.2),(0,2.2,2.25),56,A,[s.hat.at((-.6,-.6,1.55),k=3.2)],'ghar_din')
 def s15(s,t,T,W,H): # FEET low close
  A=[('pip',{**khada(t),'head':(0,-.5,0)},face('soch',look=(0,.8)),(0,0),P-.15)]
  return s.go(t,T,W,H,'mall',(.85,-2.7,.42),(.6,-2.35,.38),(0,-.05,.22),(0,-.05,.20),44,A,[],'ghar_din',focus=1.8)
 def s16(s,t,T,W,H): # SHOES pop
  k=s.grow(t,T,.8,3.0);A=[('pip',chaunk(t),face('hairan'),(0,0),P-.2),('dancer',naach(t),face('khush'),(3.2,-.7),P-.5)]
  im=s.go(t,T,W,H,'mall',(-2.5,-4.6,.8),(-2.05,-4.15,.75),(.25,0,.45),(.25,0,.48),50,A,[s.shoes.at((0,-.15,0),k=k)],'ghar_din')
  return FX.pop(im,*s.px((0,-.4,.35)),t-.2,340)
 def s17(s,t,T,W,H): # giant shoes tracking
  x=-2.6+1.7*t;A=[('pip',{**chal(t*1.15),'lean':.12},face('dara'),(x,-.5),P/2+P-.2),('c1',chaunk(t),face('hairan'),(2.6,-1.3),P-.4),('c2',dar(t),face('dara'),(-3.8,.8),P+.4)]
  return s.go(t,T,W,H,'mall',(x-2.8,-4.8,.55),(x-2.2,-4.4,.62),(x,-.3,.45),(x,-.3,.5),52,A,[s.shoes.at((x,-.62,0),Rz(-P/2),3.0)],'ghar_din',roll=.05)
 def s18(s,t,T,W,H): # crowd scatter whip end
  A=[('pip',bhaag(t*1.6),face('dara',sweat=.5),(-1.2+1.1*t,-.6),P/2+P),('c1',bhaag(t*1.8),face('dara'),(1.8+1.3*t,-1.4),P/2+P),('c3',bhaag(t*1.5),face('hairan'),(-3.6+1.2*t,.6),P/2+P),('grandma',baitha(t,.36),face('hairan'),(4.4,-.4),P-.4)]
  im=s.go(t,T,W,H,'mall',(5.2,-6.8,2.4),(3.6,-6.2,2.2),(.2,.2,.9),(.4,.2,.95),58,A,[s.shoes.at((-1.2+1.1*t,-.72,0),Rz(-P/2),2.8)],'ghar_din')
  return FX.whip(im,max(0,(t-T+.25)/.25),.25) if t>T-.25 else im
 # bazaar
 def s19(s,t,T,W,H):
  A=[('fishman',bol(t),face('khush'),(0,3.5),P),('pip',chal(t),face('normal'),(-2.8+.8*t,-.6),P/2+P-.2),('c2',chal(t*.8),face('normal'),(3.8-.6*t,-1.2),P/2),('c1',baitha(t,.36),face('shant'),(-4.6,-.4),P+.3)]
  im=s.go(t,T,W,H,'bazaar',(-6.4,-6.6,2.3),(-5.2,-6.0,2.1),(-.5,1.4,1.05),(-.3,1.4,1.1),58,A,[],'din')
  return FX.whip(im,max(0,1-t/.25),-.25) if t<.25 else im
 def s20(s,t,T,W,H): # NOSE profile close sniff
  A=[('pip',{**khada(t),'head':(0,-.05,0),'hR':dict(p=(.30,.28,1.30),hand='point',dir=(.6,.2,.1),z='top')},face('soch',eyes='half',look=(.9,.1)),(0,.2),P/2+P),('fishman',khada(t,2),face('normal'),(1.9,3.5),P+.3)]
  return s.go(t,T,W,H,'bazaar',(.35,-2.0,1.48),(.2,-1.7,1.46),(.1,.2,1.4),(.1,.2,1.41),40,A,[],'din',main='pip',focus=1.6)
 def s21(s,t,T,W,H): # FISH pop insert
  k=s.grow(t,T,.7,3.2);A=[('fishman',chaunk(t),face('hairan'),(.9,3.5),P+.25),('pip',chaunk(t+1),face('hairan'),(-1.7,.1),P-.4)]
  im=s.go(t,T,W,H,'bazaar',(-.7,-3.4,1.35),(-.4,-2.95,1.32),(.1,1.6,1.15),(.1,1.6,1.18),46,A,[s.fish.at((0,1.75,1.05),Rz(.25),k)],'din',focus=3.2)
  return FX.pop(im,*s.px((0,1.4,1.25)),t-.18,400)
 def s22(s,t,T,W,H):
  A=[('fishman',sir_pakad(t),face('dukhi'),(1.3,3.5),P+.3),('pip',dar(t),face('dara'),(-1.9,-.3),P-.35),('c3',ishara((.4,.2,.7),'R',t),face('hairan'),(-3.9,-1.1),P+.45)]
  return s.go(t,T,W,H,'bazaar',(4.6,-5.8,2.0),(3.8,-5.3,1.9),(-.3,1.5,1.1),(-.3,1.5,1.12),54,A,[s.fish.at((0,1.75,1.05),Rz(.25),3.2)],'din',roll=-.04)
 def s23(s,t,T,W,H): # BELLY torso close pat
  A=[('pip',{**khada(t),'head':(0,-.35,0),'hR':dict(p=(.02,.34,.80+.035*math.sin(t*10)),hand='flat',dir=(0,.4,-.3),z='top')},face('dukhi',look=(0,.7)),(0,0),P-.12)]
  return s.go(t,T,W,H,'bazaar',(.45,-3.15,1.12),(.25,-2.85,1.09),(0,0,1.0),(0,0,1.02),42,A,[],'din',focus=1.7)
 def s24(s,t,T,W,H): # CAKE pop fruit stall
  k=s.grow(t,T,.7,3.4);A=[('pip',chaunk(t),face('hairan'),(-2.2,-.2),P-.4),('c1',chaunk(t+1),face('hairan'),(-4.9,3.5),P+.3)]
  im=s.go(t,T,W,H,'bazaar',(-5.6,-4.8,1.7),(-4.9,-4.3,1.65),(-3.2,1.8,1.2),(-3.2,1.8,1.25),50,A,[s.cake.at((-3.6,1.9,.75),k=k)],'din')
  return FX.pop(im,*s.px((-3.6,1.6,1.6)),t-.18,380)
 def s25(s,t,T,W,H): # CAKE tower low
  A=[('pip',dar(t),face('dara'),(-1.7,-.8),P-.35),('fishman',ishara((-.5,.2,.8),'L',t),face('hairan'),(1.2,3.5),P+.35),('c2',khada(t,3),face('hairan'),(3.9,-1.0),P-.4)]
  return s.go(t,T,W,H,'bazaar',(-2.9,-5.4,.45),(-2.3,-4.9,.55),(-2.9,1.2,1.7),(-2.9,1.2,1.78),52,A,[s.cake.at((-3.6,1.9,.75),k=3.4)],'din',roll=.05)
 def s26(s,t,T,W,H):
  A=[('c1',haath_hilao(t),face('hairan'),(-5.4,-1.2),P+.4),('c2',kamar(t),face('gussa'),(4.6,-1.3),P-.45),('grandma',baitha(t,.36),face('normal'),(6.2,.4),P-.35),('pip',sir_pakad(t),face('dukhi'),(-.8,-.5),P-.2),('fishman',khada(t),face('soch'),(0,3.5),P)]
  return s.go(t,T,W,H,'bazaar',(0,-8.6,3.2),(.8,-7.9,3.0),(0,1.4,1.05),(0,1.4,1.1),60,A,[s.fish.at((0,1.75,1.05),Rz(.25),3.0),s.cake.at((-3.6,1.9,.75),k=3.1)],'din')
 # schoolyard
 def s27(s,t,T,W,H): # HANDS close
  A=[('pip',{**khada(t),'head':(0,-.3,0),'hL':dict(p=(-.22,.32,.98),hand='open',dir=(-.3,.3,.4),z='top'),'hR':dict(p=(.22,.32,.98),hand='open',dir=(.3,.3,.4),z='top')},face('dara',look=(0,.6)),(0,-.2),P-.15),('teacher',khada(t,2),face('normal'),(2.6,2.2),P+.3),('kid1',baitha(t,.36),face('normal'),(-4.2,3.9),P+.25)]
  return s.go(t,T,W,H,'schoolyard',(.55,-2.95,1.3),(.3,-2.6,1.26),(0,-.2,1.08),(0,-.2,1.10),42,A,[s.paper.at((.48,-.55,.78),Rz(.3)@Rx(-.3),.7)],'din',focus=1.9)
 def s28(s,t,T,W,H): # BOOK pop
  k=s.grow(t,T,.7,3.6);A=[('pip',chaunk(t),face('hairan'),(-1.5,-.4),P-.4),('teacher',chaunk(t+1),face('hairan'),(1.8,2.2),P+.3),('kid2',baitha(t,.36),face('hairan'),(3.6,3.9),P-.25)]
  im=s.go(t,T,W,H,'schoolyard',(-.6,-4.6,1.6),(-.2,-4.1,1.55),(.3,.8,1.15),(.3,.8,1.2),50,A,[s.book.at((.25,.55,.95),Rz(-.2),k)],'din')
  return FX.pop(im,*s.px((.25,.2,1.3)),t-.18,400)
 def s29(s,t,T,W,H): # BOOK as giant door, teacher behind
  A=[('teacher',haath_hilao(t),face('hairan'),(.25,1.65),P),('pip',dar(t),face('dara'),(-2.0,-.7),P-.4)]
  return s.go(t,T,W,H,'schoolyard',(2.7,-4.7,.75),(2.2,-4.25,.85),(.25,.9,1.35),(.25,.9,1.4),56,A,[s.book.at((.25,.55,.95),Rz(-.12),3.8)],'din',roll=-.04)
 def s30(s,t,T,W,H):
  A=[('kid1',khushi(t),face('hasna'),(-4.2,3.9),P+.25),('kid2',taali(t),face('khush'),(3.6,3.9),P-.25),('c3',chal(t*.9),face('normal'),(-3.4+.7*t,-1.6),P/2+P),('pip',khada(t),face('dukhi'),(-1.3,-.5),P-.3)]
  return s.go(t,T,W,H,'schoolyard',(5.4,-6.2,2.5),(4.5,-5.7,2.35),(0,1.2,1.05),(0,1.2,1.1),56,A,[s.book.at((.25,.55,.95),Rz(-.12),3.5)],'din')
 # padosi ears balloon flying
 def s31(s,t,T,W,H): # EARS side close
  A=[('pip',{**khada(t),'head':(0,.05,0),'hR':dict(p=(.30,.22,1.36),hand='flat',dir=(.6,.2,.1),z='top')},face('hairan',eyes='wide',look=(.9,0)),(0,-.2),P/2+P),('neighbour',ishara((-.4,.2,.6),'L',t),face('khush'),(2.6,1.8),P-.5)]
  return s.go(t,T,W,H,'padosi',(.45,-2.1,1.5),(.3,-1.8,1.48),(.05,-.2,1.4),(.05,-.2,1.41),40,A,[],'shaam',main='pip',focus=1.7)
 def s32(s,t,T,W,H): # BALLOON pop
  k=s.grow(t,T,.6,3.2);A=[('neighbour',bol(t),face('khush',mouth='talk',k=.5),(2.6,1.8),P-.5),('pip',chaunk(t),face('hairan'),(.2,-.3),P-.3),('zara',haath_hilao(t),face('khush'),(-5,2.6),P+.2)]
  im=s.go(t,T,W,H,'padosi',(-2.8,-5.2,1.8),(-2.2,-4.7,1.75),(.7,.6,1.35),(.7,.6,1.42),52,A,[s.balloon.at((.55,-.35,1.15),k=k)],'shaam')
  return FX.pop(im,*s.px((.55,-.6,2.0)),t-.18,380)
 def s33(s,t,T,W,H): # lift tracking up
  z=.4+2.6*out(t/T);A=[('pip',{**udo(t),'air':1,'hR':dict(p=(.28,.12,1.42),hand='hold',dir=(.3,.1,.7),z='top')},face('dara',sweat=.4),(0,-.3,z),P-.25),('neighbour',ishara((-.3,.2,.9),'L',t),face('hairan'),(2.6,1.8),P-.5),('zara',chaunk(t),face('hairan'),(-5,2.6),P+.2)]
  return s.go(t,T,W,H,'padosi',(-3.4,-5.6,1.4),(-2.8,-5.1,2.6),(.2,.2,1.6+z*.55),(.2,.2,1.7+z*.55),64,A,[s.balloon.at((.35,-.35,1.35+z),k=3.0)],'shaam',roll=.06)
 def s34(s,t,T,W,H): # flying high
  A=[('pip',{**udo(t+1),'air':1,'hR':dict(p=(.28,.12,1.42),hand='hold',dir=(.3,.1,.7),z='top')},face('hairan'),(-1.5+1.2*t,-.5,7.6),P-.3)]
  return s.go(t,T,W,H,'padosi',(-6.5,-8.5,9.5),(-5.2,-7.8,9.2),(-.8,1.5,6.8),(-.5,1.5,6.9),58,A,[s.balloon.at((-.9+1.2*t,-.55,8.7),k=3.0)],'shaam')
 def s35(s,t,T,W,H): # below crowd high angle
  A=[('neighbour',ishara((0,.2,1),'R',t),face('hairan'),(2.6,1.8),P-.4),('zara',haath_hilao(t),face('khush'),(-5,2.6),P+.2),('c1',chaunk(t),face('hairan'),(-2.8,-1.5),P+.4),('c2',kamar(t),face('gussa'),(4.4,-1.4),P-.45),('grandma',baitha(t,.62),face('normal'),(-.95,.6),P/2+P)]
  return s.go(t,T,W,H,'padosi',(0,-4.2,7.8),(.7,-3.8,7.4),(0,1.2,.8),(0,1.2,.85),58,A,[],'shaam')
 def s36(s,t,T,W,H): # descend to giant things
  z=2.2-1.7*out(t/T);A=[('pip',{**udo(t),'air':1},face('soch'),(0,-.6,z),P-.25),('neighbour',khada(t),face('normal'),(3.4,1.6),P-.45),('zara',khada(t,2),face('khush'),(-4.2,1.8),P+.3)]
  return s.go(t,T,W,H,'padosi',(-5.8,-7.0,3.4),(-4.9,-6.4,3.1),(.2,.6,1.5),(.2,.6,1.45),56,A,[s.balloon.at((.35,-.65,1.3+z),k=2.7),s.hat.at((-2.6,-.4,0),k=2.8),s.cake.at((2.2,-.5,0),k=2.6),s.book.at((-.4,1.6,.7),Rz(.3),2.8)],'shaam')
 def s37(s,t,T,W,H): # crisis wide
  A=[('pip',sir_pakad(t),face('dukhi'),(0,-.9),P-.2),('c1',chaunk(t),face('hairan'),(-4.4,-1.6),P+.4),('c2',kamar(t),face('gussa'),(4.6,-1.5),P-.45),('neighbour',baitha(t,.62),face('soch'),(-.95,.6),P/2+P),('zara',khada(t),face('dukhi'),(-5,2.6),P+.2)]
  return s.go(t,T,W,H,'padosi',(0,-9.2,3.6),(.9,-8.5,3.4),(0,.7,1.1),(0,.7,1.15),60,A,[s.hat.at((-2.7,-.5,0),k=3.0),s.shoes.at((2.7,-1.0,0),k=2.6),s.cake.at((1.4,.9,0),k=2.5),s.book.at((-1.5,1.5,.7),Rz(.25),2.7),s.balloon.at((.5,-1.0,1.2),k=2.2)],'shaam',roll=.03)
 def s38(s,t,T,W,H):
  A=[('pip',{**soch(t),'head':(.2,-.15,0)},face('soch',blink=blink(t)),(0,-.4),P-.2)]
  return s.go(t,T,W,H,'padosi',(-.5,-3.0,1.5),(-.25,-2.45,1.47),(0,-.4,1.32),(0,-.4,1.34),44,A,[s.balloon.at((.75,-.7,.9),k=1.4)],'shaam',main='pip',focus=2.2)
 # give-away montage exact objects
 def s39(s,t,T,W,H): # HAT tall man mall
  A=[('tall',khushi(t),face('hasna'),(0,.2),P-.2),('pip',uthao(.7,t),face('khush'),(-1.7,-.5),P-.45),('c3',taali(t),face('khush'),(2.8,3.9,3.5),P)]
  im=s.go(t,T,W,H,'mall',(-2.8,-5.2,1.9),(-2.2,-4.7,1.85),(-.2,.5,1.45),(-.2,.5,1.5),52,A,[s.hat.at((0,.2,1.78),k=2.9)],'ghar_din')
  return FX.sparkle(im,*s.px((0,-.1,2.5)),130,.7)
 def s40(s,t,T,W,H): # SHOES dancer low
  A=[('dancer',naach(t),face('hasna'),(.4,-.4),P-.35),('pip',taali(t),face('khush'),(-2.2,-.8),P-.4)]
  return s.go(t,T,W,H,'mall',(-1.4,-4.4,.5),(-.9,-4.0,.58),(.2,-.2,.5),(.25,-.2,.55),50,A,[s.shoes.at((.4,-.55,0),k=2.7)],'ghar_din',roll=-.05)
 def s41(s,t,T,W,H): # FISH seller bazaar
  A=[('fishman',khushi(t),face('hasna'),(1.2,3.5),P+.25),('pip',uthao(.6,t),face('khush'),(-2.0,-.3),P-.4)]
  im=s.go(t,T,W,H,'bazaar',(-3.4,-4.9,1.6),(-2.8,-4.4,1.55),(-.3,1.6,1.2),(-.3,1.6,1.25),52,A,[s.fish.at((-.1,1.75,1.05),Rz(.2),3.0)],'din')
  return FX.sparkle(im,*s.px((-.1,1.4,1.4)),120,.65)
 def s42(s,t,T,W,H): # CAKE Zara padosi
  A=[('zara',khushi(t),face('hasna'),(-.9,.2),P+.25),('pip',uthao(.65,t),face('pyaar'),(1.15,-.5),P-.45),('neighbour',taali(t),face('khush'),(3.2,1.7),P-.5)]
  im=s.go(t,T,W,H,'padosi',(-3.2,-5.0,1.7),(-2.6,-4.5,1.65),(-.1,.7,1.15),(-.1,.7,1.2),52,A,[s.cake.at((.05,.15,.55),k=2.7)],'shaam')
  return FX.sparkle(im,*s.px((.05,-.15,1.6)),140,.7)
 def s43(s,t,T,W,H): # BOOK teacher schoolyard
  A=[('teacher',khushi(t),face('hasna'),(1.1,1.4),P+.25),('pip',uthao(.6,t),face('khush'),(-1.8,-.5),P-.4),('kid1',taali(t),face('khush'),(-4.2,3.9),P+.25),('kid2',khushi(t),face('hasna'),(3.6,3.9),P-.25)]
  return s.go(t,T,W,H,'schoolyard',(-3.6,-5.2,1.8),(-3.0,-4.7,1.75),(-.2,1.0,1.2),(-.2,1.0,1.25),54,A,[s.book.at((-.25,.55,.85),Rz(-.18),3.2)],'din')
 def s44(s,t,T,W,H): # small BALLOON hand close
  A=[('pip',{**khada(t),'hR':dict(p=(.30,.24,1.05),hand='hold',dir=(.3,.2,.4),z='top')},face('pyaar',look=(.5,-.3)),(-.55,-.3),P-.3),('zara',khada(t,2),face('khush'),(.95,.15),P+.35)]
  return s.go(t,T,W,H,'padosi',(-.1,-3.4,1.5),(.1,-3.0,1.47),(.05,-.2,1.22),(.08,-.2,1.24),46,A,[s.balloon.at((.30,-.55,.95),k=.55)],'shaam',focus=2.1)
 def s45(s,t,T,W,H):
  A=[('pip',haath_hilao(t),face('khush'),(-.8,-.4),P-.3),('zara',khushi(t),face('hasna'),(.75,.1),P+.3),('neighbour',baitha(t,.62),face('shant'),(-.95,1.7),P/2+P)]
  return s.go(t,T,W,H,'padosi',(-3.8,-5.6,2.0),(-3.1,-5.1,1.9),(-.1,.8,1.05),(-.1,.8,1.1),54,A,[s.balloon.at((-.35,-.7,1.0),k=.85)],'shaam')
 def s46(s,t,T,W,H): # Zara close
  A=[('zara',{**bol(t),'head':(.15,0,.08)},face('pyaar',mouth='talk',k=.45),(0,.1),P+.2),('pip',khada(t),face('khush'),(-1.35,-.5),P-.45)]
  return s.go(t,T,W,H,'padosi',(.75,-2.15,1.32),(.55,-1.85,1.3),(0,.1,1.22),(0,.1,1.23),44,A,[],'shaam',main='zara',focus=2.0)
 def s47(s,t,T,W,H):
  A=[('pip',khada(t),face('khush',blink=blink(t)),(-.8,-.4),P-.3),('zara',ishara((.5,.3,.5),'R',t),face('khush'),(.75,.1),P+.35)]
  return s.go(t,T,W,H,'padosi',(-3.4,-5.4,1.9),(-2.8,-4.9,1.85),(-.1,.9,1.1),(-.1,.9,1.12),54,A,[s.balloon.at((-.35,-.7,1.0),k=.85)],'shaam')
 def s48(s,t,T,W,H): # DOOR giant pop
  k=s.grow(t,T,.8,2.6);A=[('pip',chaunk(t),face('hairan'),(-2.3,-.7),P-.4),('zara',chaunk(t+1),face('hairan'),(-1.2,-.2),P+.25)]
  im=s.go(t,T,W,H,'padosi',(-4.2,-6.2,1.9),(-3.6,-5.7,1.85),(-.6,1.2,1.45),(-.6,1.2,1.55),54,A,[s.door.at((1.15,1.55,0),k=k)],'shaam')
  return FX.pop(im,*s.px((1.15,1.2,2.2)),t-.18,420)
 def s49(s,t,T,W,H): # everybody duck wide
  A=[('pip',dar(t),face('dara'),(-2.3,-.9),P-.35),('zara',dar(t+1),face('dara'),(-1.1,-.5),P+.25),('neighbour',dar(t+2),face('hairan'),(3.4,.8),P-.5),('c1',chaunk(t),face('hairan'),(-4.6,-1.6),P+.4),('grandma',baitha(t,.62),face('hairan'),(-.95,.6),P/2+P)]
  return s.go(t,T,W,H,'padosi',(0,-9.4,3.8),(.8,-8.7,3.6),(0,.9,1.3),(0,.9,1.35),60,A,[s.door.at((1.15,1.55,0),k=2.6),s.balloon.at((-.7,-1.1,1.0),k=.8)],'shaam',roll=.04)
MUSIC=dict(raag='khamaj',sa=50,tempo=118,seed=NAAM,motif=[(0,.5),(2,.5),(4,1),(5,.5),(4,.5),(2,1),(0,1)])
MIX=dict(sangeet=-15,asar=-16,fade_in=2.5,fade_out=3)
def music(M):
 M.bed('masti',0,13,.45,.65);M.bed('samjhao',13,22,.5,.65);M.bed('masti',22,31,.5,.7);M.bed('jeet',31,40,.45,.7);M.bed('rahasya',40,44.7,.5,.75);M.bed('jeet',44.7,54,.55,.8);M.bed('pyaar',54,59.6,.5,.35)
 for t in(14.4,18.6,24.9,28.2,32.6,37.1,56.7):M.hit(t,.5)
def sound(A):
 A.amb('crowd-1',0,22,.045,0,200,2400);A.amb('bird-1',22,35,.04,.3);A.amb('wind-1',35,45,.05,0,80,900);A.amb('crickets-1',45,59.6,.025,-.3)
 for t in(14.4,18.6,24.9,28.2,32.6,37.1,56.7):A('pop-1',t,.55,0,.55)
 A.whoosh(21.95,.5,300,1800,.7,.3);A('gasp-1',16.6,.28,-.3);A('gasp-2',25.9,.26,.3)
 A.steps([19.9,20.35,20.8],'pakka',.35,0,.7);A('impactSoft_medium_001',20.35,.3);A('impactSoft_medium_002',20.8,.3)
 A('chime-1',10.95,.16);A('clock_tick',12.2,.2);A.slide(33.0,.5,500,1400,.06)
 A.whoosh(37.9,1.6,250,1600,.75,.3);A('ding-1',44.8,.16);A('ding-1',49.2,.16);A('boom-hit-soft',56.7,.4)
