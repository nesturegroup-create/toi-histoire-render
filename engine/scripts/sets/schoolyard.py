"""SCHOOLYARD: sunny yard in front of a two-floor school. People on paving y -3..3 (z=0). Building front at y=6.2, door with steps at x=0, clock above it, flags.
Basketball hoop at (6.6,2.6), benches at (-4.2,3.9) and (3.6,3.9), fence and gate behind the usual camera. Camera from y=-5 toward +y."""
import math
from engine.kit import Kit
from sets.parts import *
SKY=(.62,.76,1.);SPP=34
def build():
    K=Kit();grass_ground(K);K.box(0,1.2,-.02,26,9.8,.03,'#e6b79a','paver',0);O=On(K,(0,6.2,0),0);B=O.box
    B(0,3,0,20,6,6.4,'#f6cf8a','plaster',.03);B(0,-.06,0,20.1,.14,.55,'#eadfc6','concrete',.02);B(0,-.06,3.15,20.1,.16,.22,'#eadfc6','concrete',.02);B(0,-.1,6.3,20.5,.5,.28,'#ffffff',bevel=.03);[B(q*10.,-.06,0,.40,.20,6.4,'#eadfc6','concrete',.03) for q in(-1,1)]
    for i,x in enumerate((-8.4,-6.5,-4.6,4.6,6.5,8.4)):[window(O,x,z,.80,1.45,('#2f7dc0','#2f9e8f')[i%2],box=z<2) for z in(.95,4.0)]
    for x in(-2.5,2.5):window(O,x,4.0,.80,1.45,'#e5533d',box=False)
    B(0,-.45,0,4.6,1.0,.20,'#eadfc6','concrete',.03);B(0,-.8,0,5.4,1.2,.10,'#eadfc6','concrete',.03);[O.cyl(q*1.95,-.55,.2,.17,2.75,'#ffffff',n=20) for q in(-1,1)];B(0,-.45,2.95,4.8,1.1,.26,'#ffffff',bevel=.04);O.poly([(-2.5,3.2),(2.5,3.2),(0,4.05)],.9,'#e5533d',y=-.9)
    B(0,-.03,.2,2.5,.10,2.45,'#8a4a2c','wood',.03);[B(q*.60,-.10,.25,1.08,.05,2.30,'#c96a3a','wood',.03) for q in(-1,1)];[B(q*.60,-.14,1.35,.74,.03,.95,'#a9dff5',bevel=.02) for q in(-1,1)];[O.ball(q*.12,-.17,1.2,.05,'#ffcf3a',sub=2) for q in(-1,1)]
    O.cyl(0,-.06,5.15,.62,.12,'#e5533d',axis='y',n=36,bevel=.03);O.cyl(0,-.14,5.15,.52,.03,'#ffffff',axis='y',n=36);B(0,-.17,5.13,.05,.02,.38,'#2a2340',bevel=0);B(-.14,-.17,5.13,.28,.02,.05,'#2a2340',bevel=0)
    for q,c in((-3.6,'#ffc21a'),(3.6,'#2f7dc0')):O.cyl(q,-.9,0,.05,7.6,'#cfd6e2',n=10);K.ring([[(q+.05+i*.22,5.3+.07*math.sin(i*.9+j),z) for i in range(8)]+[(q+.05+i*.22,5.33+.07*math.sin(i*.9+j),z) for i in range(7,-1,-1)] for j,z in enumerate((6.6,7.05,7.5))],c,'cloth')
    # basketball
    K.cyl(7.3,3.2,0,.09,3.1,'#4a6a8a',n=12);K.box(6.95,3.0,2.65,1.5,.07,1.0,'#ffffff',bevel=.02);K.box(6.95,2.95,2.80,.6,.03,.42,'#e5383b',bevel=.0);K.box(6.95,2.93,2.84,.50,.03,.34,'#ffffff',bevel=0);K.tube([(6.95+math.cos(a)*.26,2.65+math.sin(a)*.26,2.75) for a in np.linspace(0,6.283,22)],.022,'#ff5a1f',6);[K.tube([(6.95+math.cos(a)*.26,2.65+math.sin(a)*.26,2.75),(6.95+math.cos(a+.4)*.17,2.65+math.sin(a+.4)*.17,2.35)],.008,'#ffffff',4) for a in np.arange(10)*.628]
    # painted hopscotch, benches, trees
    for i in range(6):K.box(-3.6,-2.2+i*.62,.012,.56,.56,.006,('#ff9fb2','#ffe08a','#9fdcff')[i%3],bevel=0)
    bench(K,-5.2,4.3,0.);bench(K,4.4,4.3,0.);[tree(K,x,y,s,i+3) for i,(x,y,s) in enumerate(((-11.6,4.2,1.25),(11.8,4.4,1.25),(-10.4,-.6,1.),(11,-.8,1.)))];[hedge(K,a,5.4,b,5.4,.62) for a,b in((-9.6,-3.0),(3.0,9.6))];flowers(K,-9.4,-3,4.7,5.1,60);flowers(K,3,9.4,4.7,5.1,60,3);bunting(K,(-9,5.7,5.9),(-2.4,5.4,4.6),.5,18,2);bunting(K,(2.4,5.4,4.6),(9,5.7,5.9),.5,18,4)
    fence(K,-16,-5.4,-2,-5.4);fence(K,2,-5.4,16,-5.4);[tree(K,-16+i*6.5,-10,1.2,i+9) for i in range(6)];[house(K,-20+i*10.5,-18,PI,7,5,2,seed=i+2,balcony=False) for i in range(5)]
    for sg in(-1,1):house(K,sg*24,9,0,7,5,3,seed=4+sg)
    far_town(K,42,14);hills(K,62,11);[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-16,40,22),3.6),((12,46,27),4.2),((30,34,20),3.),((-6,-46,25),3.6)))];return K
