"""MALL: bright shopping mall, two floors, 16 m wide. People on the ground floor y -2..3 (z=0). Shops behind at y=5.2: toys (x=-5.4), HAT shop (x=0), shoes (x=5.4).
Hat stands at (-1.5,2.9) and (1.5,2.9). Gallery with glass rail at z=3.5, y=3.9. Escalator right (x 5.2..7.6, going up to +y). Fountain at (-5,1.2). Camera from y=-5 toward +y, z<5."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(1.,.99,1.);SPP=36
HC=('#e5383b','#2f7dc0','#ffc21a','#2f9e8f','#e0407f','#7a4bb0','#ff8a2a')
def hatobj(K,x,y,z,c,k=1.,kind=0):
    if kind%3==0:K.lathe(x,y,z,[(.17*k,0),(.165*k,.07*k),(.10*k,.15*k),(0,.17*k)],c,n=20);K.box(x,y-.17*k,z,.22*k,.17*k,.025*k,c,bevel=.01)
    elif kind%3==1:K.cyl(x,y,z,.25*k,.022*k,c,n=24);K.lathe(x,y,z,[(.15*k,0),(.14*k,.14*k),(.08*k,.18*k),(0,.17*k)],c,n=20);K.cyl(x,y,z+.03*k,.153*k,.035*k,'#ffffff',n=20)
    else:K.lathe(x,y,z,[(.17*k,0),(.17*k,.06*k),(.12*k,.16*k),(0,.20*k)],c,n=20);K.cyl(x,y,z,.18*k,.06*k,'#ffffff',n=20,bevel=.01);K.ball(x,y,z+.22*k,.05*k,'#ffffff',sub=2)
def stand(K,x,y):
    K.cyl(x,y,0,.34,.05,'#8d98ad',n=24,bevel=.02);K.cyl(x,y,0,.035,1.95,'#8d98ad',n=12);n=0
    for z,r,m in((.55,.42,6),(1.05,.36,5),(1.50,.28,4)):
        for i in range(m):a=i/m*6.283+z;X,Y=x+math.cos(a)*r,y+math.sin(a)*r;K.tube([(x,y,z),(X,Y,z+.03)],.012,'#8d98ad',5);hatobj(K,X,Y,z+.04,HC[n%7],.95,n);n+=1
    hatobj(K,x,y,1.93,'#e5383b',1.25,1)
def shop(K,x,y,z,w,h,col,kind,seed):
    O=On(K,(x,y,z),0);B=O.box;r=random.Random(seed);B(0,2.2,0,w,.1,h,'#fff3dc','plaster',0);[B(q*w/2,1.1,0,.10,2.2,h,'#fbe6c8','plaster',0) for q in(-1,1)];B(0,1.1,h-.05,w,2.2,.08,'#ffffff',bevel=0);B(0,1.1,-.005,w,2.2,.02,'#e8c79a','wood',0)
    B(0,-.02,h-.62,w+.1,.18,.70,col,bevel=.04);[B(q*(w/2),-.02,0,.22,.24,h,col,bevel=.03) for q in(-1,1)];K.lamp((x,y+.7,z+h-.5),16,(1,.93,.82))
    for j in range(3):
        zz=.45+j*.62;B(0,2.0,zz,w-.4,.34,.05,'#c98a4a','wood',.01)
        for i in range(int((w-.6)/.42)):
            a=-w/2+.5+i*.42;c=HC[r.randrange(7)]
            if kind=='topi':hatobj(K,x+a,y+1.92,z+zz+.05,c,.85,r.randrange(3))
            elif kind=='khilone':(O.ball(a,1.95,zz+.19,.14,c,sub=3) if i%2 else O.box(a,1.95,zz+.05,.24,.22,.30,c,bevel=.03))
            elif kind=='joote':O.box(a,1.93,zz+.05,.16,.30,.08,c,bevel=.03);O.box(a,2.0,zz+.11,.15,.14,.10,c,bevel=.03)
            else:O.box(a,1.95,zz+.05,.26,.12,.44,c,'cloth',.03)
    if kind=='topi':                     # sign: a hat, no words
        K.cyl(x,y-.15,z+h-.42,.40,.06,'#ffffff',axis='y',n=30) if False else None;O.box(0,-.14,h-.46,.86,.05,.08,'#ffffff',bevel=.02);O.poly([(-.27,h-.39),(.27,h-.39),(.23,h-.13),(.10,h-.08),(-.10,h-.08),(-.23,h-.13)],.05,'#ffffff',y=-.12)
    elif kind=='khilone':O.ball(0,-.16,h-.28,.17,'#ffffff',sub=3,sq=(1,.4,1))
    elif kind=='joote':O.box(0,-.14,h-.42,.56,.05,.13,'#ffffff',bevel=.03);O.box(-.15,-.14,h-.32,.24,.05,.17,'#ffffff',bevel=.03)
def build():
    K=Kit();B=K.box;B(0,1,-.12,22,18,.12,'#f3ead8','flat',0);n=0
    for i in range(-9,9):
        for j in range(-6,8):
            if (i+j)%2==0:B(i*1.2+.6,j*1.2,-.004,1.18,1.18,.010,'#ffd9b8' if (i*j)%3 else '#bfe3e0','flat',0)
    shop(K,-5.4,5.2,0,4.6,3.1,'#ff8a2a','khilone',1);shop(K,0,5.2,0,5.4,3.1,'#e5383b','topi',2);shop(K,5.4,5.2,0,4.6,3.1,'#7a4bb0','joote',3)
    shop(K,-5.4,5.2,3.7,4.6,2.9,'#2f9e8f','kapra',4);shop(K,0,5.2,3.7,5.4,2.9,'#3f7de0','khilone',5);shop(K,5.4,5.2,3.7,4.6,2.9,'#e0407f','kapra',6)
    B(0,4.4,3.30,17,1.8,.30,'#fdf6ea',bevel=.04);B(0,3.48,3.24,17,.10,.42,'#ffc21a',bevel=.03);B(0,3.52,4.62,17,.07,.07,'#8d98ad',bevel=.02);[B(-8.2+i*.82,3.52,3.62,.05,.05,1.0,'#b9c4d6',bevel=.01) for i in range(21)]
    [(K.cyl(q,3.6,0,.26,7.,'#fdf6ea',n=22),K.cyl(q,3.6,0,.34,.35,'#2f9e8f',n=22,bevel=.04)) for q in(-8.1,-2.95,2.95,8.1)]
    for sg in(-1,1):B(sg*8.7,1,0,.3,15,7.4,'#ffe3c4','plaster',0);B(sg*8.5,1,3.25,.2,15,.4,'#ffc21a',bevel=.03);[B(sg*8.52,-4+i*2.6,.7,.06,1.5,2.0,('#7fd0c8','#ffb3c1','#ffe08a')[i%3],bevel=.03) for i in range(4)]
    B(0,7.6,0,18,.2,7.4,'#ffe3c4','plaster',0);[B(0,-5+i*2.1,7.35,17.5,.16,.22,'#ffffff',bevel=.02) for i in range(7)];[B(-8+i*3.2,1,7.4,.14,14,.18,'#ffffff',bevel=.02) for i in range(6)]
    # escalator
    for i in range(15):B(6.5,.2+i*.23,i*.235,1.35,.26,.12,'#55516e' if i%2 else '#6d6986','metal',.01)
    for sg in(-1,1):K.tube([(6.5+sg*.78,-.1,.85),(6.5+sg*.78,.3,1.0),(6.5+sg*.78,3.45,4.35)],.07,'#e5383b',10);[B(6.5+sg*.78,.25+i*.46,i*.47,.06,.44,.95,'#cfe9f5',bevel=.0) for i in range(8)]
    # fountain, plants, benches
    K.lathe(-5.2,1.1,0,[(1.05,0),(1.1,.38),(.98,.42),(.95,.25),(.2,.22)],'#f1ead8','plaster',36);K.cyl(-5.2,1.1,.24,.96,.06,'#6fd0f0',n=36);K.lathe(-5.2,1.1,.25,[(.12,0),(.10,.55),(.45,.72),(.50,.80),(.05,.76)],'#f1ead8',n=28);K.lathe(-5.2,1.1,1.02,[(.10,0),(.05,.45),(.16,.62),(.0,.70)],'#bff0ff',n=16);[K.tube([(-5.2+math.cos(a)*q,1.1+math.sin(a)*q,z) for q,z in((.08,1.6),(.35,1.55),(.55,1.15),(.68,.32))],.022,'#bff0ff',6) for a in np.arange(9)*.698]
    for x,y in((-2.6,.6+3.0),(2.6,3.6)):pass
    for x,y in((-7.6,-1.2),(3.9,2.9),(-3.3,2.7)):K.lathe(x,y,0,[(.20,0),(.30,.42),(.33,.50),(.27,.50)],'#ffffff',n=24);bush(K,x,y,.62,int(x*7)%9) if False else [K.ball(x+.2*math.cos(a),y+.2*math.sin(a),.72+.16*(k%2),.22,LEAF[k%3],sub=3) for k,a in enumerate(np.arange(6)*1.047)];K.ball(x,y,1.02,.24,LEAF[1],sub=3)
    bench(K,-7.2,2.4,0.,'#ffb52e');stand(K,-1.55,2.9);stand(K,1.55,2.9)
    for i in range(6):K.lamp((-6.5+i*2.6,-1.5,6.6),46,(1,.96,.9));
    for i in range(4):K.lamp((-6+i*4,4.4,3.0),10,(1,.93,.82))
    r=random.Random(5)
    for i in range(9):x=-7+i*1.75;z=5.0+r.uniform(-.3,.7);y=1.2+(i%3)*.8;K.ball(x,y,z,.24,HC[i%7],sub=4,sq=(1,1,1.18));K.tube([(x,y,z-.27),(x+.04,y,z-1.2)],.007,'#ffffff',4)
    return K
