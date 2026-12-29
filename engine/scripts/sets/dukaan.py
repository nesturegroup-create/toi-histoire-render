"""DUKAAN: bright general store and tea counter, 8 m wide. Counter across the middle (y=.9, top z=.80); shopkeeper stands behind it at (0,1.6), customers in front at (x,-.1).
Shelves full of boxes on the back wall and both sides, price boards, hanging bunting. Camera looks from y=-3.6 toward +y."""
import math
from engine.kit import Kit
from .parts import *
SKY=(1.,.98,.95);SPP=40
SPOTS=[(-1.8,-.3,0),(0,-.4,0),(1.8,-.3,0)]
def goods(O,w,h,seed,rows=4):
    """tall shop shelf full of packets"""
    r=random.Random(seed);O.box(0,.19,0,w,.04,h,'#f6ead2',bevel=.01);[O.box(q*(w/2-.03),0,0,.06,.42,h,'#e5533d',bevel=.015) for q in(-1,1)];C=('#2f9e8f','#ffb52e','#e5383b','#7a4bb0','#2f7dc0','#ff6f91','#7bc950')
    for j in range(rows+1):
        z=.06+j*(h-.1)/rows;O.box(0,0,z-.02,w,.40,.035,'#ffffff',bevel=.01);O.box(0,-.205,z-.035,w-.06,.015,.06,'#ffc21a',bevel=.004)
        if j==rows:break
        q=-w/2+.10
        while q<w/2-.14:
            t=r.uniform(.13,.21);k=int(r.randint(2,4));c=C[r.randrange(7)];hh=(h-.1)/rows*r.uniform(.55,.78)
            for _ in range(k):
                if q+t>w/2-.05:break
                if t>.17:O.box(q+t/2,-.05,z+.015,t-.015,.22,hh,c,bevel=.01);O.box(q+t/2,-.163,z+hh*.35,t*.62,.01,hh*.38,'#ffffff',bevel=0)
                else:O.cyl(q+t/2,-.05,z+.015,t*.42,hh*.9,c,n=16,bevel=.01);O.cyl(q+t/2,-.05,z+hh*.30,t*.43,hh*.34,'#ffffff',n=16)
                q+=t
            q+=.03
def build():
    K=Kit();B=K.box;room(K,8.,5.8,3.3,'#efe4d0','#2f8f76','#fbe6b8',ftex='tile');[goods(On(K,(x,2.72,0),0),2.45,2.35,i+1) for i,x in enumerate((-2.6,0,2.6))];goods(On(K,(-3.72,-.2,0),PI/2),2.4,2.1,7);goods(On(K,(3.72,-.2,0),-PI/2),2.4,2.1,9)
    B(0,.9,0,5.4,.66,.74,'#e0914a','wood',.03);B(0,.9,.74,5.6,.78,.06,'#fbf6ea',bevel=.02);[B(-2.25+i*.9,.555,.12,.78,.03,.50,('#e5533d','#ffc21a')[i%2],bevel=.02) for i in range(6)]
    [(K.cyl(-2.2+i*.34,.95,.80,.115,.28,'#cfeaf5',n=20,bevel=.01),K.cyl(-2.2+i*.34,.95,1.08,.120,.05,'#e5383b',n=20,bevel=.012),[K.ball(-2.2+i*.34+.05*math.cos(k*2.4),.95+.05*math.sin(k*2.4),.85+.028*k,.040,('#ff6f91','#ffc21a','#7bc950','#ff9f43')[(i+k)%4],sub=2) for k in range(7)]) for i in range(4)]
    B(1.7,.95,.80,.50,.40,.24,'#4a4668',bevel=.04);B(1.7,.83,1.02,.42,.05,.20,'#4a4668',bevel=.02);B(1.7,.80,1.05,.34,.012,.13,'#7fe0ff',bevel=0,em=.5);B(2.35,.95,.80,.42,.36,.06,'#cfd6e2',bevel=.02);K.lathe(2.35,.95,.86,[(.03,0),(.03,.06),(.20,.08),(.21,.10)],'#cfd6e2',n=24)
    for i,(x,c) in enumerate(((-2.6,'#e5533d'),(0,'#2f7dc0'),(2.6,'#7a4bb0'))):K.tube([(x-.4,2.3,2.92),(x-.4,2.3,3.3)],.01,'#33304a',5);K.tube([(x+.4,2.3,2.92),(x+.4,2.3,3.3)],.01,'#33304a',5);B(x,2.3,2.48,1.1,.06,.46,c,bevel=.02);[K.cyl(x-.30+j*.30,2.262,2.71,.10,.02,('#ffffff','#ffd23a','#ffffff')[j],axis='y',n=20) for j in range(3)]
    bunting(K,(-3.9,1.4,3.1),(3.9,1.4,3.1),.45,26,2);[B(x,-.6,3.14,1.8,.22,.10,'#ffffff',bevel=.02,em=1.1) for x in(-2.4,0,2.4)];[K.lamp((x,-.6,2.95),24,(1,.95,.86)) for x in(-2.4,0,2.4)];K.lamp((0,1.9,2.9),16);K.lamp((0,-2.4,2.8),18);[(B(x,y,0,.46,.46,.36,'#b98250','wood',.02),[K.ball(x+.13*(k%3-1),y+.13*(k//3-1),.42,.09,c,sub=3) for k in range(9)]) for x,y,c in((-2.7,-.9,'#ff9f43'),(-2.15,-.9,'#e5383b'),(2.7,-.9,'#7bc950'))];return K
