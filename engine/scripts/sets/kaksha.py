"""KAKSHA: school classroom, 9 m wide. Green board on the back wall (x=0, y=3.2), teacher's table at (2.5,2.35), teacher stands at (-1.2,2.4).
Six double desks: x=-2.5,0,2.5 ; y=-.2 and 1.0. Children sit behind them at (x-.34 or x+.34, desk y+.50), seat z .32, table z .62, facing the camera (heading pi).
Camera looks from y=-3.8 toward +y and stays under z=3.1."""
import math
from engine.kit import Kit
from .parts import *
SKY=(1.,.98,.95);SPP=40
SPOTS=[(x+q*.34,y+.50,0) for y in(-.2,1.0) for x in(-2.5,0,2.5) for q in(-1,1)]
def build():
    K=Kit();B=K.box;room(K,9.,6.6,3.3,'#d99a5b','#2f8f76','#fbe6b8',win=[(-3.55,1.2,1.1,1.45),(3.55,1.2,1.1,1.45)])
    B(0,3.36,1.05,4.6,.08,1.5,'#c98a4a','wood',.03);B(0,3.31,1.13,4.4,.03,1.34,'#1f6b4c',bevel=0);B(0,3.27,1.02,4.4,.12,.05,'#c98a4a','wood',.012);[B(-1.6+i*.5,3.25,1.07,.10,.03,.025,c,bevel=.005) for i,c in enumerate(('#ffffff','#ffd23a','#ff9fb2'))];[K.tube([(-1.7+i*.9,3.29,1.9+.10*math.sin(i)),(-1.45+i*.9,3.29,2.1),(-1.2+i*.9,3.29,1.8),(-1.05+i*.9,3.29,2.05)],.011,'#f4fff8',5) for i in range(3)];K.tube([(1.2+math.cos(a)*.26,3.29,1.85+math.sin(a)*.26) for a in np.linspace(0,6.3,26)],.011,'#f4fff8',5);K.add([(.35,3.285,1.6),(.95,3.285,1.6),(.65,3.285,2.1)],[[0,2,1]],'#e9fff4')
    wall_clock(K,2.75,3.33,2.72,.21);table(K,2.5,2.35,1.5,.7,.64,'#c98a4a');[B(2.1,2.35,.64+i*.055,.34-.02*i,.24,.05,c,bevel=.01) for i,c in enumerate(('#e5383b','#2f7dc0','#ffc21a'))];K.lathe(2.95,2.35,.64,[(.05,0),(.075,.05),(.05,.10)],'#7bc950',n=18);K.ball(2.95,2.35,.80,.07,'#e5383b',sub=3)
    for y in(-.2,1.0):
        for x in(-2.5,0,2.5):
            table(K,x,y,1.5,.58,.62,'#e8b26a','#4a6a8a');B(x,y+.02,.44,1.36,.46,.03,'#c98a4a','wood',.01);[chair(K,x+q*.34,y+.50,0,'#2f7dc0' if q<0 else '#ff9f43') for q in(-1,1)];B(x-.30,y,.62,.26,.19,.03,'#ffffff',bevel=.004,rz=.15);B(x+.34,y+.04,.62,.22,.17,.045,('#e5533d','#7a4bb0','#2f9e8f')[int(x+3)%3],bevel=.01,rz=-.2)
    poster(K,-4.44,1.1,1.45,.95,1.1,'phal',PI/2);poster(K,4.44,1.0,1.45,.95,1.1,'pahad',-PI/2);poster(K,4.44,-.6,1.45,.85,1.0,'ank',-PI/2);shelf(K,-4.3,-.7,1.3,1.5,7,3,'kitab',PI/2)
    [B(x,-.2,3.14,1.5,.22,.10,'#ffffff',bevel=.02,em=1.1) for x in(-2.5,0,2.5)];[K.lamp((x,-.2,2.95),24,(1,.95,.86)) for x in(-2.5,0,2.5)];K.lamp((0,-2.4,2.8),20)
    B(0,7.4,-.3,20,8,.3,'#6cc93a','asphalt',0);[tree(K,x,6.6,1.,i) for i,x in enumerate((-4.6,-2.6,2.7,4.9))];return K
