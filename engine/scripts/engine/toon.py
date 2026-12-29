"""The cast: flat ink-line people with ball heads, posed on a small 3D skeleton and drawn through the film camera.
Local axes of a person: x = own right, y = forward, z = up, metres, feet at 0. heading 0 looks along +y of the place."""
import math,cairo,numpy as np
INK=(.135,.02,.40);SKIN=(.945,.905,.965)
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5)) if isinstance(h,str) else tuple(h)
mixc=lambda a,b,k:tuple(x*(1-k)+y*k for x,y in zip(a,b))
dk=lambda c,k=.3:mixc(c,(.06,.0,.22),k)
lt=lambda c,k=.3:mixc(c,(1,1,1),k)
V=lambda *a:np.array(a,float)
nz=lambda v:v/(np.linalg.norm(v)+1e-9)
def Rz(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def Rx(a):c,s=math.cos(a),math.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def ik(a,t,l1,l2,pole):
    """elbow or knee between a and t. Returns joint and end; reaches a little further than real arms do"""
    d=t-a;L=np.linalg.norm(d);m=l1+l2
    if L>m*.999:k=min(L/m,1.35);l1*=k*1.001;l2*=k*1.001;L=min(L,l1+l2);t=a+nz(d)*L
    u=nz(t-a);L=max(L,abs(l1-l2)+1e-3);x=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(l1*l1-x*x,0));p=np.asarray(pole,float);p=p-(p@u)*u;return a+u*x+nz(p)*h,t
# ------------------------------------------------------------------ pen
class Pen:
    def __init__(s,W,H,lw):s.sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);s.c=c=cairo.Context(s.sf);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);s.lw=lw;s.ink=INK
    def line(s,pts,w,col=None,a=1.,smooth=True,close=False):
        c=s.c;s.path(pts,smooth,close);c.set_line_width(w);c.set_source_rgba(*(col or s.ink),a);c.stroke()
    def path(s,pts,smooth=True,close=False):
        c=s.c;p=[tuple(q) for q in pts];n=len(p);c.new_path()
        if n<3 or not smooth:c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];(c.close_path() if close else None);return
        g=(lambda i:p[i%n]) if close else (lambda i:p[min(max(i,0),n-1)]);c.move_to(*p[0])
        for i in range(n if close else n-1):
            a,b,d,e=g(i-1),g(i),g(i+1),g(i+2);c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
        if close:c.close_path()
    def poly(s,pts,col,line=1.,smooth=False,shade=None,deco=None):
        """filled outline shape. shade(ctx) and deco(ctx) are drawn inside it"""
        c=s.c;s.path(pts,smooth,True);c.set_source_rgb(*col);c.fill_preserve()
        if shade or deco:
            q=c.copy_path();c.save();c.clip()
            for f in(shade,deco):
                if f:c.save();f(c);c.restore()
            c.restore();c.new_path();c.append_path(q)
        if line:c.set_source_rgb(*s.ink);c.set_line_width(s.lw*line*2 if False else s.lw*line);c.stroke()
        else:c.new_path()
    def ell(s,x,y,a,b,col,line=1.,rot=0.,al=1.):
        c=s.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(max(a,.01),max(b,.01));c.arc(0,0,1,0,2*math.pi);c.restore()
        if col:c.set_source_rgba(*col,al);(c.fill_preserve() if line else c.fill())
        if line:c.set_source_rgb(*s.ink);c.set_line_width(s.lw*line);c.stroke()
    def limb(s,pts,w,col,end='round',hl=1.,dark=1.,sm=False,deco=None,line=1.):
        """thick sleeve or leg along points, with the ink edge, a shine strip and a dark side"""
        c=s.c;L=s.lw*line;cap={'round':cairo.LINE_CAP_ROUND,'butt':cairo.LINE_CAP_BUTT}[end];c.set_line_cap(cap);pts=np.asarray(pts,float)
        if end=='butt':d=nz(pts[-1]-pts[-2]);P2=np.r_[pts[:-1],[pts[-1]+d*L*.5]];d0=nz(pts[0]-pts[1]);P2[0]=P2[0]+d0*L*.5
        else:P2=pts
        s.path(P2,sm);c.set_line_width(w+L);c.set_source_rgb(*s.ink);c.stroke();s.path(pts,sm);c.set_line_width(max(w-L,1));c.set_source_rgb(*col);c.stroke()
        t=np.gradient(pts,axis=0);n=np.stack([-t[:,1],t[:,0]],1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;n*=np.where(n[:,:1]>0,1,-1)
        def cut(a,b):q=pts.copy();d=nz(q[1]-q[0]);e=nz(q[-1]-q[-2]);l=np.linalg.norm(q[1]-q[0]);q[0]=q[0]+d*min(w*a,l*.6);l=np.linalg.norm(q[-1]-q[-2]);q[-1]=q[-1]-e*min(w*b,l*.6);return q
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        if dark:s.path(cut(.12,.12)+n*w*.27,sm);c.set_line_width(w*.24);c.set_source_rgba(*dk(col,.42),.40*dark);c.stroke()
        if hl:s.path(cut(.25,.35)-n*w*.12,sm);c.set_line_width(w*.26);c.set_source_rgba(*lt(col,.38),.55*hl);c.stroke()
        if deco:deco(pts,w)
    def array(s):s.sf.flush();h,w=s.sf.get_height(),s.sf.get_width();return np.ndarray((h,w,4),np.uint8,s.sf.get_data())
# ------------------------------------------------------------------ faces
MOOD=dict(                                           # eyes, brow height, brow tilt (+ = angry), mouth, extras
 normal=dict(eyes='dot',brow=(0,-.10),mouth='line'),khush=dict(eyes='dot',brow=(.05,-.14),mouth='smile'),hasna=dict(eyes='happy',brow=(.06,-.12),mouth='open',k=1.),ghamand=dict(eyes='half',brow=(.03,.10),brow2=(.10,-.28),mouth='smirk'),
 bore=dict(eyes='half',brow=(-.02,.0),mouth='flat'),gussa=dict(eyes='angry',brow=(-.10,.42),mouth='frown'),gusse_me_chillana=dict(eyes='angry',brow=(-.10,.45),mouth='shout',k=1.),hairan=dict(eyes='wide',brow=(.16,-.10),mouth='o',k=1.),dara=dict(eyes='wide',brow=(.12,-.42),mouth='wavy',sweat=1),
 dukhi=dict(eyes='dot',brow=(.04,-.40),mouth='frown'),rona=dict(eyes='cry',brow=(.04,-.45),mouth='shout',k=.7),dard=dict(eyes='squeeze',brow=(-.06,.36),mouth='grit',sweat=1),soch=dict(eyes='dot',brow=(.0,.10),brow2=(.12,-.20),mouth='side',look=(.5,-.6)),
 pyaar=dict(eyes='heart',brow=(.08,-.15),mouth='open',k=.8,blush=1),sharm=dict(eyes='dot',brow=(.04,-.25),mouth='smile',blush=1),thaka=dict(eyes='half',brow=(.0,-.35),mouth='flat',bags=1),neend=dict(eyes='closed',brow=(.02,-.10),mouth='o',k=.35),shaitan=dict(eyes='half',brow=(-.06,.34),mouth='grin'),chamak=dict(eyes='star',brow=(.10,-.15),mouth='open',k=1.),shant=dict(eyes='closed',brow=(.03,-.08),mouth='smile'),bol=dict(eyes='dot',brow=(.03,-.12),mouth='talk',k=.6))
def face(mood='normal',**k):
    """a face: a mood plus your own changes, e.g. face('khush',look=(.6,0),k=.5)"""
    return {**MOOD[mood],**k}
def draw_eye(p,kind,sg,R,look,lash,blink=0.,o=1.):
    """eye at the origin, unit = head radius pixels R, y down"""
    c=p.c;L=.030*R;ink=p.ink;w,h=.150*R,.205*R;lx,ly=look[0]*.05*R,look[1]*.05*R
    if blink>.75:kind='closed'
    def dots(k=1.,g=(1,1,1)):
        for dx,dy,r in((-.045,-.085,.040),(.050,.075,.020)):c.arc(dx*R+lx*.4,dy*R*k+ly*.4,r*R,0,7);c.set_source_rgb(*g);c.fill()
    if kind in('dot','cry','big'):
        c.save();c.translate(lx,ly);c.scale(w,h*(1-blink*.8));c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*ink);c.fill()
        c.set_line_width(L*1.5);c.move_to(sg*w*.55+lx,-h*.62+ly);c.curve_to(sg*w*.95+lx,-h*.62+ly,sg*w*1.12+lx,-h*.35+ly,sg*w*1.16+lx,-h*.10+ly);c.stroke()
        if lash:
            for a in(.2,.55):c.move_to(sg*w*(1.0+.1*a)+lx,-h*(.60-.45*a)+ly);c.line_to(sg*w*(1.42+.1*a)+lx,-h*(.86-.45*a)+ly);c.set_line_width(L);c.stroke()
        dots(1-blink*.8)
        if kind=='cry':
            c.save();c.translate(lx,ly+h*.62);c.scale(w*1.05,h*.34);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(.62,.86,1,.95);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(L*.7);c.stroke()
    elif kind in('half','angry'):
        t=.34*sg if kind=='angry' else .05*sg;y0=-h*.18;c.save();c.rotate(-t if kind=='angry' else t);c.rectangle(-w*2,y0,w*4,h*3);c.clip();c.save();c.translate(lx,h*.02+ly*.4);c.scale(w*.98,h*.80);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*ink);c.fill();c.arc(-.045*R+lx*1.2,h*.16,.026*R,0,7);c.set_source_rgba(1,1,1,.92);c.fill();c.restore()
        c.save();c.rotate(-t if kind=='angry' else t);c.set_source_rgb(*ink);c.set_line_width(L*2.1);c.move_to(-w*1.32,y0);c.line_to(w*1.32,y0);c.stroke();c.restore()
    elif kind=='wide':
        c.save();c.scale(w*1.22,h*1.16);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(L*1.25);c.stroke();c.arc(lx*1.6,ly*1.6,.062*R*o,0,7);c.fill()
    elif kind in('happy','closed','squeeze'):
        c.set_source_rgb(*ink);c.set_line_width(L*1.75)
        if kind=='happy':c.move_to(-w*1.05,h*.22);c.curve_to(-w*.7,-h*.62,w*.7,-h*.62,w*1.05,h*.22)
        elif kind=='closed':c.move_to(-w*1.05,-h*.02);c.curve_to(-w*.6,h*.42,w*.6,h*.42,w*1.05,-h*.02)
        else:c.move_to(sg*w*1.05,-h*.42);c.line_to(-sg*w*.75,0);c.line_to(sg*w*1.05,h*.42)
        c.stroke()
    elif kind in('heart','star'):
        c.save();c.scale(w*1.55,w*1.55)
        if kind=='heart':c.move_to(0,.75);c.curve_to(-1.3,-.15,-.75,-1.0,0,-.38);c.curve_to(.75,-1.0,1.3,-.15,0,.75);col=(1.,.22,.42)
        else:
            for i in range(10):a=-math.pi/2+i*math.pi/5;r=1. if i%2==0 else .45;(c.line_to if i else c.move_to)(math.cos(a)*r,math.sin(a)*r)
            col=(1.,.80,.15)
        c.close_path();c.restore();c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(L);c.stroke()
    elif kind=='spiral':
        c.set_source_rgb(*ink);c.set_line_width(L);[(c.line_to if i else c.move_to)(math.cos(i*.4)*i*.0062*R,math.sin(i*.4)*i*.0062*R) for i in range(32)];c.stroke()
    elif kind=='x':c.set_source_rgb(*ink);c.set_line_width(L*1.7);[(c.move_to(-w*.8*q,-h*.55),c.line_to(w*.8*q,h*.55)) for q in(-1,1)];c.stroke()
def draw_mouth(p,kind,R,k=1.):
    c=p.c;L=.030*R;ink=p.ink;c.set_source_rgb(*ink);c.set_line_width(L*1.75);T=(1.,.47,.55)
    if kind in('line','flat'):w=.075 if kind=='line' else .10;c.move_to(-w*R,0);c.line_to(w*R,0);c.stroke()
    elif kind=='smile':c.move_to(-.125*R,-.03*R);c.curve_to(-.07*R,.065*R,.07*R,.065*R,.125*R,-.03*R);c.stroke()
    elif kind=='smirk':c.move_to(-.11*R,.01*R);c.curve_to(-.02*R,.055*R,.07*R,.035*R,.135*R,-.045*R);c.stroke()
    elif kind=='frown':c.move_to(-.115*R,.045*R);c.curve_to(-.06*R,-.045*R,.06*R,-.045*R,.115*R,.045*R);c.stroke()
    elif kind=='side':c.move_to(-.02*R,.01*R);c.curve_to(.05*R,-.02*R,.09*R,-.02*R,.14*R,.015*R);c.stroke()
    elif kind=='wavy':
        c.move_to(-.16*R,0);[c.curve_to((-.16+.08*i+.027)*R,-.055*R*(-1)**i,(-.16+.08*i+.053)*R,-.055*R*(-1)**i,(-.16+.08*(i+1))*R,0) for i in range(4)];c.stroke()
    elif kind in('o','talk'):
        a,b=(.062,.085*k+.012) if kind=='o' else (.075+.02*k,.075*k+.010);c.save();c.scale(a*R,b*R);c.arc(0,0,1,0,7);c.restore();c.fill_preserve();c.set_line_width(L*.8);c.stroke()
        if b>.045:c.save();c.scale(a*R,b*R);c.arc(0,0,.93,0,7);c.clip();c.new_path();c.arc(0,.95,.62,0,7);c.set_source_rgb(*T);c.fill();c.restore()
    elif kind in('open','shout'):
        w,h=(.165,.06+.13*k) if kind=='open' else (.18,.07+.17*k)
        if kind=='open':c.move_to(-w*R,-.04*R);c.curve_to(-w*.4*R,-.015*R,w*.4*R,-.015*R,w*R,-.04*R);c.curve_to(w*.95*R,h*1.25*R,-w*.95*R,h*1.25*R,-w*R,-.04*R)
        else:c.move_to(-w*.72*R,-h*.45*R);c.curve_to(-w*.3*R,-h*.68*R,w*.3*R,-h*.68*R,w*.72*R,-h*.45*R);c.curve_to(w*1.15*R,h*.9*R,-w*1.15*R,h*.9*R,-w*.72*R,-h*.45*R)
        c.close_path();q=c.copy_path();c.fill_preserve();c.set_line_width(L);c.stroke();c.save();c.append_path(q);c.clip();c.save();c.translate(0,(h*.92 if kind=='open' else h*.75)*R);c.scale(w*.62*R,h*.50*R);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*T);c.fill();c.restore()
    elif kind in('grit','grin'):
        w,h=(.17,.075);c.move_to(-w*R,(-h if kind=='grit' else -.055)*R)
        if kind=='grit':c.curve_to(-w*.5*R,-h*1.15*R,w*.5*R,-h*1.15*R,w*R,-h*R);c.line_to(w*.92*R,h*R);c.curve_to(w*.5*R,h*1.1*R,-w*.5*R,h*1.1*R,-w*.92*R,h*R)
        else:c.curve_to(-w*.5*R,.02*R,w*.5*R,.02*R,w*R,-.055*R);c.curve_to(w*.8*R,h*1.9*R,-w*.8*R,h*1.9*R,-w*R,-.055*R)
        c.close_path();q=c.copy_path();c.set_source_rgb(1,1,1);c.fill();c.save();c.append_path(q);c.clip();c.set_source_rgb(*ink);c.set_line_width(L*.55);[(c.move_to(x*R,-.2*R),c.line_to(x*R,.3*R)) for x in(-.085,0,.085)];c.move_to(-.3*R,.012*R);c.line_to(.3*R,.012*R);c.stroke();c.restore();c.new_path();c.append_path(q);c.set_source_rgb(*ink);c.set_line_width(L*1.1);c.stroke()
    elif kind=='tongue':c.move_to(-.10*R,0);c.curve_to(0,.05*R,.05*R,.03*R,.11*R,-.04*R);c.stroke();c.save();c.translate(.06*R,.045*R);c.scale(.045*R,.06*R);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*T);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(L*.8);c.stroke()
# ------------------------------------------------------------------ hands
def draw_hand(p,x,y,ang,S,shape='rest',flip=1,col=SKIN,over=None):
    """ang: direction the fingers point (screen radians). S: pixels per metre. flip: thumb side. over(): draws a held thing between palm and fingers"""
    c=p.c;c.save();c.translate(x,y);c.rotate(ang);c.scale(1,flip);r=.056*S;lw=p.lw;w=.050*S
    def fin(x0,y0,a,l,ww=w):
        q=np.array([[x0*r,y0*r],[x0*r+math.cos(a)*l*r,y0*r+math.sin(a)*l*r]]);c.set_line_cap(cairo.LINE_CAP_ROUND)
        for wd,co in((ww+lw*.5,p.ink),(ww-lw*.9,col)):c.move_to(*q[0]);c.line_to(*q[1]);c.set_line_width(max(wd,.8));c.set_source_rgb(*co);c.stroke()
    def palm(px=.55,a=1.,b=.92):c.save();c.translate(px*r,0);c.scale(a*r,b*r);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(lw*.75);c.stroke()
    if shape in('rest','open','flat','stop'):
        sp={'rest':(-.16,.0,.16),'open':(-.50,-.04,.42),'flat':(-.05,.0,.05),'stop':(-.30,.0,.30)}[shape];l={'rest':1.05,'open':1.55,'flat':1.45,'stop':1.45}[shape]
        for i,(yy,a) in enumerate(zip((.62,0,-.62),(sp[2],sp[1],sp[0]))):fin(1.0,yy,a,l*(1,1.12,1)[i])
        if over:c.save();over(c,r);c.restore()
        palm();fin(.25,.85,{'rest':.75,'open':1.25,'flat':.9,'stop':1.1}[shape],1.05,w*1.02)
    elif shape in('fist','hold','thumb'):
        if over:c.save();over(c,r);c.restore()
        palm(.55,1.05,1.0);[fin(.75,yy,0,.62) for yy in(.62,.02,-.58)]
        if shape=='thumb':fin(.2,.75,1.57,1.35,w*1.05)
        else:fin(.15,.72,-.05 if shape=='fist' else .1,1.05,w*1.05)
    elif shape=='point':
        palm(.5,1.,.95);fin(.95,.55,0,1.75);[fin(.75,yy,0,.55) for yy in(-.02,-.58)];fin(.15,.80,.25,.9,w)
        if over:c.save();over(c,r);c.restore()
    elif shape=='peace':palm();fin(.95,.35,.28,1.7);fin(.95,-.20,-.22,1.7);fin(.85,-.68,0,.45);fin(.2,.72,-.5,.95,w)
    c.restore()
# ------------------------------------------------------------------ hair
def _strands(c,R,n,col,cx=0.,top=-1.05,a0=-1.25,a1=1.25,w=.018,al=.5,ln=1.):
    for i in range(n):
        a=a0+(a1-a0)*(i+.5)/n;x=math.sin(a)*R*1.0;y=-math.cos(a)*R*.55*ln;c.move_to(cx*R+x*.10,top*R*.98);c.curve_to(cx*R+x*.45,top*R*.92,x*.9,y-.22*R,x*1.02,y+.12*R)
    c.set_line_width(w*R);c.set_source_rgba(*col,al);c.stroke()
class Toon:
    """one person. Everything that makes them recognisable is set here once and never changes between shots."""
    def __init__(s,name='golu',size=1.,head=1.,wide=1.,hair='kuch_nahi',hair_col='#2a1a3e',top='hoodie',top_col='#ff9f1c',trim=None,inner='#ffffff',bottom='jeans',bottom_col='#1f5a6b',shoe='#ffffff',shoe_col='#2a8fa3',pattern=None,pat_col=None,lash=False,brow=1.,mooch=None,mooch_col=None,beard=None,glasses=None,hat=None,hat_col='#d6433b',acc=(),skin=None,age='jawan',badge=None):
        s.__dict__.update({k:v for k,v in locals().items() if k!='s'});s.col=hx(top_col);s.bot=hx(bottom_col);s.tr=hx(trim) if trim else lt(s.col,.55);s.inn=hx(inner);s.hc=hx(hair_col);s.sk=hx(skin) if skin else SKIN;s.pc=hx(pat_col) if pat_col else lt(s.col,.45);s.shc=hx(shoe);s.sh2=hx(shoe_col)
        s.short=top in('tshirt','shirt','frock','school','saree','jersey','kurti');s.armw=.138 if not s.short else .128
    # ---- skeleton
    def bones(s,q,pos,heading):
        k=s.size;HK=s.head*q.get('sir',1.);H=Rz(heading);O=V(*pos) if len(pos)>2 else V(*pos,0);sq=q.get('squash',1.);SQ=V(1/math.sqrt(sq),1/math.sqrt(sq),sq);roll=Ry(q.get('roll',0.))@Rx(-q.get('tilt',0.));piv=V(*q.get('pivot',(0,0,0)))
        w=lambda p:H@(roll@((np.asarray(p,float)-piv)*k*SQ)+piv*k)+O;hip=V(0,0,.62)+V(*q.get('hip',(0,0,0)));ln=q.get('lean',0.);sd=q.get('side',0.);tw=q.get('twist',0.);U=Rz(tw)@Ry(sd)@Rx(-ln);ch=hip+U@V(0,0,.44);hd=ch+Ry(sd*.6)@Rx(-ln*.6)@V(0,0,.335*(.55+.45*HK) if HK<1.4 else .031+.31*HK)+V(*q.get('headoff',(0,0,0)));J=dict(hip=w(hip),ch=w(ch),head=w(hd),kh=.31*k*HK,H=H@roll,U=U,k=k,w=w,q=q)
        for sd_,sg in(('L',-1),('R',1)):
            a=ch+U@V(sg*.200*s.wide,0,-.045);h=q.get('h'+sd_) or {};t=h.get('p')
            if t is None:t=a+U@V(sg*.075,.03,-.415)
            elif h.get('from')=='chest':t=ch+U@V(*t)
            elif h.get('from')=='head':t=hd+V(*t)
            t=np.asarray(t,float)
            if h.get('world') is not None:t=(roll.T@((H.T@(np.asarray(h['world'],float)-O))/1.)/k)/SQ
            e,t2=ik(a,t,.205,.215,U@V(*h.get('pole',(sg*.9,-.55,-.5))));J['a'+sd_]=[w(a),w(e),w(t2)];J['g'+sd_]=h;fp=q.get('f'+sd_,{});ft=V(*fp.get('p',(sg*.105,0,0)));hp=hip+Rz(tw*.4)@V(sg*.098*s.wide,0,.0);kn,ft2=ik(hp,ft+V(0,0,.085),.270,.270,Rz(fp.get('toe',0.)*.5)@V(*fp.get('pole',(sg*.10,1,.1))));J['l'+sd_]=[w(hp),w(kn),w(ft2)];J['t'+sd_]=(H@roll@Rz(-fp.get('toe',.12*sg))@Rx(fp.get('pitch',0.))@V(0,1,0));J['u'+sd_]=H@roll@Rz(-fp.get('toe',0))@Rx(fp.get('pitch',0.))@V(0,0,1)
        hy,hp_,hr=q.get('head',(0,0,0));J['Rh']=H@roll@Rz(-hy)@Rx(hp_)@Ry(hr);return J
    # ---- drawing
    def draw(s,p,C,q,f,pos,heading,only=None):
        """p: Pen, C: camera, q: pose, f: face"""
        J=s.bones(q,pos,heading);M=C['M'];eye=np.asarray(C['eye'],float)
        def P(v):a=M[:,:3]@v+M[:,3];return np.array([a[0]/a[2],a[1]/a[2]])
        dep=lambda v:float(M[2,:3]@v+M[2,3]);d0=max(dep(J['ch']),.05);S=C['F']/d0;k=J['k'];Sk=S*k;p.lw=max(1.15*C['W']/1280,.0125*S*(k**.6))*q.get('line',1.)*max(1.,q.get('sir',1.))**.45;c=p.c;s.S=S;s.J=J
        fw=M[2,:3].astype(float);rt=nz(np.cross(fw,(0,0,1)));up=np.cross(rt,fw);rv=lambda v:(float(v@rt),float(v@up),float(-(v@fw)))
        F_=J['H']@J['U']@V(0,1,0);b,_,a=rv(nz(F_));yaw=math.atan2(b,a);back=math.cos(yaw)<-.30;s.yaw=yaw
        HR=J['kh']*S*d0/max(dep(J['head']),.05);hc=P(J['head']);rx=lambda az,el:J['Rh']@V(math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el));ch,hp=P(J['ch']),P(J['hip']);ax=nz(hp-ch);nn=np.array([-ax[1],ax[0]]);nn=nn if nn[0]>0 else -nn
        s.HR,s.hcx=HR,hc;hby,_,hba=rv(J['Rh']@V(0,1,0));hyaw=math.atan2(hby,hba);h_=abs(hyaw);tg=h_ if h_<.80 else .80+.18*(h_-.80) if h_<2.0 else np.interp(h_,[2.0,2.6,3.2],[1.016,2.5,3.2]);dl=(tg-h_)*(1 if hyaw>0 else -1);J['Rh']=Rz(dl)@J['Rh'];hyaw+=dl;hback=math.cos(hyaw)<-.25
        T=dict(P=P,S=S,Sk=Sk,ch=ch,hp=hp,ax=ax,nn=nn,yaw=yaw,back=back,HR=HR,hc=hc,rv=rv,rx=rx,hyaw=hyaw,hback=hback,J=J,f=f,q=q)
        if not only:s.hair_back(p,T)
        arms=[]
        for sd in 'LR':
            A=J['a'+sd];m=dep((A[1]+A[2])/2);tor=dep((J['ch']+J['hip'])/2);side=abs(math.sin(yaw))>.55;far=dep(A[0])>dep(J['ch'])+.06*k;hd=dep(A[2])<dep(J['head'])-.05*k and P(A[2])[1]<hc[1]+HR*1.02
            order=J['g'+sd].get('z');lay=order if order else ('back' if (far and side) or m>tor+.10*k and not back or (back and m<0) else 'top' if hd else 'mid')
            if back and m>tor+.02*k:lay='back'
            arms.append((lay,-m,sd))
        if only=='arms':
            for lay,_,sd in sorted(arms,key=lambda a:a[1]):s.arm(p,T,sd)
            return T
        for lay,_,sd in sorted(arms,key=lambda a:a[1]):
            if lay=='back':s.arm(p,T,sd)
        if back is False:s.collar_back(p,T)
        for sd in sorted('LR',key=lambda z:-dep(J['l'+z][1])):s.leg(p,T,sd)
        s.torso(p,T)
        if not back:s.collar_front(p,T)
        for lay,_,sd in sorted(arms,key=lambda a:a[1]):
            if lay=='mid':s.arm(p,T,sd)
        if back:s.collar_back(p,T)
        s.head_(p,T)
        for lay,_,sd in sorted(arms,key=lambda a:a[1]):
            if lay=='top':s.arm(p,T,sd)
        if q.get('extra'):q['extra'](p,T)
        return T
    def leg(s,p,T,sd):
        J,P,Sk=T['J'],T['P'],T['Sk'];a,b,e=[P(v) for v in J['l'+sd]];kind=s.bottom;W=.150*s.wide**.5*Sk;col=s.bot;bare=kind in('shorts','skirt','frock');rv=T['rv'];tr,tu,ta=rv(nz(J['t'+sd]));y=math.atan2(tr,ta)
        # shoe first, trouser end over it
        c=p.c;L=.095+.145*abs(math.sin(y));sg=1 if math.sin(y)>=0 else -1;fr=abs(math.sin(y));c.save();c.translate(*e);dr=nz(b-e);ug=rv(J['u'+sd]);ang=math.atan2(ug[0],max(ug[1],.05)) if fr<.5 else -math.atan2(tu,max(fr,.2)*1.)*sg;c.rotate(max(-1.2,min(1.2,ang)));u=Sk;z=.085*u
        if s.top=='saree' or kind=='chappal':pass
        w1,w2=(-.060-.02*fr,.062+.130*fr);x0,x1=(w1*u,w2*u) if sg>0 else (-w2*u,-w1*u);tp=-.035*u;pts=[(x0,z),(x0-.004*u*sg,.03*u),(0-.045*u*(1-fr),tp),(.045*u*(1-fr)+.03*u*sg*fr,tp),(x1-(.05*u*sg if fr>.4 else 0),.030*u),(x1,.055*u),(x1,z)]
        if sg<0 and fr>.0:pts=[(x1,z),(x1+.004*u,.03*u),(.045*u*(1-fr),tp),(-.045*u*(1-fr)-.03*u*fr,tp),(x0+(.05*u if fr>.4 else 0),.030*u),(x0,.055*u),(x0,z)]
        def deco(c):
            c.rectangle(min(x0,x1)-u,z-.026*u,3*u,.03*u);c.set_source_rgb(*dk(s.sh2,.1));c.fill()
            if fr<.55:c.move_to(-.028*u,tp);c.line_to(0,.045*u);c.line_to(.028*u,tp);c.set_source_rgb(*s.sh2);c.fill()
            else:c.set_source_rgb(*s.sh2);c.set_line_width(.018*u);c.move_to(sg*.02*u,.0);c.line_to(sg*.075*u,.045*u);c.move_to(sg*.055*u,.0);c.line_to(sg*.105*u,.045*u);c.stroke()
        p.poly(pts,s.shc,.9,deco=deco);c.restore()
        if bare:
            p.limb([a,b,e+nz(e-b)*.02*Sk],.112*Sk,s.sk,'butt',.35,.55)
            if kind=='shorts':m=a+(b-a)*.72;p.limb([a,m],W*1.06,col,'butt');p.line([a+(m-a)*.93+np.array([-W*.4,0]),a+(m-a)*.93+np.array([W*.4,0])],p.lw*.5,lt(col,.4),.8)
            if s.acc and 'moze' in s.acc:p.limb([e+(b-e)*.32,e],.118*Sk,(1,1,1),'butt',0,.4)
        else:
            e2=e+nz(e-b)*.030*Sk;flare={'pyjama':1.12,'jeans':1.02,'suit':1.0,'dhoti':1.35,'salwar':1.3}.get(kind,1.02);p.limb([a,b,e2],W*flare,col,'butt',.8,.9)
            if kind=='jeans':n=np.array([-(e2-b)[1],(e2-b)[0]]);n=nz(n)*W*.47;q=e2-nz(e2-b)*.035*Sk;p.line([q-n,q+n],p.lw*.45,lt(col,.35),.8);[p.line([b+nz(a-b)*o*Sk-n*.7,b+nz(a-b)*(o-.02)*Sk+n*.1],p.lw*.5,None,.7) for o in(.0,.05)] if np.linalg.norm(a-b)+np.linalg.norm(b-e)>1.03*np.linalg.norm(a-e) else None
            if s.top=='jersey' or 'dhari' in s.acc:n=nz(np.array([-(e2-a)[1],(e2-a)[0]]))*W*.30*(1 if sd=='R' else -1);p.line([a+n,b+n,e2+n],W*.10,s.tr,.95,False)
    def tor(s,T,bot=None,w=1.,dw=0.):
        """outline points of the upper garment"""
        Sk,ch,hp,ax,nn,y=T['Sk'],T['ch'],T['hp'],T['ax'],T['nn'],T['yaw'];cs,sn=abs(math.cos(y)),abs(math.sin(y));e=lambda a,b:math.hypot(a*cs,b*sn)*Sk*s.wide*w;lng={'hoodie':.045,'jacket':.05,'suit':.10,'kurta':.30,'kurti':.27,'frock':.20,'saree':.02,'tshirt':.02,'shirt':.03,'school':.0,'jersey':.03,'coat':.34,'sweater':.03}.get(s.top,.03) if bot is None else bot
        l=np.linalg.norm(hp-ch);t=ch-ax*.035*Sk;b=hp+ax*lng*Sk;ws=e(.205,.135);wb=e(.215+.22*max(0,lng-.05)+(.10 if s.top=='frock' else 0)+dw,.155+.18*max(0,lng-.05));wm=(ws+wb)/2*(.97 if s.top not in('frock','saree','kurti') else .88);return dict(t=t,b=b,ws=ws,wb=wb,wm=wm,l=l,pts=[t-nn*ws*.62,t-nn*ws*.97+ax*.045*Sk,t-nn*ws+ax*.11*Sk,(t+b)/2-nn*wm,b-nn*wb*1.0,b-nn*wb*.5+ax*.012*Sk,b+ax*.016*Sk,b+nn*wb*.5+ax*.012*Sk,b+nn*wb*1.0,(t+b)/2+nn*wm,t+nn*ws+ax*.11*Sk,t+nn*ws*.97+ax*.045*Sk,t+nn*ws*.62])
    def torso(s,p,T):
        c=p.c;Sk,ax,nn,back,y=T['Sk'],T['ax'],T['nn'],T['back'],T['yaw'];sh=math.sin(y);D=s.tor(T);t,b,ws,wb=D['t'],D['b'],D['ws'],D['wb'];col=s.col;L=p.lw;ctr=lambda v,o=0.:t+(b-t)*v+nn*(sh*.13*Sk*s.wide+o*Sk)      # middle line of the chest, v 0..1 down
        if s.bottom=='skirt' or s.top=='saree':
            h=T['hp'];g=.30 if s.bottom=='skirt' else .545;w0=wb*.95;w1=wb*(1.45 if s.bottom=='skirt' else 1.18);f=h+ax*g*Sk*(T['q'].get('skirt',1.));cs=s.bot if s.bottom=='skirt' else s.col
            def pl(c):
                for i in range(-3,4):q0=h+nn*w0*i/3.6;q1=f+nn*w1*i/3.6;c.move_to(*q0);c.line_to(*q1)
                c.set_source_rgba(*dk(cs,.4),.55);c.set_line_width(L*.55);c.stroke()
                if s.top=='saree':q=f-ax*.035*Sk;c.move_to(*(q-nn*w1*1.2));c.line_to(*(q+nn*w1*1.2));c.set_source_rgb(*s.tr);c.set_line_width(.055*Sk);c.stroke()
            p.poly([h-nn*w0-ax*.05*Sk,f-nn*w1,f+ax*.014*Sk,f+nn*w1,h+nn*w0-ax*.05*Sk],cs,1.,deco=pl)
        def shade(c):
            g=cairo.LinearGradient(*(t-nn*ws),*(t+nn*ws));g.add_color_stop_rgba(0,*lt(col,.25),.45);g.add_color_stop_rgba(.35,*col,0);g.add_color_stop_rgba(.75,*dk(col,.4),.12);g.add_color_stop_rgba(1,*dk(col,.5),.55);c.set_source(g);c.paint()
        def pat(c):
            k=s.pattern;c.set_source_rgba(*s.pc,.9)
            if k in('check','dhari_khadi'):
                for i in range(-4,5):q=nn*ws*i/3.;c.move_to(*(t+q));c.line_to(*(b+q));c.set_line_width(.020*Sk if i%2 else .008*Sk);c.stroke()
            if k in('check','dhari'):
                for i in range(1,8):q=t+(b-t)*i/7.5;c.move_to(*(q-nn*wb*1.3));c.line_to(*(q+nn*wb*1.3));c.set_line_width(.020*Sk if i%2 else .008*Sk);c.stroke()
            if k=='patti':q=t+(b-t)*.42;c.move_to(*(q-nn*wb*1.4));c.line_to(*(q+nn*wb*1.4));c.set_line_width(.085*Sk);c.stroke()
            if k in('bindi','phool'):
                for i in range(6):
                    for j in range(-3,4):
                        q=t+(b-t)*(i+.6)/6+nn*ws*(j+.5*(i%2))/2.6
                        if k=='bindi':c.arc(*q,.013*Sk,0,7);c.fill()
                        else:
                            for z in range(5):a=z*1.257;c.arc(q[0]+math.cos(a)*.016*Sk,q[1]+math.sin(a)*.016*Sk,.011*Sk,0,7);c.fill()
        def deco(c):
            pat(c);K=s.top;fr=not back
            if fr:
                if K in('jacket','suit','coat'):
                    w=(.062 if K!='suit' else .045)*Sk;c.move_to(*(ctr(0)-nn*w*1.5));c.line_to(*(ctr(1.1)-nn*w));c.line_to(*(ctr(1.1)+nn*w));c.line_to(*(ctr(0)+nn*w*1.5));c.close_path() if K!='suit' else None
                    if K=='suit':c.new_path();c.move_to(*(ctr(-.1)-nn*.12*Sk));c.line_to(*ctr(.62));c.line_to(*(ctr(-.1)+nn*.12*Sk));c.close_path()
                    c.set_source_rgb(*s.inn);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(L*.8);c.stroke()
                    if K=='suit':
                        c.move_to(*(ctr(.02)-nn*.016*Sk));c.line_to(*(ctr(.10)+nn*0));c.line_to(*(ctr(.02)+nn*.016*Sk));q=ctr(.60);c.line_to(*(ctr(.45)+nn*.026*Sk));c.line_to(*q);c.line_to(*(ctr(.45)-nn*.026*Sk));c.close_path();c.set_source_rgb(*s.tr);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(L*.6);c.stroke();c.move_to(*ctr(.62));c.line_to(*ctr(1.1));c.set_line_width(L*.7);c.stroke()
                    else:
                        for sg in(-1,1):q=ctr(.70,sg*.125);c.rectangle(q[0]-.036*Sk,q[1]-.02*Sk,.072*Sk,.085*Sk);c.set_line_width(L*.6);c.stroke();c.move_to(q[0]-.044*Sk,q[1]-.02*Sk);c.line_to(q[0]+.044*Sk,q[1]-.02*Sk);c.set_line_width(L*1.1);c.stroke()
                if K in('shirt','school','kurta','kurti'):
                    e=1.05 if K in('shirt','school') else .48;c.move_to(*ctr(-.05));c.line_to(*ctr(e));c.set_source_rgb(*p.ink);c.set_line_width(L*.6);c.stroke()
                    for v in np.arange(.2,e,.2):c.arc(*(ctr(v)+nn*.012*Sk),.0075*Sk,0,7);c.set_source_rgb(*lt(s.tr,.5));c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(L*.4);c.stroke()
                if K=='school':
                    c.move_to(*(ctr(.0)-nn*.020*Sk));c.line_to(*(ctr(.0)+nn*.020*Sk));c.line_to(*(ctr(.52)+nn*.032*Sk));c.line_to(*ctr(.62));c.line_to(*(ctr(.52)-nn*.032*Sk));c.close_path();c.set_source_rgb(*s.tr);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(L*.7);c.stroke()
                if K=='hoodie':
                    a0,a1=ctr(.60),ctr(.93);w0,w1=.085*Sk*max(.35,abs(math.cos(y))),.128*Sk*max(.35,abs(math.cos(y)));pk=[a1-nn*w1,a0-nn*w0+ax*.05*Sk*0,a0+nn*w0,a1+nn*w1];c.move_to(*pk[0]);[c.line_to(*q) for q in pk[1:]];c.set_source_rgba(*dk(col,.25),.28);c.fill();c.move_to(*pk[0]);[c.line_to(*q) for q in pk[1:]];c.set_source_rgb(*p.ink);c.set_line_width(L*.7);c.stroke();c.set_dash([.014*Sk,.012*Sk]);[(c.move_to(*(a0+nn*g*(w0-.014*Sk)+ax*.018*Sk)),c.line_to(*(a1+nn*g*(w1-.020*Sk)-ax*.012*Sk))) for g in(-1,1)];c.set_source_rgb(*s.tr);c.set_line_width(L*.55);c.stroke();c.set_dash([])
                if K=='jersey' or s.badge:
                    q=ctr(.34,.085);c.move_to(q[0]-.030*Sk,q[1]-.034*Sk);c.line_to(q[0]+.030*Sk,q[1]-.034*Sk);c.line_to(q[0]+.030*Sk,q[1]+.012*Sk);c.line_to(q[0],q[1]+.042*Sk);c.line_to(q[0]-.030*Sk,q[1]+.012*Sk);c.close_path();c.set_source_rgb(*s.tr);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(L*.6);c.stroke()
                if 'apron' in s.acc:
                    c.move_to(*(ctr(.18)-nn*.10*Sk));c.line_to(*(ctr(.18)+nn*.10*Sk));c.line_to(*(ctr(.5)+nn*.17*Sk));c.line_to(*(ctr(1.2)+nn*.19*Sk));c.line_to(*(ctr(1.2)-nn*.19*Sk));c.line_to(*(ctr(.5)-nn*.17*Sk));c.close_path();c.set_source_rgb(*s.tr);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(L*.8);c.stroke()
            if K=='saree':c.move_to(*(t-nn*ws*1.0-ax*.02*Sk));c.line_to(*(t-nn*ws*.1-ax*.02*Sk));c.line_to(*(b+nn*wb*1.2-ax*.02*Sk));c.line_to(*(b+nn*wb*1.2+ax*.1*Sk));c.line_to(*(b-nn*wb*.35+ax*.1*Sk));c.close_path();c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(L*.8);c.stroke();c.move_to(*(t-nn*ws*.16-ax*.02*Sk));c.line_to(*(b+nn*wb*1.14-ax*.02*Sk));c.set_source_rgb(*s.tr);c.set_line_width(.030*Sk);c.stroke()
            if K in('hoodie','jersey','sweater','jacket') :
                q=.045*Sk;c.move_to(*(b-nn*wb*1.2-ax*q));c.curve_to(*(b-nn*wb*.5-ax*(q-.012*Sk)),*(b+nn*wb*.5-ax*(q-.012*Sk)),*(b+nn*wb*1.2-ax*q));c.set_source_rgb(*p.ink);c.set_line_width(L*.6);c.stroke()
            # soft folds
            c.set_source_rgba(*dk(col,.45),.45);c.set_line_width(L*.7)
            for sg,v,l in((-1,.40,.10),(1,.55,.09),(1,.33,.07)):q=t+(b-t)*v+nn*sg*ws*.92;c.move_to(*q);c.curve_to(*(q-nn*sg*.04*Sk+ax*.01*Sk),*(q-nn*sg*.06*Sk+ax*.03*Sk),*(q-nn*sg*l*Sk+ax*.045*Sk));c.stroke()
        base=col if s.top!='saree' else hx(s.inner);p.poly(D['pts'],base,1.,smooth=True,shade=shade,deco=deco)
    def collar_back(p_,p,T):
        s=p_;Sk,ax,nn=T['Sk'],T['ax'],T['nn'];t=s.tor(T)['t'];ws=s.tor(T)['ws']
        if s.top=='hoodie':
            col=s.col;o=.02*Sk
            if T['back']:pts=[t-nn*.17*Sk-ax*.05*Sk,t-nn*.19*Sk+ax*.03*Sk,t-nn*.10*Sk+ax*.15*Sk,t+ax*.19*Sk,t+nn*.10*Sk+ax*.15*Sk,t+nn*.19*Sk+ax*.03*Sk,t+nn*.17*Sk-ax*.05*Sk]
            else:
                sh=math.sin(T['yaw']);w=.225*Sk*(.75+.25*abs(math.cos(T['yaw'])));m=t-nn*sh*.09*Sk;pts=[m-nn*w*.80+ax*.10*Sk,m-nn*w*1.04+ax*.02*Sk,m-nn*w*.92-ax*.085*Sk,m-nn*w*.4-ax*.13*Sk,m+nn*w*.4-ax*.13*Sk,m+nn*w*.92-ax*.085*Sk,m+nn*w*1.04+ax*.02*Sk,m+nn*w*.80+ax*.10*Sk]
            p.poly(pts,col,1.,smooth=True,shade=lambda c:(c.set_source_rgba(*dk(col,.45),.30),c.paint()) if not T['back'] else None)
            if T['back']:p.line([t-nn*.11*Sk+ax*.02*Sk,t+ax*.10*Sk,t+nn*.11*Sk+ax*.02*Sk],p.lw*.6,None,.8)
        if 'basta' in s.acc and T['back']:s.bag(p,T)
        if 'basta' in s.acc and not T['back']:
            sh=math.sin(T['yaw']);m=t-nn*sh*.20*Sk+ax*.20*Sk;w=.16*Sk*(1-.45*abs(sh));p.poly([m-nn*w-ax*.14*Sk,m+nn*w-ax*.14*Sk,m+nn*w*1.12+ax*.22*Sk,m-nn*w*1.12+ax*.22*Sk],hx('#7a4bd0'),1.,smooth=False)
    def bag(s,p,T):
        Sk,ax,nn=T['Sk'],T['ax'],T['nn'];m=s.tor(T)['t']+ax*.24*Sk;w=.165*Sk;col=hx('#7a4bd0');p.poly([m-nn*w*.8-ax*.19*Sk,m+nn*w*.8-ax*.19*Sk,m+nn*w-ax*.10*Sk,m+nn*w*1.06+ax*.20*Sk,m-nn*w*1.06+ax*.20*Sk,m-nn*w-ax*.10*Sk],col,1.);p.poly([m-nn*w*.7+ax*.04*Sk,m+nn*w*.7+ax*.04*Sk,m+nn*w*.7+ax*.16*Sk,m-nn*w*.7+ax*.16*Sk],lt(col,.2),.8)
    def collar_front(s,p,T):
        c=p.c;Sk,ax,nn,y=T['Sk'],T['ax'],T['nn'],T['yaw'];sh=math.sin(y);cs=max(.15,math.cos(y));t=s.tor(T)['t'];m=t+nn*sh*.055*Sk;col=s.col
        if s.top=='hoodie':
            for sg in(1,-1) if sh>=0 else(-1,1):
                a=m+nn*sg*.185*Sk*(.45+.55*cs)-ax*.015*Sk;e=m-nn*sg*.030*Sk*cs+ax*.125*Sk;p.limb([a,(a+e)/2+ax*.022*Sk,e],.088*Sk,col,'round',.8,.6,True)
            if cs>.3 or True:
                for sg in(-1,1):
                    a=m+nn*sg*.050*Sk*cs+ax*.100*Sk;sw=T['q'].get('string',0.)*.03*Sk;pts=[a,a+nn*(sg*.022*Sk+sw*.3)+ax*.05*Sk,a+nn*(-sg*.004*Sk+sw*.7)+ax*.10*Sk,a+nn*(sg*.012*Sk+sw)+ax*.150*Sk]
                    if sg*sh<-.86:continue
                    p.line(pts,.030*Sk+p.lw*.4,p.ink);p.line(pts,max(.030*Sk-p.lw*.7,1),s.tr);e=pts[-1];d=nz(pts[-1]-pts[-2]);p.line([e,e+d*.028*Sk],.036*Sk+p.lw*.4,p.ink,1,False);p.line([e,e+d*.028*Sk],max(.036*Sk-p.lw*.7,1),lt(s.tr,.45),1,False)
        elif s.top in('shirt','suit','school','jacket','coat'):
            cc=s.inn if s.top in('suit','jacket','coat') else lt(s.col,.35) if s.top=='shirt' else (1,1,1)
            for sg in(-1,1):a=m+nn*sg*.012*Sk;p.poly([a-ax*.02*Sk,a+nn*sg*.115*Sk*(.4+.6*cs)-ax*.02*Sk,a+nn*sg*.090*Sk*(.4+.6*cs)+ax*.052*Sk,a+ax*.030*Sk+nn*sg*.012*Sk],cc,.8)
        elif s.top in('kurta','kurti'):p.poly([m-nn*.085*Sk-ax*.03*Sk,m+nn*.085*Sk-ax*.03*Sk,m+nn*.075*Sk+ax*.026*Sk,m-nn*.075*Sk+ax*.026*Sk],s.tr,.8)
        elif s.top in('jersey','sweater','tshirt','frock'):p.line([m-nn*.115*Sk*cs-ax*.01*Sk,m+ax*.055*Sk,m+nn*.115*Sk*cs-ax*.01*Sk],.030*Sk,s.tr);p.line([m-nn*.115*Sk*cs+ax*.006*Sk,m+ax*.071*Sk,m+nn*.115*Sk*cs+ax*.006*Sk],p.lw*.6)
        if 'gamcha' in s.acc:p.limb([m-nn*.15*Sk,m+ax*.05*Sk,m+nn*.15*Sk],.075*Sk,hx('#d6433b'),'round',.6,.6,True);p.limb([m+nn*.07*Sk+ax*.03*Sk,m+nn*.085*Sk+ax*.20*Sk],.062*Sk,hx('#d6433b'),'butt',.5,.5)
        if 'medal' in s.acc or 'pehchan' in s.acc:
            e=m+ax*.21*Sk;p.line([m-nn*.07*Sk,e],.016*Sk,hx('#d6433b'),1,False);p.line([m+nn*.07*Sk,e],.016*Sk,hx('#d6433b'),1,False)
            if 'medal' in s.acc:p.ell(*(e+ax*.02*Sk),.034*Sk,.034*Sk,hx('#ffcf3a'),.8)
            else:p.poly([e-nn*.036*Sk,e+nn*.036*Sk,e+nn*.036*Sk+ax*.085*Sk,e-nn*.036*Sk+ax*.085*Sk],(1,1,1),.7)
        if 'basta' in s.acc:[p.line([m+nn*sg*.13*Sk-ax*.02*Sk,m+nn*sg*.145*Sk+ax*.12*Sk,m+nn*sg*.17*Sk+ax*.22*Sk],.036*Sk,hx('#7a4bd0')) for sg in(-1,1)]
    def arm(s,p,T,sd):
        J,P,Sk=T['J'],T['P'],T['Sk'];a,e,w=[P(v) for v in J['a'+sd]];g=J['g'+sd];sg=1 if sd=='R' else -1;col=s.col if s.top not in('saree',) else hx(s.inner);aw=s.armw*Sk;d=nz(w-e);n=np.array([-d[1],d[0]]);sh=g.get('hand','rest')
        if 'angle' in g:ang=g['angle']
        elif 'dir' in g:r,u,_=T['rv'](J['H']@V(*g['dir']));ang=math.atan2(-u,r)
        else:ang=math.atan2(d[1],d[0])
        crs=(e-a)[0]*(w-e)[1]-(e-a)[1]*(w-e)[0];fl=g.get('flip',1 if (sg<0)==(math.cos(T['yaw'])>0) else -1);cuff=w-d*.012*Sk
        def hand():
            if s.short:p.limb([a,e,w],.090*Sk,s.sk,'round',.25,.55)
            draw_hand(p,*(w+np.array([math.cos(ang),math.sin(ang)])*.012*Sk),ang,Sk*g.get('big',1.12),sh,fl,s.sk,g.get('over'))
        if s.short:
            hand();m=a+(e-a)*.80;p.limb([a,m],aw*1.05,col,'round')
            if s.pattern=='patti' or s.top=='jersey':q=a+(e-a)*.74;nn=nz(np.array([-(e-a)[1],(e-a)[0]]))*aw*.45;p.line([q-nn,q+nn],.026*Sk,s.tr,1,False)
        else:
            hand();p.limb([a,e,cuff-d*.02*Sk],aw,col,'round')
            if s.top in('hoodie','sweater','jacket','jersey'):q=cuff+d*.004*Sk;p.poly([q-n*aw*.50-d*.030*Sk,q+n*aw*.50-d*.030*Sk,q+n*aw*.46+d*.022*Sk,q-n*aw*.46+d*.022*Sk],dk(col,.12),.8);[p.line([q+n*aw*o-d*.018*Sk,q+n*aw*o+d*.010*Sk],p.lw*.4,None,.55,False) for o in(-.25,0,.25)]
            elif s.top in('suit','coat'):q=cuff;p.line([q-n*aw*.42,q+n*aw*.42],.022*Sk,(1,1,1),1,False)
            elif s.top in('kurta',):q=cuff-d*.03*Sk;p.line([q-n*aw*.42,q+n*aw*.42],.018*Sk,s.tr,1,False)
            bend=1-abs(nz(e-a)@d)
            if bend>.05:
                nn=nz(nz(e-a)-d);[p.line([e+nn*aw*.42+x*aw*.25,e+nn*aw*.02+x*aw*.10],p.lw*.55,None,.75) for x in(nz(e-a)*-.8,d*.8)]
        if 'ghadi' in s.acc and sd=='L':q=w-d*.03*Sk;p.line([q-n*.05*Sk,q+n*.05*Sk],.034*Sk,p.ink,1,False);p.ell(*q,.034*Sk,.034*Sk,(.75,.95,1),.8)
        if 'choodi' in s.acc:[p.line([w-d*(.02+.022*i)*Sk-n*.046*Sk,w-d*(.02+.022*i)*Sk+n*.046*Sk],.013*Sk,hx(('#ffcf3a','#e5383b','#ffcf3a')[i]),1,False) for i in range(3)]
        g_=g.get('after');g_ and g_(p,w,ang,Sk)
    # ---- head
    def head_(s,p,T):
        c=p.c;R,(x,y)=T['HR'],T['hc'];f=T['f'];rx,rv=T['rx'],T['rv'];L=p.lw;sq=f.get('stretch',0.);c.save();c.translate(x,y);c.scale(1+sq*.5 if sq<0 else 1-sq*.35,1+sq);roll=0.
        sk=s.sk;c.arc(0,0,R,0,7);c.set_source_rgb(*sk);c.fill()
        c.save();c.arc(0,0,R,0,7);c.clip();g=cairo.RadialGradient(R*.18,-R*.05,R*.2,R*.1,0,R*1.15);g.add_color_stop_rgba(0,1,1,1,.70);g.add_color_stop_rgba(.55,1,1,1,.25);g.add_color_stop_rgba(1,.80,.66,.90,.55);c.set_source(g);c.paint();sd=T['q'].get('dark',-1)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.arc(0,0,R*1.2,0,7);c.new_sub_path();c.arc(-sd*R*.10,R*.045,R*.985,0,7);c.set_source_rgba(.62,.50,.82,.55);c.fill();c.set_fill_rule(cairo.FILL_RULE_WINDING);a0=(math.pi*1.06,math.pi*1.42) if sd<0 else (-math.pi*.42,-math.pi*.06);c.arc(0,0,R*.93,*a0);c.set_line_width(R*.026);c.set_source_rgba(1,1,1,.65);c.stroke()
        if f.get('laal'):g=cairo.LinearGradient(0,-R,0,R);k=f['laal'];g.add_color_stop_rgba(0,.95,.15,.15,.75*k);g.add_color_stop_rgba(max(.02,1-k*.6),.95,.15,.15,.25*k);g.add_color_stop_rgba(1,.95,.15,.15,0);c.set_source(g);c.paint()
        c.restore();c.arc(0,0,R,0,7);c.set_source_rgb(*p.ink);c.set_line_width(L);c.stroke()
        c.save();c.arc(0,0,R-L*.35,0,7);c.clip()
        def at(az,el,fn,flat=.55):
            v=rx(az,el);r,u,d=rv(v)
            if d<.06:return False
            e=1e-2;r2,u2,_=rv(rx(az+e,el));dx,dy=(r2-r)/e/max(.2,math.cos(el)),-(u2-u)/e/max(.2,math.cos(el));w=max(math.hypot(dx,dy),1e-3);an=math.atan2(dy,dx) if w>.12 else 0.;w=max(.30,w**flat);r3,u3,_=rv(rx(az,el+e));h=max(.5,math.hypot((r3-r)/e,(u3-u)/e)**.5);c.save();c.translate(r*R,-u*R);c.rotate(an if abs(an)<1.2 else 0);c.scale(w,h);c.set_line_cap(cairo.LINE_CAP_ROUND);fn();c.restore();return True
        ex,ey=.40,-.02;f={**MOOD['normal'],**f};lk=f.get('look',(0,0));kinds=f['eyes'];kinds=(kinds,kinds) if isinstance(kinds,str) else kinds;bl=f.get('blink',0.);mz=-.50 if f['mouth'] in('open','shout') else -.47
        if s.beard:s.beard_(p,T,at,R)
        for i,sg in enumerate((-1,1)):
            if f.get('blush') or s.lash and False:at(sg*(ex+.20),ey-.28,lambda:(c.save(),c.scale(1.5,1),c.arc(0,0,R*.085,0,7),c.restore(),c.set_source_rgba(1,.42,.52,.42*float(f.get('blush') or 1)),c.fill()))
            if f.get('bags'):at(sg*ex,ey-.25,lambda:(c.set_source_rgba(.45,.35,.70,.8),c.set_line_width(R*.022),c.move_to(-.12*R,-.02*R),c.curve_to(-.05*R,.045*R,.05*R,.045*R,.12*R,-.02*R),c.stroke()))
            if glasses_white(s,kinds[i]):at(sg*ex,ey,lambda:(c.save(),c.scale(.21*R,.225*R),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgba(1,1,1,.95),c.fill()))
            at(sg*ex,ey,lambda:draw_eye(p,kinds[i],-sg,R*f.get('eye',1.),lk,s.lash,bl,f.get('pupil',1.)))
        for i,sg in enumerate((-1,1)):
            bh,bt=f.get('brow2',f['brow']) if i==1 else f['brow']
            def brow():
                c.rotate(sg*bt);c.set_source_rgb(*(p.ink if s.age!='boodha' else mixc(s.hc,p.ink,.25)));c.set_line_width(R*.082*s.brow);c.move_to(-.155*R,.018*R);c.curve_to(-.06*R,-.030*R,.06*R,-.030*R,.155*R,.018*R);c.stroke()
            at(sg*(ex+.01),ey+.34+bh,brow)
        if s.glasses:
            gc=hx(s.glasses)
            for sg in(-1,1):at(sg*ex,ey,lambda:(c.save(),c.scale(.235*R,.245*R),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(*p.ink),c.set_line_width(R*.085),c.stroke_preserve(),c.set_source_rgb(*gc),c.set_line_width(R*.048),c.stroke()),.8)
            q=[rv(rx(a,ey+.04)) for a in(-.15,0,.15)];c.move_to(q[0][0]*R,-q[0][1]*R);c.curve_to(q[1][0]*R,-q[1][1]*R-.03*R,q[1][0]*R,-q[1][1]*R-.03*R,q[2][0]*R,-q[2][1]*R)
            if q[1][2]>0:
                for w,co in((.075,p.ink),(.038,gc)):c.set_line_width(w*R);c.set_source_rgb(*co);c.stroke_preserve()
            c.new_path()
            for sg in(-1,1):
                q=[rv(rx(sg*a,ey+.03)) for a in(.66,.95,1.35)]
                if q[1][2]>0:c.move_to(q[0][0]*R,-q[0][1]*R);[c.line_to(v[0]*R,-v[1]*R) for v in q[1:]];c.set_line_width(.055*R);c.set_source_rgb(*p.ink);c.stroke()
        if s.mooch:
            mc=hx(s.mooch_col) if s.mooch_col else s.hc
            def m():
                w=.30 if s.mooch=='badi' else .20;h=.085 if s.mooch=='badi' else .055
                c.move_to(0,-h*.7*R);c.curve_to(w*.5*R,-h*1.5*R,w*.9*R,-h*.3*R,w*R,h*(1.7 if s.mooch=='badi' else 1.)*R)
                c.curve_to(w*.7*R,h*.9*R,w*.35*R,h*.9*R,0,h*.35*R);c.curve_to(-w*.35*R,h*.9*R,-w*.7*R,h*.9*R,-w*R,h*(1.7 if s.mooch=='badi' else 1.)*R);c.curve_to(-w*.9*R,-h*.3*R,-w*.5*R,-h*1.5*R,0,-h*.7*R);c.close_path();c.set_source_rgb(*mc);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(L*.8);c.stroke()
            at(0,mz+.175,m)
        at(f.get('mx',0.),mz,lambda:draw_mouth(p,f['mouth'],R,f.get('k',1.)))
        if 'bindi' in s.acc:at(0,.30,lambda:(c.arc(0,0,R*.045,0,7),c.set_source_rgb(.90,.10,.22),c.fill()))
        if s.age=='boodha':[at(sg*.62,-.38,lambda:(c.set_source_rgba(.45,.35,.68,.7),c.set_line_width(R*.02),c.move_to(-.03*R*sg,-.08*R),c.curve_to(.02*R*sg,-.02*R,.02*R*sg,.03*R,-.02*R*sg,.09*R),c.stroke())) for sg in(-1,1)]
        if f.get('nas'):at(.62,.52,lambda:(c.set_source_rgb(.86,.12,.22),c.set_line_width(R*.035),[(c.move_to(math.cos(a)*.03*R,math.sin(a)*.03*R),c.line_to(math.cos(a+.35)*.13*R,math.sin(a+.35)*.13*R)) for a in(0,1.57,3.14,4.71)],c.stroke()))
        c.restore();c.restore();s.hair_front(p,T)
        c.save();c.translate(x,y)
        if s.hair=='kuch_nahi' and not T['q'].get('baal'):       # the hero's own mark: one curl on top
            r,u,d=rv(rx(.10,1.42));q=T['q'].get('string',0.)*.10;bx,by=r*R,-u*R;pts=[(bx,by+.02*R),(bx+(.03+q)*R,by-.13*R),(bx+(.16+q*1.5)*R,by-.19*R),(bx+(.215+q*1.6)*R,by-.10*R),(bx+(.15+q*1.4)*R,by-.055*R)]
            if not s.hat:p.line(pts,R*.085);p.line(pts,R*.085-L*1.1,s.hc)
        if f.get('sweat'):
            k=f['sweat'];r,u,d=rv(rx(.72,.38-.25*(k%1.)))
            for ox,oy,z in((0,0,1.),(-1.45,.12,.7)):
                X,Y,z=r*R*(1 if ox==0 else -1.),-u*R+oy*R,z*R*.10;c.move_to(X,Y-z*1.5);c.curve_to(X+z*1.1,Y-z*.1,X+z*.8,Y+z*.9,X,Y+z*.9);c.curve_to(X-z*.8,Y+z*.9,X-z*1.1,Y-z*.1,X,Y-z*1.5);c.set_source_rgb(.62,.88,1);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(L*.7);c.stroke()
        if f['eyes']=='cry':
            t=f.get('t',0.)
            for sg in(-1,1):
                r,u,d=rv(rx(sg*.47,-.18))
                if d>0:
                    w=.075*R;X,Y=r*R,-u*R;c.move_to(X-w,Y);c.curve_to(X-w*1.2+sg*.03*R,Y+.3*R,X-w+sg*.09*R,Y+.5*R,X-w*.6+sg*.12*R,Y+.62*R);c.line_to(X+w*.9+sg*.12*R,Y+.60*R);c.curve_to(X+w+sg*.09*R,Y+.4*R,X+w*1.1,Y+.2*R,X+w,Y);c.close_path();c.set_source_rgba(.62,.88,1,.92);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(L*.6);c.stroke()
        c.restore()
    def beard_(s,p,T,at,R):
        c=p.c;hc=hx(s.mooch_col) if s.mooch_col else s.hc;pts=[];rv,rx=T['rv'],T['rx']
        for a in np.linspace(-1.35,1.35,19):r,u,d=rv(rx(a,-.18-.42*math.cos(a)**2 if s.beard!='lambi' else -.12-.50*math.cos(a)**2));pts.append((r*R,-u*R,d))
        pts=[q for q in pts if q[2]>-.05]
        if len(pts)<4:return
        wr=lambda v:(math.atan2(v[1],v[0])-math.pi/2+math.pi)%(2*math.pi)-math.pi/2;lo=[(math.cos(a)*R*1.005,math.sin(a)*R*1.005) for a in np.linspace(wr(pts[-1]),wr(pts[0]),16)]      # always round the chin, never over the forehead
        if s.beard=='lambi':lo=[(x,y*(1.35 if y>R*.3 else 1.)) for x,y in lo]
        p.poly([q[:2] for q in pts]+lo,hc,.8)
    # ---- hair
    def line_(s,T,el):
        """hairline el(azimuth) seen by the camera, left to right, plus the arc over the top"""
        R,rv,rx=T['HR'],T['rv'],T['rx'];q=[]
        for a in np.linspace(-math.pi,math.pi,97):r,u,d=rv(rx(a,el(a)));q.append((r*R,-u*R,d,a))
        q=q[:-1];n=len(q);on=[v[2]>-.03 for v in q]
        if all(on) or not any(on):q=[v for v,o in zip(q,on) if o];q.sort(key=lambda v:v[0]);return q
        best=[]
        for i in range(n):          # the longest visible run, kept in its own order so that a folded edge cannot make spikes
            if on[i] and not on[i-1]:
                k=0
                while on[(i+k)%n]:k+=1
                if k>len(best):best=[q[(i+j)%n] for j in range(k)]
        return best if best[0][0]<=best[-1][0] else best[::-1]
    HL=dict(chhote=(.60,.34,.10,-.38),bowl=(.42,.34,-.12,-.42),side=(.62,.38,-.02,-.45),spiky=(.62,.42,.02,-.40),curly=(.52,.34,-.05,-.45),bob=(.55,.40,-.30,-.80),lambe=(.60,.44,-.20,-.85),juda=(.62,.42,.02,-.50),ponytail=(.62,.42,.02,-.50),choti=(.60,.40,-.05,-.55),afro=(.44,.28,-.20,-.60),fade=(.62,.50,.20,-.20),ganja=(1.4,1.2,-.05,-.42))
    def hair_front(s,p,T):
        h=s.hair;c=p.c;R,(x,y)=T['HR'],T['hc'];L=p.lw;hc=s.hc
        if T['q'].get('baal'):
            T['q']['baal'](p,T)
            return s.hat_draw(p,T) if s.hat else None
        if h in('kuch_nahi',None):
            if s.hat:s.hat_draw(p,T)
            return
        z=s.HL[h];el=lambda a:np.interp(abs(a),[0,.55,1.15,1.75,math.pi],[z[0]+(.0),z[0]*.93 if h!='side' else z[0]-.05,z[1],z[2],z[3]])+(.20*math.sin(a*1.0+.4)*(abs(a)<1.2) if h=='side' else 0)
        q=s.line_(T,el)
        if len(q)<4:return s.hat_draw(p,T) if s.hat else None
        c.save();c.translate(x,y);a0,a1=math.atan2(q[0][1],q[0][0]),math.atan2(q[-1][1],q[-1][0]);a0=a0-2*math.pi if a0>math.pi*.5 else a0;a1=a1 if a1<math.pi*.6 else a1-2*math.pi
        if a1<a0:a1+=2*math.pi
        n=40;arc=[];bump=dict(spiky=lambda i,t:1.05+.26*abs(math.sin(t*9.5+.3))**1.4*(math.sin(t)<-.15),curly=lambda i,t:1.13+.075*abs(math.sin(t*7.)),afro=lambda i,t:1.42+.07*abs(math.sin(t*8.)),fade=lambda i,t:1.03,ganja=lambda i,t:1.03,bob=lambda i,t:1.07,lambe=lambda i,t:1.07).get(h,lambda i,t:1.055+.012*math.sin(t*5))
        for i in range(n+1):t=a1+(a0-a1)*i/n;b=bump(i,t);arc.append((math.cos(t)*R*b,math.sin(t)*R*b))
        ln=[v[:2] for v in q]
        if h in('bowl','chhote','side','curly','spiky','afro'):         # cut the edge into locks
            nn=[];am={'bowl':.05,'chhote':.07,'side':.05,'curly':.09,'spiky':.10,'afro':.09}[h];m=len(ln)
            for i,(px,py) in enumerate(ln):
                e=min(i,m-1-i)/max(m*.12,1);w=min(1,e);nn.append((px,py+am*R*w*(abs(((i*(5 if h!='curly' else 7)/m)%1)*2-1)*2-1)))
            ln=nn
        if h=='ganja':
            for sg in(-1,1):
                r,u,d=T['rv'](T['rx'](sg*1.45,.05))
                if d>-.55:[p.ell(r*R*(1.03),-u*R+o*R,.17*R,.115*R,hc,.9,.25*sg*(1 if o<0 else -.6)) for o in(-.11,.10)]
            r,u,d=T['rv'](T['rx'](0,1.35));p.line([(r*R-.16*R,-u*R+.02*R),(r*R,-u*R-.05*R),(r*R+.16*R,-u*R+.02*R)],.05*R+L);p.line([(r*R-.16*R,-u*R+.02*R),(r*R,-u*R-.05*R),(r*R+.16*R,-u*R+.02*R)],.05*R-L*.3,hc);c.restore();return s.hat_draw(p,T) if s.hat else None
        def deco(c):
            g=cairo.RadialGradient(-R*.2,-R*.8,R*.1,0,0,R*1.35);g.add_color_stop_rgba(0,*lt(hc,.35),.75);g.add_color_stop_rgba(.5,*lt(hc,.12),.3);g.add_color_stop_rgba(1,*dk(hc,.5),.55);c.set_source(g);c.paint()
            if h in('curly','afro'):
                r=np.random.default_rng(3);c.set_line_width(R*.026)
                for i in range(34 if h=='curly' else 60):
                    a=i*2.4;d=(i/(34 if h=='curly' else 60))**.5*R*1.35;X,Y=math.cos(a)*d,math.sin(a)*d-R*.35;w=.10*R;c.arc(X,Y,w,a,a+3.6);c.set_source_rgba(*dk(hc,.6),.8);c.stroke();c.arc(X,Y,w*.62,a+3.4,a+4.7);c.set_source_rgba(*lt(hc,.45),.7);c.stroke()
            else:
                r,u,_=T['rv'](T['rx'](.25 if h=='side' else 0,1.25));cx=r;_strands(c,R,9,dk(hc,.6),cx,-u,al=.55);_strands(c,R,5,lt(hc,.5),cx+.02,-u,-.8,.3,.014,.55)
                c.arc(0,0,R*.86,-math.pi*.80,-math.pi*.62);c.set_line_width(R*.075);c.set_source_rgba(1,1,1,.20);c.stroke()
        if h=='fade':
            p.poly(ln+arc,mixc(hc,s.sk,.45),.8);r,u,_=T['rv'](T['rx'](0,1.1));w=.80*R*max(.62,abs(math.cos(T['hyaw'])));t0=-R*.70;p.poly([(-w,t0)]+[(-w*1.02+2.04*w*i/12,t0-R*(.42+.035*(-1)**i)) for i in range(13)]+[(w,t0)],hc,1.,deco=lambda c:([(c.move_to(-w+2*w*(i+.5)/16,t0-R*.40),c.line_to(-w+2*w*(i+.5)/16,t0-R*(.12+.1*(i%3)))) for i in range(16)],c.set_source_rgba(*lt(hc,.5),.6),c.set_line_width(R*.018),c.stroke()))
        else:p.poly(ln+arc,hc,1.,smooth=h in('curly','afro','bob','lambe'),deco=deco)
        c.restore()
        if s.hat:s.hat_draw(p,T)
        if 'phool' in s.acc or 'ribbon' in s.acc:
            r,u,d=T['rv'](T['rx'](.95,.75))
            if d>-.1:
                X,Y=x+r*R*1.03,y-u*R*1.03
                if 'phool' in s.acc:[p.ell(X+math.cos(a)*.085*R,Y+math.sin(a)*.085*R,.075*R,.075*R,(1.,.55,.70),.6) for a in np.arange(5)*1.257];p.ell(X,Y,.055*R,.055*R,(1.,.85,.25),.6)
                else:[p.poly([(X,Y),(X+sg*.24*R,Y-.13*R),(X+sg*.24*R,Y+.13*R)],hx('#ff4f7b'),.8) for sg in(-1,1)];p.ell(X,Y,.06*R,.06*R,hx('#ff4f7b'),.7)
    def hair_back(s,p,T):
        if T['q'].get('baal'):return
        h=s.hair;R,(x,y)=T['HR'],T['hc'];hc=s.hc;b=T['hback'];sh=math.sin(T['hyaw']);sw=T['q'].get('string',0.)*.18*R
        def lobe(w,bot,sm=True):pts=[(x-w*R,y-R*.2),(x-w*1.06*R,y+R*.45),(x-w*.98*R+sw,y+bot*R),(x+sw,y+(bot+.07)*R),(x+w*.98*R+sw,y+bot*R),(x+w*1.06*R,y+R*.45),(x+w*R,y-R*.2),(x,y-R*.8)];p.poly(pts,dk(hc,.12),1.,smooth=True,deco=lambda c:([(c.move_to(x+w*R*i/4,y),c.curve_to(x+w*R*i/4,y+.5*R,x+w*R*i/3.8+sw*.6,y+bot*.7*R,x+w*R*i/3.8+sw,y+bot*1.0*R)) for i in range(-3,4)],c.set_source_rgba(*dk(hc,.6),.6),c.set_line_width(R*.018),c.stroke()))
        if h=='bob':lobe(1.03,.88)
        elif h=='lambe':lobe(1.0,1.95)
        elif h=='afro':p.poly([(x+math.cos(a)*R*(1.40+.07*abs(math.sin(a*4))),y-R*.12+math.sin(a)*R*(1.30+.07*abs(math.sin(a*4)))) for a in np.linspace(0,2*math.pi,48,endpoint=False)],dk(hc,.15),1.,smooth=True)
        elif h in('juda','ponytail','choti'):
            r,u,d=T['rv'](T['rx'](math.pi,.55 if h!='choti' else -.1));X,Y=x+r*R*1.12,y-u*R*1.12
            if h=='juda':k_=1. if b else min(1,max(0,(abs(sh)-.15)/.5));k_=k_*k_*(3-2*k_);p.ell(x+(X-x)*k_,y-1.13*R+(Y-y+1.13*R)*k_,.42*R,.36*R,hc)
            elif h=='ponytail':X0=X if abs(sh)>.45 else x+.86*R;p.poly([(X0-.16*R,Y),(X0+.18*R,Y-.10*R),(X0+(.42*R if sh<=0 else -.05*R)+sw,Y+.6*R),(X0+(.30*R if sh<=0 else -.35*R)+sw*1.6,Y+1.35*R),(X0+(.02*R if sh<=0 else -.55*R)+sw,Y+.75*R)],hc,1.,smooth=True)
            else:
                for sg in(-1,1):
                    r,u,d=T['rv'](T['rx'](sg*1.9,-.35))
                    for i in range(5):p.ell(x+r*R*1.08+sg*.05*R*i*0+sw*i*.2,y-u*R+.27*R*i,.17*R*(1-.06*i),.16*R,hc,.8)
                    p.ell(x+r*R*1.08+sw,y-u*R+.27*R*5-.03*R,.11*R,.09*R,hx('#ff4f7b'),.8)
    def hat_draw(s,p,T):
        """topi (white cap), pagdi, cap, oon (woollen), helmet, hat (straw)"""
        c=p.c;R,(x,y)=T['HR'],T['hc'];h=s.hat;co=hx(s.hat_col);L=p.lw;z=dict(topi=(.62,.62,.62,.62),pagdi=(.40,.34,.28,.22),cap=(.52,.46,.38,.30),oon=(.42,.36,.28,.20),helmet=(.30,.10,-.25,-.45),hat=(.52,.50,.48,.46))[h];q=s.line_(T,lambda a:np.interp(abs(a),[0,.8,1.6,math.pi],z))
        if len(q)<4:return
        c.save();c.translate(x,y);ln=[v[:2] for v in q];sh=math.sin(T['hyaw'])
        if h=='hat':w=1.42*R;yy=(ln[0][1]+ln[-1][1])/2;p.ell(0,yy-.02*R,w,.20*R,co)
        ln=[(a*1.06,b) for a,b in ln];a0,a1=math.atan2(ln[0][1],ln[0][0]),math.atan2(ln[-1][1],ln[-1][0]);a0=a0-2*math.pi if a0>math.pi*.5 else a0
        if a1<a0:a1+=2*math.pi
        if h=='topi':top=[(ln[-1][0]*.90,ln[-1][1]-.50*R),(.0,ln[-1][1]-.66*R),(ln[0][0]*.90,ln[0][1]-.50*R)]
        elif h=='hat':top=[(ln[-1][0]*.92,-1.02*R),(.55*R,-1.22*R),(0,-1.16*R),(-.55*R,-1.22*R),(ln[0][0]*.92,-1.02*R)]
        else:
            b={'pagdi':lambda t:1.26+.05*math.sin(t*6),'cap':lambda t:1.10,'oon':lambda t:1.13,'helmet':lambda t:1.15}[h];top=[(math.cos(t)*R*b(t),math.sin(t)*R*b(t)) for t in np.linspace(a1,a0,28)]
        def deco(c):
            c.set_line_width(L*.7)
            if h=='pagdi':
                for i in range(5):c.move_to(-1.4*R,-.15*R-.26*R*i);c.curve_to(-.4*R,-.75*R-.20*R*i,.5*R,-.95*R-.12*R*i,1.4*R,-.95*R-.06*R*i);c.set_source_rgba(*dk(co,.55),.8);c.stroke()
                c.move_to(-.9*R,-.52*R);c.curve_to(-.2*R,-1.0*R,.5*R,-1.15*R,1.0*R,-1.1*R);c.set_source_rgba(*lt(co,.5),.6);c.set_line_width(.07*R);c.stroke()
            elif h=='oon':
                for i in range(-6,7):c.move_to(i*.17*R,-.2*R);c.line_to(i*.13*R,-1.3*R)
                c.set_source_rgba(*dk(co,.5),.6);c.stroke()
            elif h=='cap':[(c.move_to(0,-1.1*R),c.curve_to(sg*.45*R,-1.0*R,sg*.62*R,-.75*R,sg*.66*R,-.2*R)) for sg in(-1,0,1)];c.set_source_rgba(*dk(co,.5),.7);c.stroke()
            elif h=='helmet':c.rectangle(-.16*R+sh*.5*R,-1.4*R,.32*R,2*R);c.set_source_rgb(*lt(co,.75));c.fill()
            elif h=='hat':c.rectangle(-2*R,ln[0][1]-.24*R,4*R,.20*R);c.set_source_rgb(*dk(co,.45));c.fill()
            c.new_path();c.arc(0,0,R*.98,-math.pi*.82,-math.pi*.62);c.set_line_width(R*.08);c.set_source_rgba(1,1,1,.30);c.stroke()
        p.poly(ln+top,co,1.,deco=deco)
        if h=='oon':p.limb([ln[0],(0,sum(v[1] for v in ln)/len(ln)+.02*R),ln[-1]],.20*R,lt(co,.55),'round',.4,.4,True);p.ell(0,-1.22*R,.17*R,.17*R,(1,1,1))
        if h=='cap' and not T['hback']:cs=max(.25,math.cos(T['hyaw']));mx=sh*.55*R;my=ln[len(ln)//2][1];p.poly([(mx-.62*R*(.4+.6*cs),my-.03*R),(mx+sh*.35*R,my-.10*R),(mx+.62*R*(.4+.6*cs)+max(sh,0)*.25*R,my-.03*R),(mx+.55*R*(.4+.6*cs)+max(sh,0)*.45*R,my+.15*R),(mx+sh*.45*R,my+.20*R),(mx-.55*R*(.4+.6*cs)+min(sh,0)*.45*R,my+.15*R)],dk(co,.18),1.,smooth=True)
        c.restore()
def glasses_white(s,k):return bool(s.glasses) and k in('dot','half','angry','big')
