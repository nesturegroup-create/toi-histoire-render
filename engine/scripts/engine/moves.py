"""Body language. Each function returns a pose for Toon.draw; mix with blend(a,b,k) or change parts with {**pose,'lean':.2}.
Hands: p = own right, forward, up from the ground (metres, person of size 1), or from='chest'/'head' to measure from there."""
import math,numpy as np
from .toon import V
S=math.sin;C=math.cos
def E3(x):x=min(max(x,0.),1.);return x*x*(3-2*x)
def out(x,p=3):return 1-(1-min(max(x,0.),1.))**p
def inn(x,p=3):return min(max(x,0.),1.)**p
def back(x,s=1.9):x=min(max(x,0.),1.)-1;return x*x*((s+1)*x+s)+1
def bounce(x,n=2.5,d=5.):return 1-math.exp(-d*max(x,0))*C(max(x,0)*n*2*math.pi)
def key(t,ks):
    """[(time,value,ease)] ; value: number, vector or None"""
    if t<=ks[0][0]:return np.asarray(ks[0][1],float)
    for a,b in zip(ks,ks[1:]):
        if t<=b[0]:f=(b[2] if len(b)>2 else E3)((t-a[0])/(b[0]-a[0]));return np.asarray(a[1],float)*(1-f)+np.asarray(b[1],float)*f
    return np.asarray(ks[-1][1],float)
def noise(t,s=0.,f=1.):return S(t*f*6.1+s*1.7)*.5+S(t*f*9.7+s*3.1)*.3+S(t*f*15.3+s*5.3)*.2
DEF=dict(hip=(0,0,0),lean=0.,side=0.,twist=0.,head=(0,0,0),headoff=(0,0,0),squash=1.,roll=0.,tilt=0.)
RH=dict(R=(.285,.05,.635),L=(-.285,.05,.635));FT=dict(R=(.105,0,0),L=(-.105,0,0))
def blend(a,b,k):
    """pose between a and b"""
    if k<=0:return a
    if k>=1:return b
    o={}
    for q in set(a)|set(b):
        x,y=a.get(q,DEF.get(q)),b.get(q,DEF.get(q))
        if q in('hR','hL','fR','fL'):
            x,y=x or {},y or {};d=dict(y if k>.5 else x)
            if q[0]=='h' and x.get('from')==y.get('from') and 'world' not in x and 'world' not in y:d['p']=tuple(V(*(x.get('p') or RH[q[1]]))*(1-k)+V(*(y.get('p') or RH[q[1]]))*k) if not (x.get('from') and not(x.get('p') and y.get('p'))) else d.get('p')
            if q[0]=='f':d['p']=tuple(V(*x.get('p',FT[q[1]]))*(1-k)+V(*y.get('p',FT[q[1]]))*k)
            o[q]=d
        elif x is None or y is None or callable(x) or isinstance(x,str):o[q]=y if k>.5 else x
        else:o[q]=x*(1-k)+y*k if not isinstance(x,(tuple,list)) and not isinstance(y,(tuple,list)) else tuple(V(*x)*(1-k)+V(*y)*k)
    return o
def khada(t=0.,s=0.):
    """stands and breathes"""
    b=S(t*2.2+s);return dict(hip=(.006*S(t*.9+s),0,-.004-.004*b),squash=1+.006*b,head=(.03*S(t*.7+s),0,.02*S(t*.8+s)),string=.3*S(t*2.+s))
def chal(ph,k=1.,arm=1.):
    """walk; ph grows by 1 for every two steps (about 1.0 per second)"""
    a=ph*2*math.pi;ft=lambda q:dict(p=(0,.20*k*C(q),max(0,.085*k*-S(q))),pitch=.45*k*max(0,-S(q-.9))-.30*k*max(0,C(q))*(S(q)<.3));l,r=ft(a),ft(a+math.pi)
    l['p'],r['p']=(-.085,*l['p'][1:]),(.085,*r['p'][1:]);sw=.20*k*arm;return dict(hip=(.012*S(a),0,-.020-.022*C(2*a)),lean=.06*k,twist=.13*k*C(a),side=.02*S(a),head=(0,-.02,.05*S(a)),fL=l,fR=r,hL=dict(p=(-.27,-sw*C(a)+.04,.66+.03*abs(C(a)))),hR=dict(p=(.27,sw*C(a)+.04,.66+.03*abs(C(a)))),squash=1+.022*C(2*a),string=S(a))
def bhaag(ph,k=1.):
    """run"""
    a=ph*2*math.pi;ft=lambda q:dict(p=(0,.34*k*C(q),max(0,.24*k*(.35-S(q))*(S(q)<.35))),pitch=1.0*max(0,-S(q-.7)));l,r=ft(a),ft(a+math.pi);l['p'],r['p']=(-.07,*l['p'][1:]),(.07,*r['p'][1:]);h=lambda sg,q:dict(p=(sg*.20,.16+.24*C(q),.98+.10*C(q)),hand='fist',pole=(sg*.4,-1,-.3))
    return dict(hip=(0,0,.0+.045*abs(S(a))),lean=.30*k,twist=.28*C(a),head=(0,.16,0),fL=l,fR=r,hL=h(-1,a+math.pi),hR=h(1,a),squash=1+.04*S(2*a),string=1.2*S(2*a))
def baitha(t=0.,z=.32,mez=None):
    """sits on something z high, knees forward. mez = height of a table to rest the hands on (then also set 'desk':1)"""
    if mez:q=baitha(t,z);q.update(desk=1,hL=dict(p=(-.17,.36,mez+.04),hand='flat',dir=(.7,.6,0)),hR=dict(p=(.17,.36,mez+.04),hand='flat',dir=(-.7,.6,0)));return q
    b=S(t*2.);d=z+.06-.62;return dict(hip=(0,0,d),lean=.05+.01*b,fL=dict(p=(-.10,.27,0)),fR=dict(p=(.10,.27,0)),hL=dict(p=(-.15,.25,z+.20),hand='flat'),hR=dict(p=(.15,.25,z+.20),hand='flat'),squash=1+.006*b,skirt=.6)
def zameen(t=0.):
    """sits on the ground, legs out"""
    b=S(t*2.);return dict(hip=(0,0,-.52),lean=-.08,fL=dict(p=(-.13,.50,.02),pitch=-1.1),fR=dict(p=(.13,.46,.02),pitch=-1.1),hL=dict(p=(-.30,-.06,.10),hand='flat'),hR=dict(p=(.30,-.06,.10),hand='flat'),squash=1+.006*b)
def leta(t=0.):
    """lies on the back (head toward the back of the heading)"""
    return dict(tilt=-1.53,pivot=(0,0,.12),squash=1+.008*S(t*1.6),head=(1.0,0,0),hL=dict(p=(-.26,.10,.72)),hR=dict(p=(.26,.10,.72)))
def ishara(d=(0,1,0),side='R',t=0.,k=1.):
    """points along d (own axes)"""
    d=V(*d);d=d/np.linalg.norm(d);sg=1 if side=='R' else -1;q=khada(t);p=V(sg*.20,0,1.02)+d*.36*k;q['h'+side]=dict(p=tuple(p),hand='point',dir=tuple(d));q['lean']=.05*d[1];return q
def haath_hilao(t=0.,side='R'):
    """waves"""
    sg=1 if side=='R' else -1;q=khada(t);a=S(t*13)*.35;q['h'+side]=dict(p=(sg*(.40+.05*S(t*13)),.12,1.30),hand='open',dir=(sg*.2+a*.6,0,1));q['side']=-.04*sg;return q
def kamar(t=0.):
    """hands on hips"""
    q=khada(t);[q.update({'h'+k:dict(p=(sg*.235,.05,.74),hand='fist',dir=(-sg,.2,-.2),pole=(sg,-.3,.1))}) for k,sg in(('L',-1),('R',1))];return q
def haath_baandh(t=0.):
    """arms folded"""
    q=khada(t);q['hL']=dict(p=(.13,.21,.90),hand='rest',dir=(1,.1,.15),pole=(-1,.2,-.6),z='top');q['hR']=dict(p=(-.13,.23,.86),hand='rest',dir=(-1,.1,.15),pole=(1,.2,-.6),z='top');q['lean']=-.05;return q
def soch(t=0.):
    """hand on chin"""
    q=khada(t);q['hR']=dict(p=(.07,.30,1.04+.008*S(t*3)),hand='fist',dir=(-.3,.1,1),z='top');q['hL']=dict(p=(.10,.22,.84),hand='rest',dir=(1,0,.1));q['head']=(.12,-.05,.08);return q
def bol(t=0.,k=1.,s=0.):
    """talks with the hands"""
    q=khada(t,s);a,b=noise(t,1+s,.55),noise(t,4+s,.5);q['hR']=dict(p=(.26+.06*a*k,.24,.90+.12*b*k),hand='open' if b>-.2 else 'rest',dir=(.3+.3*a,.3,1.));q['hL']=dict(p=(-.27+.05*b*k,.20,.84+.10*a*k),hand='rest' if a>.1 else 'open',dir=(-.35,.3,.9));q['head']=(.10*a,.05*b,.07*noise(t,7+s,.45));q['lean']=.03*b;return q
def khushi(t=0.):
    """jumps with joy"""
    h=abs(S(t*5.2));q=khada(t);q.update(hip=(0,0,.26*h-.05*(1-h)),squash=1+.10*(h-.4),hL=dict(p=(-.34,.05,1.42+.26*h),hand='open',dir=(-.3,0,1)),hR=dict(p=(.34,.05,1.42+.26*h),hand='open',dir=(.3,0,1)),fL=dict(p=(-.11,-.05*h,.24*h),pitch=.5*h),fR=dict(p=(.11,.06*h,.20*h),pitch=.5*h));return q
def dar(t=0.):
    """shakes with fear"""
    j=.006*S(t*62);return dict(hip=(j,0,-.05),lean=-.10,head=(0,.05,j*3),headoff=(j,0,-.02),hL=dict(p=(-.13,.27,1.02),hand='fist',dir=(.3,.2,1),z='top'),hR=dict(p=(.13,.27,1.02),hand='fist',dir=(-.3,.2,1),z='top'),fL=dict(p=(-.06,.04,0),toe=.3),fR=dict(p=(.06,.04,0),toe=.3),squash=.97)
def chaunk(t):
    """a start: small jump back, then frozen"""
    k=out(t/.12,2);h=max(0,S(min(t/.28,1)*math.pi))*.14;return dict(hip=(0,-.05*k,h-.02),lean=-.20*k,squash=1+.14*math.exp(-9*t)*C(t*30),head=(0,.08*k,0),hL=dict(p=(-.36,.18,1.10),hand='stop',dir=(-.5,.2,1)),hR=dict(p=(.36,.18,1.10),hand='stop',dir=(.5,.2,1)),fL=dict(p=(-.15,.06,h)),fR=dict(p=(.15,-.04,h)))
def dhakka(t=0.,k=1.):
    """pushes something in front with all strength"""
    j=.010*noise(t,2,2.4)*k;return dict(hip=(j,-.10,-.14),lean=.55,head=(0,.30,0),hL=dict(p=(-.17,.50,.92+j),hand='stop',dir=(0,.4,1),z='top'),hR=dict(p=(.17,.50,.92-j),hand='stop',dir=(0,.4,1),z='top'),fL=dict(p=(-.11,-.62,0),pitch=.55),fR=dict(p=(.11,-.16,0)),squash=1+j)
def kheench(t=0.,k=1.):
    """pulls a rope toward itself, leaning back"""
    j=.012*noise(t,3,2.4)*k;return dict(hip=(j,-.10,-.16),lean=-.42,head=(0,-.12,0),hL=dict(p=(-.05,.42,.86+j),hand='fist',dir=(0,1,0),z='top'),hR=dict(p=(.06,.30,.86-j),hand='fist',dir=(0,1,0),z='top'),fL=dict(p=(-.13,.34,0),pitch=-.35),fR=dict(p=(.13,.02,0)))
def uthao(k,t=0.,z=1.62):
    """lifts from the ground (k=0) to over the head (k=1)"""
    j=.010*noise(t,2,2.2);h=key(k,[(0,.16),(.45,.80),(1,z)]);b=key(k,[(0,-.36),(.45,-.10),(1,0.)]);l=key(k,[(0,.95),(.45,.20),(1,-.04)]);y=key(k,[(0,.34),(.45,.30),(1,.03)]);return dict(hip=(0,-.10*(1-k),float(b)),lean=float(l),head=(0,float(-.25*(1-k))-.1*k,0),hL=dict(p=(-.26,float(y),float(h)+j),hand='flat',dir=(.35,.2,.9 if k>.5 else -.2),z='top'),hR=dict(p=(.26,float(y),float(h)-j),hand='flat',dir=(-.35,.2,.9 if k>.5 else -.2),z='top'),fL=dict(p=(-.17,0,0)),fR=dict(p=(.17,0,0)))
def pakad(p=(.0,.30,.86),t=0.,two=True,hand='hold'):
    """holds something in front at p"""
    q=khada(t);x,y,z=p;q['hR']=dict(p=(x+(.09 if two else 0),y,z),hand=hand,dir=(-.5,.3,.5) if two else(0,.4,1),z='top')
    if two:q['hL']=dict(p=(x-.09,y,z),hand=hand,dir=(.5,.3,.5),z='top')
    return q
def phone(t=0.):
    """looks at a phone in the right hand"""
    q=khada(t);q.update(hR=dict(p=(.06,.30,.93),hand='hold',dir=(-.25,.2,1),z='top'),hL=dict(p=(-.20,.12,.72)),head=(-.05,-.20,.04));return q
def likho(t=0.,z=.62):
    """writes at a table z high (use with baitha)"""
    q=baitha(t);q.update(lean=.24,head=(0,-.22,.05),hR=dict(p=(.10+.03*S(t*9),.34,z+.05),hand='hold',dir=(-.4,.7,-.2),z='top'),hL=dict(p=(-.16,.34,z+.03),hand='flat',dir=(.7,.6,0),z='top'));return q
def so(t=0.):
    """dozes sitting, head sinking"""
    n=S(t*1.4);return {**baitha(t),'lean':.18+.05*n,'head':(.05,-.42-.08*n,.14),'headoff':(.02,.05,-.03)}
def mukka(k,t=0.):
    """punch: k 0 wind-up .. 1 full stretch"""
    f=inn(k,2.2);return dict(hip=(0,-.06+.18*f,-.06),lean=-.12+.42*f,twist=-.55+1.05*f,head=(.3*(1-f),.05,0),hR=dict(p=(float(.26-.22*f),float(-.12+.78*f),float(1.0+.06*f)),hand='fist',dir=(0,1,.05),big=1.12+.5*f,z='top' if f>.3 else None),hL=dict(p=(-.18,.22-.1*f,1.02),hand='fist',dir=(.2,.3,1)),fL=dict(p=(-.13,.24,0)),fR=dict(p=(.13,-.26,0),pitch=.4*f))
def udo(t,spin=0.):
    """thrown through the air"""
    return dict(tilt=-.7,roll=spin,pivot=(0,0,.9),lean=-.35,head=(0,.25,0),hL=dict(p=(-.42,.30,1.25+.05*S(t*20)),hand='open',dir=(-.6,.6,.6)),hR=dict(p=(.42,.30,1.20-.05*S(t*20)),hand='open',dir=(.6,.6,.6)),fL=dict(p=(-.18,.42,.30),pitch=-.6),fR=dict(p=(.18,.36,.20),pitch=-.6))
def naach(t=0.):
    """little victory dance"""
    a=t*7.;return dict(hip=(.07*S(a),0,-.05-.03*abs(S(a))),side=.16*S(a),twist=.25*C(a),head=(.1*S(a),0,-.18*S(a)),squash=1-.04*abs(S(a)),hL=dict(p=(-.33,.12,1.12+.22*S(a)),hand='fist',dir=(0,0,1)),hR=dict(p=(.33,.12,1.12-.22*S(a)),hand='fist',dir=(0,0,1)),fL=dict(p=(-.15,0,.05*max(0,S(a)))),fR=dict(p=(.15,0,.05*max(0,-S(a)))),string=S(a*2))
def sir_pakad(t=0.):
    """hands on the head in despair"""
    q=khada(t);[q.update({'h'+k:dict(p=(sg*.26,.12,.16),**{'from':'head'},hand='flat',dir=(-sg*.6,.1,.9),z='top',pole=(sg,-.2,.3))}) for k,sg in(('L',-1),('R',1))];q['head']=(.05*S(t*9),.0,.04*S(t*9));return q
def namaste(t=0.):
    q=khada(t);q.update(lean=.12,head=(0,-.14,0),hL=dict(p=(-.022,.28,.98),hand='flat',dir=(.12,.1,1),z='top'),hR=dict(p=(.022,.28,.98),hand='flat',dir=(-.12,.1,1),z='top'));return q
def taali(t=0.):
    k=abs(S(t*11));q=khada(t);q.update(hL=dict(p=(-.03-.11*k,.30,.98),hand='flat',dir=(.2,.4,1),z='top'),hR=dict(p=(.03+.11*k,.30,.98),hand='flat',dir=(-.2,.4,1),z='top'));return q
