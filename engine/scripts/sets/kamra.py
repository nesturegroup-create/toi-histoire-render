"""KAMRA: a child's or young person's bedroom, 6.6 m wide. Bed on the left (head at the back wall, x=-2.1), study table with computer on the right (x=1.9,y=2.1),
window in the middle, shelves with books and toys, round rug at (.2,-.3). Camera looks from y=-3.4 toward +y."""
import math
from engine.kit import Kit
from .parts import *
SKY=(.95,.96,1.);SPP=40
SPOTS=[(.2,-.3,0),(1.9,1.35,0),(-.9,.4,0)]
def build():
    K=Kit();B=K.box;room(K,6.6,5.2,3.,'#dca063','#3f6fc4','#a9c8f2',win=[(.25,1.15,1.35,1.30)]);curtains(K,.25,1.15,1.35,1.30,2.58,'#ff9f43');r=random.Random(3)
    for i in range(46):x,z=r.uniform(-3.1,3.1),r.uniform(1.25,2.85);K.ball(x,2.595,z,.024,'#fff3c9',sub=1,sq=(1,.25,1)) if abs(x-.25)>1.05 else None
    for i in range(26):y,z=r.uniform(-2.,2.4),r.uniform(1.25,2.85);[K.ball(sg*3.295,y,z,.024,'#fff3c9',sub=1,sq=(.25,1,1)) for sg in(-1,1)]
    B(-2.1,1.35,.0,1.5,2.35,.26,'#c98a4a','wood',.03);B(-2.1,2.48,0,1.56,.10,.95,'#c98a4a','wood',.04);B(-2.1,.18,0,1.56,.09,.50,'#c98a4a','wood',.04);B(-2.1,1.33,.24,1.40,2.2,.22,'#ffffff',bevel=.08);B(-2.1,1.02,.34,1.48,1.62,.17,'#2f7dc0','cloth',.07);B(-2.1,1.72,.46,1.49,.30,.07,'#ffffff','cloth',.03);B(-2.1,2.16,.42,.95,.42,.18,'#ffd9a0','cloth',.08);[K.ball(-2.1+r.uniform(-.6,.6),r.uniform(.3,1.5),.512,.035,'#ffd23a',sub=2,sq=(1,1,.3)) for _ in range(12)]
    B(-1.0,2.25,0,.48,.46,.48,'#e0a765','wood',.03);[B(-1.0,2.01,.08+i*.21,.40,.02,.16,'#c98a4a','wood',.01) for i in range(2)];desk_lamp(K,-1.0,2.25,.48,'#e5533d',9.)
    table(K,1.9,2.1,1.7,.75,.66,'#e0a765');B(1.9,2.26,.66,.30,.18,.02,'#33304a',bevel=.01);B(1.9,2.29,.68,.05,.05,.12,'#33304a',bevel=.01);B(1.9,2.28,.76,.86,.06,.52,'#33304a',bevel=.02);B(1.9,2.245,.79,.80,.012,.45,'#6fd8ff',bevel=0,em=.75);B(1.86,1.94,.66,.52,.18,.025,'#4a4668',bevel=.01);B(2.26,1.94,.66,.08,.12,.03,'#4a4668',bevel=.012);K.cyl(1.22,2.2,.66,.055,.15,'#ff9f43',n=18,bevel=.01);[K.tube([(1.22+q*.02,2.2,.72),(1.22+q*.05,2.2,.92)],.010,c,6) for q,c in((-1,'#e5383b'),(0,'#2f8a5a'),(1,'#ffc21a'))]
    K.lamp((1.9,1.9,1.05),3.,(.45,.8,1.));O=On(K,(1.85,1.25,0),PI);O.cyl(0,0,0,.24,.05,'#33304a',n=20);O.cyl(0,0,.05,.035,.24,'#8d98ad',n=12);O.box(0,0,.27,.50,.48,.09,'#e5533d',bevel=.04);O.box(0,.23,.36,.46,.08,.62,'#e5533d',bevel=.04)
    shelf(K,1.9,2.45,1.85,1.5,6,2,'kitab');shelf(K,-2.1,2.45,1.75,1.5,6,5,'khilone');poster(K,-3.24,-.1,1.35,.85,1.10,'rocket',PI/2);poster(K,3.24,.3,1.4,1.05,.8,'pahad',-PI/2);rug(K,.2,-.3,1.25,('#fbf1dc','#2f9e8f','#fbf1dc','#ff9f43'))
    B(2.95,.1,0,.60,1.5,1.05,'#f6ead2','wood',.03);[B(2.64,-.22+i*.66,.10+j*.31,.02,.60,.27,('#ffb52e','#7bc950','#e5533d')[(i+j)%3],bevel=.012) for i in range(2) for j in range(3)];K.ball(2.95,.45,1.05+.16,.16,'#e5383b',sub=4);B(2.95,-.2,1.05,.30,.30,.20,'#7a4bb0',bevel=.03)
    hanging(K,.2,.2,2.35,3.,'#ffc21a',20.);K.lamp((0,-1.4,2.5),18);B(0,7,-.3,18,8,.3,'#6cc93a','asphalt',0);[house(K,-6+i*6.2,9.5+(i%2),0,5.6,4,3 if i%2 else 2,seed=i+2,balcony=False) for i in range(3)];tree(K,1.8,6.4,.9,2);return K
