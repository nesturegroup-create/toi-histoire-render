"""SADAK: town street in bright cartoon colours. Road along x (y from -2.5 to 2.5), pavement and houses behind at y=5, park side in front (y<-3).
People stand on the road (z=0) or on the pavement (y 2.9..4.6, z=.12). Camera usually looks from y=-6 toward +y."""
import math,random
from engine.kit import Kit
from .parts import *
SKY=(.62,.74,1.);SPP=36
SPOTS=[(-6+i*1.3,3.6+(i%2)*.5,.12) for i in range(10)]
def build():
    K=Kit();grass_ground(K);road(K,-42,42,0,5.);K.box(0,3.85,0,84,2.4,.12,'#e9c3a6','paver',0);K.box(0,-3.35,0,84,1.2,.12,'#e9c3a6','paver',0)
    x=-24.;
    for i,(w,f,sh) in enumerate(((6.2,2,None),(5.4,3,None),(6.6,2,'#2f9e8f'),(5.8,3,None),(6.4,2,'#e5383b'),(5.6,3,None),(6.2,2,None),(6.,3,'#f29a2e'),(6,2,None))):house(K,x+w/2,5.05,0,w-.06,4.6,f,seed=i+1,shop=sh,balcony=f==3);x+=w
    for i,xx in enumerate((-16.5,-9.2,-2.2,5.6,12.6)):lamp_post(K,xx,2.95)
    for i,xx in enumerate((-13,-5.4,9.2,16)):K.cyl(xx,3.35,.11,.42,.04,'#7a5a42',n=22);tree(K,xx,3.35,.92,i+3,h=2.15)
    [bollard(K,-20+i*2.1,2.82) for i in range(20) if i%4 not in(1,)]
    for i in range(4):bunting(K,(-17+i*9,2.95,4.2),(-9.5+i*9,5.0,5.2),.55,20,i)
    bench(K,2.6,4.45,0.)
    # park side, seen in turned shots
    hedge(K,-22,-5.6,-3.6,-5.6,.95);hedge(K,3.6,-5.6,22,-5.6,.95);[tree(K,-17+i*6.3,-9.4-(i%2)*1.6,1.25,i+20) for i in range(7)];[house(K,-20+i*10.5,-19,PI,7,5,2,seed=i+4,balcony=False) for i in range(5)]
    for sg in(-1,1):house(K,sg*33,0,-sg*PI/2,9,6,3,seed=5+sg,balcony=True);tree(K,sg*27,3.4,1.2,9);tree(K,sg*27,-4.6,1.3,8)
    grass(K,-14,14,-9,-4.1,700,3);flowers(K,-12,12,-8.5,-4.3,150)
    far_town(K,40,16);hills(K,62,12);[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-22,40,24),3.2),((8,48,29),4.2),((32,34,22),2.8),((-46,8,25),3.2),((10,-46,26),3.6),((-20,-44,22),3.)))]
    return K
