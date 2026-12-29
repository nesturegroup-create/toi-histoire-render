"""BAZAAR: open market street. Road of paving along x, people at y -1.5..1.6 (z=0). Stalls behind at y=2.9 (x=-7.2,-3.6,0,3.6,7.2); sellers stand at y=3.5.
x=0 is the fish stall, x=-3.6 fruit, x=3.6 cloth, x=-7.2 spices, x=7.2 pots. Camera from y=-5 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.62,.74,1.);SPP=34
def stall(K,x,y,col,kind,seed=0):
    O=On(K,(x,y,0),0);r=random.Random(seed);O.box(0,0,0,2.7,.95,.72,'#c98a4a','wood',.03);[O.box(-1.05+i*.7,-.485,.10,.60,.03,.50,('#e8b26a','#d9984f')[i%2],'wood',.012) for i in range(4)]
    [O.cyl(a*1.38,b,0,.045,2.55,'#8a5a3c',n=10) for a in(-1,1) for b in(-.62,.55)];awning(O,0,2.62,3.05,1.45,col,y=.62);O.box(0,.62,1.95,2.9,.05,.60,col,bevel=.02)
    if kind=='machhli':
        O.box(0,-.05,.72,2.5,.80,.10,'#dff3ff',bevel=.03)
        for i in range(15):O.ball(r.uniform(-1.15,1.15),r.uniform(-.38,.28),.83,r.uniform(.05,.09),'#f4fbff',sub=2)
        for i in range(6):
            a=-1.0+i*.40;c=('#7fb4d8','#ff9f7a','#9ad0c0')[i%3];O.ball(a,-.08,.90,.17,c,sub=3,sq=(.55,1.35,.42));O.poly([],0,c) if False else O.box(a,.20,.87,.20,.10,.05,c,bevel=.01);O.ball(a-.05,-.25,.96,.028,'#ffffff',sub=2);O.ball(a-.05,-.272,.965,.014,'#1c1626',sub=1)
    elif kind=='phal':
        for j,(c,n) in enumerate((('#ff9f43',9),('#e5383b',9),('#ffd23a',9),('#7bc950',9))):
            O.box(-1.0+j*.67,-.05,.72,.60,.74,.12,'#b98250','wood',.02)
            for k in range(n):O.ball(-1.0+j*.67+.17*(k%3-1),-.05+.21*(k//3-1),.88+.03*(k==4),.10,c,sub=3)
    elif kind=='kapra':
        for i in range(7):c=('#e0407f','#6a4bc4','#18a5a0','#ffb52e','#e5533d','#3f7de0','#7bc950')[i];O.box(-1.08+i*.36,-.05,.72,.30,.62,.10+.07*(i%3),c,'cloth',.03);O.box(-1.08+i*.36,.52,1.25,.30,.03,.72,c,'cloth',.015)
    elif kind=='masala':
        for i in range(10):c=('#e5533d','#ffb52e','#c96a1e','#7a9a3a','#8e1f3a')[i%5];a,b=-1.05+.52*(i%5),-.24+.44*(i//5);O.cyl(a,b,.72,.21,.12,'#e9d3a8','cloth',n=16,bevel=.02);O.lathe(a,b,.83,[(.20,0),(.12,.12),(.0,.22)],c,n=16)
    else:
        for i in range(6):a=-1.05+.42*i;c=('#d9673c','#2f9e8f','#f1ead8','#3f7de0')[i%4];O.lathe(a,-.05,.72,[(.10,0),(.19,.12),(.17,.26),(.09,.34),(.12,.40),(.09,.40)],c,n=20)
def build():
    K=Kit();grass_ground(K);K.box(0,.6,-.02,70,9.6,.03,'#e9c3a6','paver',0);x=-25.
    for i,(w,f) in enumerate(((6.4,2),(5.6,3),(6.2,3),(6.6,2),(5.8,3),(6.2,2),(6.0,3),(6.,2))):house(K,x+w/2,5.9,0,w-.06,4.6,f,seed=i+11,shop=None,balcony=i%2==0);x+=w
    for i,(xx,c,k) in enumerate(((-7.2,'#ff8a2a','masala'),(-3.6,'#2f9e8f','phal'),(0,'#2f7dc0','machhli'),(3.6,'#e0407f','kapra'),(7.2,'#ffc21a','matka'))):stall(K,xx,2.9,c,k,i)
    for i in range(5):bunting(K,(-11+i*4.6,-1.9,4.7),(-8.2+i*4.6,4.9,5.0),.55,16,i)
    for i in range(6):
        a=-9.+i*3.6;K.tube([(a,1.6,3.75),(a,1.6,4.6)],.008,'#33304a',4);K.lathe(a,1.6,3.3,[(.05,0),(.20,.10),(.23,.24),(.18,.38),(.05,.46)],('#ff5d5d','#ffc21a','#7bd88f')[i%3],n=18,em=.7);K.lamp((a,1.6,3.2),9.)
    K.tube([(-11,1.6,4.6),(11,1.6,4.6)],.012,'#33304a',4)
    for x0,c in((-5.35,'#e5533d'),(5.4,'#ffb52e'),(1.85,'#7a9a3a')):[(K.lathe(x0+.42*j,1.95+.1*j,0,[(.16,0),(.26,.05),(.28,.30),(.22,.42),(.25,.46)],'#d9c08f','cloth',18),K.ball(x0+.42*j,1.95+.1*j,.44,.21,c,sub=3,sq=(1,1,.55))) for j in(0,1)]
    for xx,s in((-12.5,1.1),(12.6,1.1)):tree(K,xx,3.2,s,int(xx)+20)
    hedge(K,-24,-6.6,24,-6.6,.9);[tree(K,-18+i*7,-10,1.2,i) for i in range(6)];[house(K,-20+i*10.5,-18,PI,7,5,2,seed=i+4,balcony=False) for i in range(5)]
    for sg in(-1,1):house(K,sg*30,0,-sg*PI/2,9,6,3,seed=7+sg)
    far_town(K,42,14);hills(K,62,11);[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-20,42,24),3.4),((10,48,29),4.2),((32,36,22),3.),((8,-46,26),3.6)))];return K
