"""KHELGHAR: family games room at night, 8 m wide. Table-tennis table along x, centre (0,.2), top z .60, ends at x=+-1.25.
Players stand at x=-1.75 and x=1.75. Green chalk wall (x -3.2..-1.3) on the back wall at y=2.9, window with red curtains at x=1.0, clock at x=-.55.
Camera looks from y=-3.6 toward +y, under z 2.9."""
import math
from engine.kit import Kit
from sets.parts import *
SKY=(.10,.13,.34);SPP=40
def build():
    K=Kit();B=K.box;room(K,8.,6.,3.1,'#d99a5b','#2f7dc0','#f7dfae',win=[(1.0,1.15,1.35,1.25)])
    B(-2.25,2.98,1.02,2.15,.07,1.55,'#c98a4a','wood',.03);B(-2.25,2.94,1.10,1.98,.03,1.39,'#1f6b4c',bevel=0);B(-2.25,2.90,1.00,1.98,.11,.05,'#c98a4a','wood',.012);[B(-2.9+i*.2,2.87,1.05,.10,.03,.03,c,bevel=.005) for i,c in enumerate(('#ffffff','#ffd23a'))]
    B(0,.2,.55,2.5,1.36,.05,'#1f7a6b',bevel=.015);[B(0,.2+q*.665,.60,2.5,.03,.004,'#ffffff',bevel=0) for q in(-1,1)];[B(q*1.235,.2,.60,.03,1.36,.004,'#ffffff',bevel=0) for q in(-1,1)];B(0,.2,.60,2.5,.014,.004,'#ffffff',bevel=0)
    B(0,.2,.60,.02,1.52,.14,'#33405e',bevel=0);B(0,.2,.735,.03,1.54,.025,'#ffffff',bevel=.005);[B(a*1.0,.2+b*.5,0,.08,.08,.55,'#33405e',bevel=.02) for a in(-1,1) for b in(-1,1)]
    O=On(K,(-.55,2.96,2.35),0);O.cyl(0,0,0,.24,.06,'#d6433b',axis='y',n=30,bevel=.02);O.cyl(0,-.032,0,.20,.02,'#ffffff',axis='y',n=30);O.box(0,-.05,0,.018,.012,.16,'#2a2340',bevel=0);O.box(-.055,-.05,-.010,.11,.012,.022,'#2a2340',bevel=0);[O.cyl(.17*math.sin(i*PI/6),-.045,.17*math.cos(i*PI/6),.010,.012,'#2a2340',axis='y',n=8) for i in range(12)];shelf(K,3.0,2.8,1.75,1.4,6,5,'khilone');poster(K,3.94,.5,1.45,1.0,.8,'rocket',-PI/2);poster(K,-3.94,.4,1.4,1.0,.8,'pahad',PI/2)
    B(3.2,2.55,0,1.1,.6,.78,'#e5533d','wood',.03);[B(2.95+i*.5,2.235,.12,.44,.03,.55,'#f6ead2',bevel=.02) for i in range(2)];K.cyl(3.2,2.5,.78,.21,.15,'#ffb3c1',n=28,bevel=.03);K.cyl(3.2,2.5,.93,.21,.03,'#ffffff',n=28,bevel=.01);[(K.cyl(3.2+.12*math.cos(a),2.5+.12*math.sin(a),.96,.012,.10,'#2f7dc0',n=8),K.ball(3.2+.12*math.cos(a),2.5+.12*math.sin(a),1.08,.018,'#ffc21a',sub=2,em=1.2)) for a in np.arange(5)*1.2566]
    bunting(K,(-3.9,2.6,3.0),(3.9,2.6,3.0),.40,26,3);[(K.ball(x,2.7,z,.17,c,sub=4,sq=(1,1,1.15)),K.tube([(x,2.7,z-.19),(x+.03,2.7,z-.8)],.006,'#ffffff',4)) for x,z,c in((-3.55,2.35,'#e5383b'),(-3.3,2.6,'#ffc21a'),(2.3,2.5,'#2f9e8f'),(2.55,2.25,'#ff6f91'))]
    hanging(K,-1.1,.2,2.35,3.1,'#e5533d',22.);hanging(K,1.1,.2,2.35,3.1,'#e5533d',22.);K.lamp((0,-1.8,2.7),30);K.lamp((-2.2,1.6,2.6),10)
    B(0,8,-.3,20,8,.3,'#3f7a3a','asphalt',0);house(K,2.2,12,0,6,4,2,seed=3,balcony=False);tree(K,-1.2,8,1.,2);return K
