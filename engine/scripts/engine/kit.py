"""Build places from simple shapes. z is up, metres. Every shape has a colour and a painted surface.
K=Kit(); K.box(x,y,z,w,d,h,'#hex','plaster')  # centre x,y ; bottom z"""
import math,numpy as np
TEX=['flat','plaster','brick','wood','concrete','paver','asphalt','tile','metal','leaf','cloth','bark']
class Matrix:
    """4x4 helper: Matrix.T(x,y,z) @ Matrix.R(angle,'Z') @ Matrix.S(a,b,c)"""
    def __init__(s,m=None):s.m=np.eye(4) if m is None else np.asarray(m,float)
    def __matmul__(s,o):
        if isinstance(o,Matrix):return Matrix(s.m@o.m)
        p=np.asarray(o,float);return (s.m[:3,:3]@p.T).T+s.m[:3,3]
    @staticmethod
    def T(x,y,z):m=np.eye(4);m[:3,3]=(x,y,z);return Matrix(m)
    @staticmethod
    def S(a,b,c):return Matrix(np.diag([a,b,c,1.]))
    @staticmethod
    def R(a,ax):
        c,s=math.cos(a),math.sin(a);m=np.eye(4);i,j={'X':(1,2),'Y':(2,0),'Z':(0,1)}[ax];m[i,i]=m[j,j]=c;m[i,j]=-s;m[j,i]=s;return Matrix(m)
def vnoise(p,seed=0):
    """smooth 3d value noise, -1..1"""
    p=np.asarray(p,float);i=np.floor(p).astype(int);f=p-i;f=f*f*(3-2*f);o=0
    for c in range(8):
        d=np.array([c&1,c>>1&1,c>>2&1]);q=i+d;h=(q[:,0]*374761393+q[:,1]*668265263+q[:,2]*2147483647+seed*1274126177)&0xffffffff;h=((h^(h>>13))*1274126177)&0xffffffff;w=np.prod(np.where(d,f,1-f),1);o=o+w*((h^(h>>16))/4294967295*2-1)
    return o
def earclip(P):
    """triangles of a simple 2d outline"""
    P=np.asarray(P,float);n=len(P);I=list(range(n));cr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);A=sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n))
    if A<0:I=I[::-1]
    T=[];g=0
    while len(I)>3 and g<9999:
        g+=1;ok=False
        for k in range(len(I)):
            a,b,c=I[k-1],I[k],I[(k+1)%len(I)]
            if cr(P[a],P[b],P[c])<=1e-12:continue
            if any(cr(P[a],P[b],P[j])>=-1e-12 and cr(P[b],P[c],P[j])>=-1e-12 and cr(P[c],P[a],P[j])>=-1e-12 for j in I if j not in(a,b,c)):continue
            T.append((a,b,c));I.pop(k);ok=True;break
        if not ok:I.pop(0)
    if len(I)==3:T.append(tuple(I))
    return T
_ico={}
def ico(sub):
    if sub in _ico:return _ico[sub]
    t=(1+5**.5)/2;V=[(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)];V=[np.array(v)/np.linalg.norm(v) for v in V];F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    for _ in range(sub-1):
        m={};N=[]
        def mid(a,b):
            k=(min(a,b),max(a,b))
            if k not in m:v=V[a]+V[b];V.append(v/np.linalg.norm(v));m[k]=len(V)-1
            return m[k]
        for a,b,c in F:x,y,z=mid(a,b),mid(b,c),mid(c,a);N+=[(a,x,z),(b,y,x),(c,z,y),(x,y,z)]
        F=N
    _ico[sub]=(np.array(V),np.array(F));return _ico[sub]
class Kit:
    def __init__(s):s.V=[];s.C=[];s.X=[];s.E=[];s.lamps=[]
    @staticmethod
    def rgb(h):
        if isinstance(h,str):h=h.lstrip('#');h=[int(h[i:i+2],16)/255 for i in(0,2,4)]
        return [c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4 for c in h]
    def add(s,P,F,col,tex='flat',em=0.,m=None):
        """triangles F over points P"""
        P=np.asarray(P,float);F=np.asarray(F,int)
        if m is not None:P=m@P
        v=P[F];ok=np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1)>1e-9;v=v[ok];n=len(v);s.V.append(v);s.C.append(np.tile(s.rgb(col),(n,1)));s.X.append(np.full(n,TEX.index(tex)));s.E.append(np.full(n,float(em)))
    def quads(s,P,Q,col,tex='flat',em=0.,m=None):Q=np.asarray(Q,int);s.add(P,np.concatenate([Q[:,[0,1,2]],Q[:,[0,2,3]]]),col,tex,em,m)
    def box(s,x,y,z,w,d,h,col,tex='flat',bevel=.02,rz=0.,em=0.,rx=0.,ry=0.,**_):
        """centre x,y ; bottom z ; softened edges"""
        b=min(bevel,w*.3,d*.3,h*.3);a=np.array([w,d,h])/2;M=Matrix.T(x,y,z+h/2)@Matrix.R(rz,'Z')@Matrix.R(rx,'X')@Matrix.R(ry,'Y');sg=np.array([[i,j,k] for i in(-1,1) for j in(-1,1) for k in(-1,1)],float)
        if b<=1e-5:
            Q=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)];s.quads(sg*a,Q,col,tex,em,M);return
        P=np.concatenate([sg*(a-b*(1-np.eye(3)[k])) for k in range(3)]);F=[]     # corner i has one point per axis: i+8k lies on the face of axis k
        fc={0:[(0,1,3,2),(4,6,7,5)],1:[(0,4,5,1),(2,3,7,6)],2:[(0,2,6,4),(1,5,7,3)]}
        for k in range(3):F+=[tuple(i+8*k for i in q) for q in fc[k]]
        idx=lambda i:int((sg[i][0]>0)*4+(sg[i][1]>0)*2+(sg[i][2]>0))
        for e in range(3):
            o,r=[(1,2),(0,2),(0,1)][e]
            for i in range(8):
                if sg[i][e]<0:
                    j=[q for q in range(8) if sg[q][o]==sg[i][o] and sg[q][r]==sg[i][r] and sg[q][e]>0][0];F.append((i+8*o,j+8*o,j+8*r,i+8*r))
        T=[];c=np.zeros(3)
        for q in F:T+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])]
        T+=[(i,i+8,i+16) for i in range(8)];T=np.array(T);v=P[T];n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);fl=(n*v.mean(1)).sum(1)<0;T[fl]=T[fl][:,::-1];s.add(P,T,col,tex,em,M)
    def ring(s,rings,col,tex='flat',em=0.,m=None,caps=True):
        """a skin over rings of n points each"""
        R=np.asarray(rings,float);k,n=R.shape[:2];P=R.reshape(-1,3);Q=[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(k-1) for j in range(n)];s.quads(P,Q,col,tex,em,m)
        if caps:
            for r,f in((R[0],-1),(R[-1],1)):c=r.mean(0);q=np.r_[r,[c]];T=np.array([[j,(j+1)%n,n] for j in range(n)]);s.add(q,T if f>0 else T[:,::-1],col,tex,em,m)
    def cyl(s,x,y,z,r,h,col,tex='flat',r2=None,n=20,axis='z',em=0.,bevel=0.,rz=0.,caps=True,**_):
        r2=r if r2 is None else r2;a=np.arange(n)/n*2*np.pi;c=np.stack([np.cos(a),np.sin(a)],1);b=min(bevel,h*.3,r*.5);pr=[(r,-h/2),(r2,h/2)] if b<=0 else [(r-b,-h/2),(r,-h/2+b),(r2,h/2-b),(r2-b,h/2)];R=[np.c_[c*q,np.full(n,t)] for q,t in pr];M=Matrix.T(x,y,z+(h/2 if axis=='z' else 0))@Matrix.R(rz,'Z')@{'z':Matrix(),'x':Matrix.R(math.pi/2,'Y'),'y':Matrix.R(-math.pi/2,'X')}[axis];s.ring(R,col,tex,em,M,caps)
    def lathe(s,x,y,z,prof,col,tex='flat',n=22,em=0.,m=None):
        """prof: [(radius, height), ...] turned round the upright axis"""
        a=np.arange(n)/n*2*np.pi;s.ring([np.stack([np.cos(a)*r,np.sin(a)*r,np.full(n,float(h))],1) for r,h in prof],col,tex,em,(Matrix.T(x,y,z)@m) if m else Matrix.T(x,y,z))
    def ball(s,x,y,z,r,col,tex='flat',sub=3,sq=(1,1,1),rough=0.,f=1.5,em=0.,**_):
        P,F=ico(max(1,sub));P=P.copy()
        if rough:o=np.array([x*1.7,y*2.3,z*1.1]);P=P*(1+rough*vnoise(P*f+o)+rough*.4*vnoise(P*f*2.7+o,1))[:,None]
        s.add(P*r*np.asarray(sq)+[x,y,z],F,col,tex,em)
    def tube(s,pts,r,col,n=8,tex='flat',em=0.):
        P=np.asarray(pts,float);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-12;up=np.where(np.abs(t[:,2:3])<.9,[[0,0,1.]],[[1.,0,0]]);a=np.cross(t,up);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-12
        for i in range(1,len(P)):q=a[i-1]-(a[i-1]@t[i])*t[i];a[i]=q/(np.linalg.norm(q)+1e-12)
        b=np.cross(t,a);k=np.arange(n)/n*2*np.pi;R=np.broadcast_to(np.asarray(r,float),len(P));s.ring([P[i]+R[i]*(np.cos(k)[:,None]*a[i]+np.sin(k)[:,None]*b[i]) for i in range(len(P))],col,tex,em)
    def poly(s,pts,depth,col,tex='flat',m=None,em=0.,**_):
        """outline in (x,z), pushed along y by depth"""
        p=np.asarray(pts,float);n=len(p);T=np.array(earclip(p));a=np.c_[p[:,0],np.zeros(n),p[:,1]];b=a+[0,depth,0];ar=sum(p[i,0]*p[(i+1)%n,1]-p[(i+1)%n,0]*p[i,1] for i in range(n));s.add(np.r_[a,b],np.r_[T if depth>0 else T[:,::-1],(T[:,::-1] if depth>0 else T)+n],col,tex,em,m)
        Q=np.array([[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]);Q=Q if (ar>0)==(depth>0) else Q[:,::-1];s.quads(np.r_[a,b],Q,col,tex,em,m)
    def leaves(s,c,r,n,cols,size=.22,sq=(1,1,.72),seed=0):
        N=np.random.default_rng(seed+int(abs(c[0]*97+c[1]*31+c[2]*7)));V=[]
        d=N.normal(size=(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);p=np.asarray(c)+d*r*N.uniform(.82,1.12,(n,1))*np.asarray(sq);a=np.cross(d,N.normal(size=(n,3)));a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(d,a)*.8+d*N.uniform(-.2,.7,(n,1));L=N.uniform(.75,1.3,(n,1))*size;w=L*.33;P=np.stack([p-b*L*.5,p-a*w+d*.02,p+b*L*.5,p+a*w+d*.02],1)
        for i,h in enumerate(cols):q=P[i::len(cols)];s.quads(q.reshape(-1,3),np.arange(len(q)*4).reshape(-1,4),h,'flat')
    def lamp(s,p,power=26.,col=(1.,.62,.32)):
        """a small always-on light, baked into the place"""
        s.lamps.append((*p,power,*col))
    def arrays(s):return np.concatenate(s.V).astype('f4'),np.concatenate(s.C).astype('f4'),np.concatenate(s.X).astype('i2'),np.concatenate(s.E).astype('f4')
