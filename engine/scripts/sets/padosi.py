"""PADOSI: two houses side by side with gardens, 20 m wide. Chess table in the middle at (0,.6), top z=.62, with an old unfinished game; a chair spot left (-.95,.6) and right (.95,.6).
Left porch at (-5,2.6), right porch at (5,2.6), houses at y=4.2. The fence is NOT here: it is a loose Thing (x=0). Town, hills and near clouds (z 9..17) for flying scenes. Camera from y=-5 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.62,.76,1.);SPP=30
def mohra(K,x,y,z,kind,c,s=1.):
    """chess piece: 0 pawn, 1 bishop, 2 rook, 3 king"""
    K.lathe(x,y,z,[(.034*s,0),(.034*s,.012*s),(.016*s,.030*s),(.013*s,.075*s if kind else .05*s),(.022*s,.085*s if kind else .056*s),(0,.09*s if kind else .06*s)],c,n=16)
    if kind==0:K.ball(x,y,z+.070*s,.021*s,c,sub=3)
    elif kind==1:K.lathe(x,y,z+.082*s,[(.012*s,0),(.026*s,.022*s),(.018*s,.050*s),(.004*s,.066*s),(0,.068*s)],c,n=16);K.ball(x,y,z+.155*s,.009*s,c,sub=2);K.box(x+.012*s,y-.012*s,z+.112*s,.034*s,.03*s,.007*s,'#33304a',bevel=0)
    elif kind==2:K.cyl(x,y,z+.082*s,.028*s,.038*s,c,n=14)
    else:K.lathe(x,y,z+.082*s,[(.014*s,0),(.028*s,.05*s),(0,.055*s)],c,n=16);K.box(x,y,z+.130*s,.010*s,.010*s,.045*s,c,bevel=0);K.box(x,y,z+.148*s,.032*s,.010*s,.010*s,c,bevel=0)
def build():
    K=Kit();grass_ground(K);r=random.Random(5)
    house(K,-5,4.2,0,6.4,4.5,2,WALL[1],'#2f7dc0','#e0592f',seed=4,balcony=False);house(K,5,4.2,0,6.4,4.5,2,WALL[0],'#d6433b','#cf4a28',seed=4,balcony=False)
    for q,c in((-5,'#2f7dc0'),(5,'#d6433b')):K.box(q,3.3,0,4.2,1.8,.10,'#eadfc6','concrete',.03);paving(K,q-.6,q+.6,-6,2.4,'#e6b79a',.03);bench(K,q-1.5 if q<0 else q+1.5,3.6,0.)
    K.box(0,.6,-.01,3.6,2.8,.03,'#e6b79a','paver',0);table(K,0,.6,1.5,.95,.62,'#c98a4a')
    for i in range(8):
        for j in range(8):K.box(-.35+i*.10,.25+j*.10,.62,.098,.098,.014,('#f6ead2','#8a5a3c')[(i+j)%2],bevel=0)
    for i,j,k,c in((0,1,3,0),(1,2,0,0),(1,5,0,0),(2,3,1,0),(0,6,2,0),(2,6,0,0),(7,2,3,1),(6,1,0,1),(6,4,0,1),(5,5,2,1),(6,6,0,1),(5,2,0,1)):mohra(K,-.35+i*.10,.25+j*.10,.634,k,('#fff3dc','#4a4668')[c],1.15)
    chair(K,-1.12,.6,PI/2,'#2f7dc0');chair(K,1.12,.6,-PI/2,'#d6433b')
    [tree(K,x,y,s,i+3) for i,(x,y,s) in enumerate(((-9.4,2.8,1.25),(9.6,2.6,1.25),(-.2,6.4,1.15),(-10.6,-2.5,1.),(10.8,-2.2,1.)))];hedge(K,-1.6,8.4,1.6,8.4,.8);[hedge(K,a,3.9,b,3.9,.5) for a,b in((-8.4,-7.4),(7.4,8.4))]
    flowers(K,-8,-6,-1.5,2,50);flowers(K,6,8,-1.5,2,50,3);flowers(K,-3.8,-2.2,-2.5,3.5,40,5);flowers(K,2.2,3.8,-2.5,3.5,40,6);grass(K,-9,9,-4,3,260,3)
    road(K,-40,40,-8.6,5.);n=0
    for q,yaw in((17,0),(-14.5,PI)):
        for i in range(7):house(K,-27+i*9,q+r.uniform(-1,1),yaw,r.uniform(6,7.4),5,2+(i+n)%2,seed=i+3+n,balcony=False)
        n+=3
    [tree(K,-24+i*8.5,12.5+(i%2)*1.5,1.2,i+9) for i in range(7)];[lamp_post(K,x,-5.6,lit=False) for x in(-8,8)]
    far_town(K,44,18);hills(K,64,12);R=((-13,17,13,1.5),(11,20,15.5,1.8),(0,30,19,2.6),(-7,14,10.4,.75),(8.5,13,11.2,.8),(16,9,12,1.3),(-17,7,15,1.4),(3,-15,12,1.2),(-10,-17,14,1.6),(-22,40,24,3.6),(20,46,27,4.),(-2,-46,25,3.6))
    [cloud(K,x,y,z,s,i) for i,(x,y,z,s) in enumerate(R)];return K
