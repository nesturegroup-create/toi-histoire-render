"""MAIDAN: big sunny ground beside a town: green field with white lines, red running track in front (y -4..-8), goal at x=9, stand with benches at the back left,
fence, trees and houses behind. Everyone can stand anywhere at z=0. Good for sport, races, picnics, fights, flying. Camera usually looks toward +y."""
import math
from engine.kit import Kit
from .parts import *
SKY=(.62,.76,1.);SPP=36
SPOTS=[(-9+i*.62,9.75+.72*(i%3),.42+.36*(i%3)) for i in range(18)]
def build():
    K=Kit();B=K.box;grass_ground(K,140,'#64c72f')
    for i in range(12):
        if i%2:B(-22+i*4,1.5,.0,4,17,.006,'#74d83a','asphalt',0)
    for x0,y0,x1,y1 in((-14,-3,14,-3),(-14,8,14,8),(-14,-3,-14,8),(14,-3,14,8),(0,-3,0,8)):B((x0+x1)/2,(y0+y1)/2,.004,max(.11,abs(x1-x0)),max(.11,abs(y1-y0)),.008,'#ffffff',bevel=0)
    K.quads([(math.cos(a)*r,2.5+math.sin(a)*r,.013) for a in np.linspace(0,2*PI,49)[:-1] for r in(2.0,2.11)],[(2*i,2*i+1,(2*i+3)%96,(2*i+2)%96) for i in range(48)],'#ffffff')
    B(0,-6.1,.0,90,4.6,.014,'#e8502c','asphalt',0);[B(0,-8.35+i*.92,.012,90,.06,.008,'#ffffff',bevel=0) for i in range(6)];B(0,-3.72,0,90,.16,.09,'#ffffff',bevel=.02);B(0,-8.55,0,90,.16,.09,'#ffffff',bevel=.02);[B(-3.2,-6.1+(j-7.5)*.29,.021,.26 if False else .27,.27,.004,'#ffffff' if (j)%2 else '#2a2340',bevel=0) for j in range(16)];[B(-2.93,-6.1+(j-7.5)*.29,.021,.27,.27,.004,'#2a2340' if (j)%2 else '#ffffff',bevel=0) for j in range(16)]
    for sg in(-1,1):
        X=sg*13.9;[K.cyl(X,2.5+q*1.7,0,.06,2.1,'#ffffff',n=14) for q in(-1,1)];K.tube([(X,.8,2.08),(X,4.2,2.08)],.06,'#ffffff',10);[K.tube([(X,.8+i*.34,2.05),(X+sg*1.0,.8+i*.34,.02)],.010,'#f1f1f8',4) for i in range(11)];[K.tube([(X+sg*i*.2,.8,2.05-i*.40),(X+sg*i*.2,4.2,2.05-i*.40)],.010,'#f1f1f8',4) for i in range(1,5)]
    for i in range(3):B(-4,9.7+i*.72,0,11.5,.74,.40+i*.36,'#c9bfb0','concrete',.03);B(-4,9.62+i*.72,.40+i*.36,11.3,.40,.05,('#ff9f43','#2f9e8f','#e5533d')[i],'wood',.015)
    [K.cyl(-9.4+i*3.6,12.1,0,.07,3.2,'#4a6a8a',n=12) for i in range(4)];O=On(K,(-4,12.2,0),0);awning(O,0,3.3,11.8,2.6,'#ff8a2a');B(-4,12.3,0,11.8,.12,3.1,'#f7e2b2','plaster',.02)
    fence(K,3.,9.6,22,9.6,'#ffffff',.95);fence(K,-24,9.6,-10.4,9.6,'#ffffff',.95);[tree(K,x,12.2+(i%2)*1.6,1.25,i+4) for i,x in enumerate((-20,-15.4,4.6,8.6,12.8,17.2,21.6))];[house(K,-24+i*8.2,18.5,0,6.6,5,2,seed=i+1,balcony=False) for i in range(7)];hedge(K,3.4,10.5,22,10.5,.8)
    [K.cyl(x,-3.2,0,.05,4.4,'#ffffff',n=12) for x in(-12,-4,4,12)];[bunting(K,(-12+i*8,-3.2,4.3),(-4+i*8,-3.2,4.3),.6,18,i) for i in range(3)] if False else None;[K.cyl(x,9.2,0,.07,5.2,'#8d98ad',n=12) for x in(-11,3)];[B(x,9.1,5.1,1.3,.22,.55,'#4a4668',bevel=.03) for x in(-11,3)];bunting(K,(-11,9.2,4.4),(3,9.2,4.4),.7,30,1)
    fence(K,-24,-10.2,24,-10.2,'#ffffff',.95);[tree(K,-19+i*6.2,-13-(i%2)*1.5,1.3,i+30) for i in range(7)];grass(K,-13,13,-2.6,9,900,3);flowers(K,-22,22,10,11.4,120);flowers(K,-20,20,-9.9,-9.,90,4)
    far_town(K,42,18);hills(K,64,12);[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-20,44,22),3.6),((14,50,27),4.4),((36,30,20),3.),((-48,8,24),3.4),((6,-48,24),3.6),((-26,-44,20),3.)))];return K
