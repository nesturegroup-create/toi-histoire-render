"""GHAR: kitchen and dining room, 7.6 m wide. Counter with stove along the back wall (y about 2.4), window with sink in the middle, fridge right (x=3.1),
dining table at (-1.4,.1) with four chairs, shelf with jars, clock, hanging lamp. Camera looks from y=-3.6 toward +y and stays under z=2.9."""
import math
from engine.kit import Kit
from .parts import *
SKY=(1.,.97,.92);SPP=40
SPOTS=[(-2.3,.1,0),(-.5,.1,0),(1.2,-.4,0),(2.2,.6,0)]
def build():
    K=Kit();B=K.box;room(K,7.6,5.6,3.1,'#e8dcc6','#2f8f76','#f7e2b2',ftex='tile',win=[(.2,1.25,1.5,1.25)]);curtains(K,.2,1.25,1.5,1.25,2.78,'#e5533d')
    for i in range(15):          # tiles above the counter
        for j in range(3):
            x=-3.6+i*.46
            if -.75<x<1.15 and j>0 or x>2.55:continue
            B(x,2.79,.86+j*.20,.44,.02,.19,('#3aa88a','#2f9678','#45b596')[(i*2+j)%3],bevel=.008)
    B(-.55,2.45,0,6.1,.62,.80,'#f4c65a','wood',.02);B(-.55,2.43,.80,6.2,.70,.06,'#fbf6ea',bevel=.02);[(B(-3.25+i*.62,2.125,.10,.56,.03,.62,'#e8b13f','wood',.015),K.ball(-3.05+i*.62,2.09,.60,.026,'#ffffff',sub=2)) for i in range(10)]
    B(.2,2.42,.83,.95,.46,.05,'#cfd6e2',bevel=.02);B(.2,2.42,.86,.82,.36,.03,'#8d98ad',bevel=.02);K.tube([(.2,2.68,.86),(.2,2.68,1.12),(.2,2.52,1.18),(.2,2.46,1.08)],.022,'#cfd6e2',9)
    B(-1.75,2.42,.84,.80,.52,.05,'#33304a',bevel=.02);[K.cyl(-1.75+q*.19,2.42+w*.11,.89,.10,.02,'#55516e',n=18) for q in(-1,1) for w in(-1,1)];K.lathe(-1.94,2.31,.91,[(.10,0),(.14,.02),(.145,.13),(.15,.14)],'#e5533d',n=24);K.tube([(-2.09,2.31,1.03),(-2.30,2.24,1.05)],.016,'#33304a',7);K.lathe(-1.56,2.53,.91,[(.12,0),(.14,.03),(.13,.16),(.05,.20),(.03,.23)],'#cfd6e2',n=24)
    B(3.1,2.40,0,.92,.80,2.05,'#7fd0c8',bevel=.09);B(3.1,1.98,1.30,.88,.03,.02,'#4aa79c',bevel=0);[B(2.74,1.95,z,.05,.07,h,'#ffffff',bevel=.02) for z,h in((.55,.55),(1.42,.40))];[B(3.1+a,1.985,b,.20,.012,.16,c,bevel=0) for a,b,c in((.10,1.62,'#ffffff'),(-.05,.90,'#ffe08a'),(.22,1.05,'#ffb3c1'))]
    shelf(K,-2.45,2.68,1.72,1.7,7,1);shelf(K,1.95,2.68,1.72,1.3,6,4);wall_clock(K,-.98,2.77,2.42,.20)
    table(K,-1.4,.1,1.7,.95,.62,'#e0914a');[chair(K,-1.4+a,.1+b,y,c) for a,b,y,c in((-.42,-.72,PI,'#2f7dc0'),(.42,-.72,PI,'#ffc21a'),(-.42,.72,0,'#e5533d'),(.42,.72,0,'#7bc950'))];K.lathe(-1.4,.1,.62,[(.13,0),(.20,.04),(.23,.11),(.22,.11)],'#ffffff',n=26);[K.ball(-1.4+math.cos(a)*.09,.1+math.sin(a)*.09,.74,.065,c,sub=3) for a,c in((0,'#e5383b'),(2.1,'#ff9f43'),(4.2,'#7bc950'))]
    hanging(K,-1.4,.1,2.05,3.1,'#e5533d',20.);hanging(K,1.9,.5,2.25,3.1,'#2f8a5a',14.);rug(K,1.8,.2,1.05,('#fbf1dc','#e5533d','#fbf1dc','#ffc21a'))
    poster(K,-3.74,.6,1.55,.95,.75,'phal',PI/2);poster(K,3.74,-.6,1.5,.85,.7,'ank',-PI/2);K.lamp((0,-1.4,2.6),24)
    # outside the window
    B(0,7,-.3,18,8,.3,'#6cc93a','asphalt',0);tree(K,-1.6,7.2,.9,2);tree(K,2.4,8.6,1.1,5);house(K,.6,11.5,0,6,4,2,seed=3,balcony=False);return K
