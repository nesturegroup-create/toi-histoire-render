"""Living hair: the feeling of a person drawn as something that grows on the head. In a pose: 'baal':baal('jwalamukhi',t).
kinds: jwalamukhi (anger), badal (sadness, rain), phool (love), disco (secret joy), bijli (shock), dhanak (happiness, rainbow), chaand (sleepy, night sky), jelly (fear), siren (a lie). k = strength 0..1"""
import math,cairo,numpy as np
from .toon import hx,INK
S=math.sin;C=math.cos
def baal(kind,t=0.,k=1.):
    def f(p,T):
        c=p.c;R=T['HR'];x,y=T['hc'];L=p.lw;tilt=T['q'].get('head',(0,0,0))[2]+T['q'].get('side',0.);c.save();c.translate(x,y);c.rotate(tilt);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_cap(cairo.LINE_CAP_ROUND)
        def shape(pts,col,w=1.,sm=True):
            p.path([(a*R,b*R) for a,b in pts],sm,True);c.set_source_rgb(*hx(col));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(L*w);c.stroke() if w else c.new_path()
        def dot(a,b,r,col,w=1.,al=1.):
            c.new_path();c.arc(a*R,b*R,max(r*R,.1),0,7);c.set_source_rgba(*hx(col),al);c.fill_preserve() if w else c.fill()
            if w:c.set_source_rgb(*INK);c.set_line_width(L*w);c.stroke()
        def puffs(L_,col,hi):
            for a,b,r in L_:c.new_path();c.arc(a*R,b*R,r*R+L*.55,0,7);c.set_source_rgb(*INK);c.fill()
            for a,b,r in L_:c.new_path();c.arc(a*R,b*R,r*R-L*.45,0,7);c.set_source_rgb(*hx(col));c.fill()
            for a,b,r in L_:c.new_path();c.arc((a-.10*r)*R,(b-.22*r)*R,r*R*.62,0,7);c.set_source_rgba(*hx(hi),.75);c.fill()
        cap=lambda e=.42,n=15,o=1.03:[(S(a)*o,-C(a)*o) for a in np.linspace(-1.12,1.12,n)]
        if kind=='jwalamukhi':
            for i in range(9):              # smoke
                u=(t*.75+i/9)%1;a=S(i*2.4)*.35*u+.10*S(t*2+i);dot(a*1.6,-2.05-1.35*u*k,(.16+.34*u)*k,('#6d6480','#8d849e')[i%2],0,.75*(1-u))
            for i in range(16):             # lava bombs
                u=(t*1.25+i*.137)%1;vx=(S(i*4.1))*2.1;yy=-2.0-2.9*u*k+3.6*u*u;dot(vx*u,yy,(.10+.07*(i%3==0))*(1-.35*u)*k,('#ff5a1f','#ffc21a')[i%2],.7)
            g=S(t*23)*.02;shape([(-1.02,-.36),(-.80,-.80),(-.52,-1.42),(-.34+g,-2.0),(-.12,-1.90),(.12,-1.92),(.34+g,-2.0),(.52,-1.42),(.80,-.80),(1.02,-.36),(.55,-.52),(0,-.60),(-.55,-.52)],'#7a3f2c')
            for a,b in((-.62,-.95),(.60,-1.05),(-.40,-1.5)):c.new_path();c.move_to(a*R,b*R);c.line_to((a+.16)*R,(b+.10)*R);c.set_source_rgba(*hx('#4d2320'),.8);c.set_line_width(L);c.stroke()
            q=.12*S(t*6);shape([(-.36,-1.98),(-.16,-2.14-.1*k),(.02,-2.02),(.20,-2.16-.1*k),(.36,-1.98),(.40,-1.5+q),(.30,-1.28+q),(.20,-1.52),(.08,-1.02-q),(-.05,-.92-q),(-.12,-1.42),(-.24,-1.62),(-.34,-1.36+q*.5),(-.42,-1.55)],'#ff5a1f');shape([(-.24,-1.98),(0,-2.06),(.24,-1.98),(.16,-1.72),(.02,-1.30),(-.08,-1.72)],'#ffc21a',0)
        elif kind in('badal','bijli'):
            dark=kind=='bijli';n=11
            for i in range(n):
                u=(t*1.5+i*.31)%1;a=-1.25+2.5*((i*.618)%1);yy=-.75+2.1*u
                if not dark and k>.15 and abs(a)>.98-.0*u:c.new_path();c.move_to(a*R,(yy-.14)*R);c.curve_to((a+.09)*R,yy*R,(a+.07)*R,(yy+.09)*R,a*R,(yy+.09)*R);c.curve_to((a-.07)*R,(yy+.09)*R,(a-.09)*R,yy*R,a*R,(yy-.14)*R);c.set_source_rgb(*hx('#7cc6ff'));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(L*.6);c.stroke()
            if dark:
                for sg in(-1,1):
                    if (t*3+sg*.25)%1<.6:shape([(sg*1.0,-.62),(sg*1.42,-.10),(sg*1.20,-.08),(sg*1.5,.5),(sg*.98,-.02),(sg*1.16,-.06)],'#ffd23a',.8,False)
            b=.03*S(t*2.4);puffs([(-.92,-.58,.36),(.92,-.58,.36),(-.55,-.98+b,.48),(.55,-1.0-b,.50),(0,-1.20+b,.60),(-.28,-.74,.34),(.30,-.74,.34)],'#54506e' if dark else '#8f9bbd','#7a7596' if dark else '#c3cce6')
        elif kind=='phool':
            b=.02*S(t*3);puffs([(-.90,-.45,.30),(.90,-.45,.30),(-.70,-.82,.38),(.70,-.82,.38),(-.28,-1.05+b,.44),(.30,-1.06-b,.44),(0,-1.30,.34)],'#3f9a2f','#6cc93a')
            for i,(a,b_,r,col) in enumerate(((-.86,-.60,.26,'#ff5d8f'),(-.40,-1.02,.32,'#ffd23a'),(.12,-1.36,.34,'#ff5d8f'),(.56,-.98,.31,'#b06bff'),(.92,-.52,.25,'#ff8a2a'),(.08,-.86,.24,'#ffffff'),(-.62,-1.36,.22,'#ff8a2a'),(.72,-1.36,.24,'#ffffff'))):
                g=1-math.exp(-7*max(0,k*1.25-i*.10))*C(max(0,k*1.25-i*.1)*11) if k*1.25>i*.10 else 0
                if g<=.02:continue
                r*=g;w=t*.8*(-1)**i
                for q in range(6):dot(a+C(w+q*1.047)*r*.60,b_+S(w+q*1.047)*r*.60,r*.42,col,.8)
                dot(a,b_,r*.36,'#ffc21a' if col!='#ffd23a' else '#d9763c',.7)
            for i in range(3):              # hearts
                u=(t*.6+i/3)%1;a=(-.9,.2,1.1)[i]+.12*S(t*3+i);yy=-1.5-1.1*u;z=.17*(1-u*.5)*k;c.new_path();c.move_to(a*R,(yy+z)*R);c.curve_to((a-1.5*z)*R,yy*R,(a-.8*z)*R,(yy-1.1*z)*R,a*R,(yy-.35*z)*R);c.curve_to((a+.8*z)*R,(yy-1.1*z)*R,(a+1.5*z)*R,yy*R,a*R,(yy+z)*R);c.set_source_rgba(*hx('#ff3868'),1-u**3);c.fill_preserve();c.set_source_rgba(*INK,1-u**3);c.set_line_width(L*.7);c.stroke()
        elif kind=='disco':
            for i in range(9):              # rays
                a=-math.pi/2+(i-4)*.36+.18*S(t*3);z=(.35,.55)[i%2];c.new_path();c.move_to(0,-1.7*R);c.line_to(C(a-.07)*4.2*R,(-1.7+S(a-.07)*4.2)*R);c.line_to(C(a+.07)*4.2*R,(-1.7+S(a+.07)*4.2)*R);c.close_path();c.set_source_rgba(*hx(('#ff4f9a','#3fd0ff','#ffe14a','#7bff6a')[(i+int(t*6))%4]),z*.55*k);c.fill()
            shape([(-.55,-.80),(-.40,-.98),(.40,-.98),(.55,-.80),(.30,-.90),(-.30,-.90)],'#4a4668');dot(0,-1.74,.82,'#b9c4e6')
            c.save();c.new_path();c.arc(0,-1.74*R,.82*R-L*.4,0,7);c.clip()
            for j in range(-3,4):
                for i in range(-4,5):
                    yy=S(j*.42)*.82;rr=C(j*.42)*.82;a0=i*.40+(t*1.4%.40);a1=a0+.36
                    if abs(a0)<1.5:q=[(S(a0)*rr,yy-.125),(S(min(a1,1.55))*rr,yy-.125),(S(min(a1,1.55))*rr,yy+.125),(S(a0)*rr,yy+.125)];c.new_path();[(c.line_to if n else c.move_to)(u*R,(v-1.74)*R) for n,(u,v) in enumerate(q)];c.close_path();c.set_source_rgb(*hx(('#e8eeff','#ff7ab8','#7fe0ff','#ffe98a','#9aa7d6','#c9a6ff')[(i*5+j*3+int(t*8))%6]));c.fill()
            c.restore();dot(0,-1.74,.82,'#ffffff',1,0.)
            for i in range(4):a=i*1.6+t*2;z=.13*abs(S(t*7+i));X,Y=C(a)*1.15,-1.74+S(a)*.98;c.new_path();[(c.line_to if n else c.move_to)((X+C(n*math.pi/4)*z*(1 if n%2==0 else .3))*R,(Y+S(n*math.pi/4)*z*(1 if n%2==0 else .3))*R) for n in range(8)];c.close_path();c.set_source_rgb(1,1,.85);c.fill()
        elif kind=='chaand':                # sleepy: night sky with a moon
            b=.03*S(t*2.);puffs([(-.92,-.50,.34),(.92,-.50,.34),(-.58,-.95+b,.46),(.58,-.96-b,.46),(0,-1.16+b,.56),(0,-.72,.36)],'#2c3a86','#4a5cc0')
            c.new_path();c.arc(.10*R,-1.72*R,.46*R,-1.9,1.35);c.arc_negative(-.12*R,-1.80*R,.44*R,1.05,-1.35);c.close_path();c.set_source_rgb(*hx('#ffe27a'));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(L);c.stroke()
            for n,(a,e) in enumerate(((-.62,-1.02),(.55,-1.05),(-.15,-.92),(.95,-1.55),(-.85,-1.62),(.25,-1.30))):
                z=.13*(.6+.4*S(t*4+n*2));c.new_path();[(c.line_to if m else c.move_to)((a+C(m*math.pi/4)*z*(1 if m%2==0 else .35))*R,(e+S(m*math.pi/4)*z*(1 if m%2==0 else .35))*R) for m in range(8)];c.close_path();c.set_source_rgb(*hx('#fff3b0'));c.fill()
        elif kind=='jelly':                 # fear: wobbling jelly
            w=.09*k*S(t*31);v=.05*k*S(t*27+1);shape([(-1.02,-.30),(-1.00+w*.4,-.85),(-.80+w,-1.42+v),(-.40+w*1.3,-1.66+v),(.0+w*1.5,-1.60+v),(.42+w*1.3,-1.68-v),(.82+w,-1.42-v),(1.00+w*.4,-.85),(1.02,-.30),(.55,-.50),(0,-.58),(-.55,-.50)],'#5fd06a')
            shape([(-.72+w,-1.20+v),(-.60+w,-1.38+v),(-.30+w*1.2,-1.46+v),(-.42+w,-1.26+v),(-.60+w,-1.02)],'#c6f7c0',0);[dot(a+w*(.4-b_),b_,.06,'#c6f7c0',0,.8) for a,b_ in((.35,-1.1),(.60,-.85),(-.15,-.85))];dot(w*1.6,-1.74+v,.17,'#e5383b')
        elif kind=='siren':                 # a lie: alarm light
            a=t*9;f=(.5+.5*S(a))
            for sg in(-1,1):
                th=a*.6+(math.pi if sg<0 else 0);z=C(th);c.new_path();c.move_to(0,-1.35*R);c.line_to(z*5*R,(-1.35-1.1)*R);c.line_to(z*5*R,(-1.35+.9)*R);c.close_path();c.set_source_rgba(1,.15,.12,.34*k*abs(z));c.fill()
            shape([(-.62,-.72),(-.58,-1.02),(.58,-1.02),(.62,-.72),(.30,-.86),(-.30,-.86)],'#4a4668');shape([(-.46,-1.02),(-.44,-1.50),(-.22,-1.80),(.22,-1.80),(.44,-1.50),(.46,-1.02)],('#ff2d2d','#ff7a6a')[f>.5]);z=S(a*.6)*.26;shape([(z-.13,-1.08),(z-.13,-1.55),(z+.13,-1.55),(z+.13,-1.08)],'#fff1a8',0)
            for i in range(5):
                u=-math.pi/2+(i-2)*.52;r0,r1=1.02,1.02+.28*(.5+.5*f);c.new_path();c.move_to(C(u)*r0*.75*R,(-1.35+S(u)*r0*.75)*R);c.line_to(C(u)*r1*R,(-1.35+S(u)*r1)*R);c.set_source_rgb(*INK);c.set_line_width(L*2.6);c.stroke_preserve();c.set_source_rgb(*hx('#ffd23a'));c.set_line_width(L*1.2);c.stroke()
        elif kind=='dhanak':
            z=min(1,k*1.3);c.set_line_cap(cairo.LINE_CAP_BUTT)
            for i,col in enumerate(('#e5383b','#ff8a2a','#ffd23a','#57b53a','#2f9de0','#8a4bd0')):c.new_path();c.arc(0,-.62*R,(1.62-.12*i)*R,math.pi,math.pi+math.pi*z);c.set_line_width(.125*R);c.set_source_rgb(*hx(col));c.stroke()
            for q in(1.68,.96):c.new_path();c.arc(0,-.62*R,q*R,math.pi,math.pi+math.pi*z);c.set_line_width(L*.9);c.set_source_rgb(*INK);c.stroke()
            b=.02*S(t*3);puffs([(-1.22,-.55,.34),(1.22,-.55,.34),(-.85,-.72+b,.36),(.85,-.72-b,.36),(-.40,-.95,.34),(.40,-.95,.34),(0,-1.02,.36)],'#ffffff','#ffffff')
        c.restore()
    return f
