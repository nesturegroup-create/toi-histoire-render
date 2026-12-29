#!/usr/bin/env python3
"""Measures a reference video FILE the user gives: every cut, shot length, camera movement, loudness.
python3 naap.py VIDEO [--from 0 --to 60] [--sach film.py]   --sach compares with the known cuts of our own film (self-test)"""
import sys,re,json,subprocess,numpy as np,cv2
def opt(n,d):return sys.argv[sys.argv.index(n)+1] if n in sys.argv else d
def read(f,a,b):
    c=cv2.VideoCapture(f);fps=c.get(5) or 30;c.set(cv2.CAP_PROP_POS_MSEC,a*1000);G=[];H=[]
    while True:
        ok,x=c.read()
        if not ok or (b and len(G)/fps+a>=b):break
        x=cv2.resize(x,(320,180),interpolation=cv2.INTER_AREA);G.append(cv2.cvtColor(x,6));h=cv2.calcHist([cv2.cvtColor(x,40)],[0,1,2],None,[12,6,6],[0,180,0,256,0,256]).ravel();H.append(h/h.sum())
    return fps,np.array(G),np.array(H)
def cuts(G,H,fps):
    """a cut = the picture before and after cannot be matched even when it moves"""
    out=[];d=np.abs(np.diff(H,axis=0)).sum(1);p=np.array([np.abs(a.astype('f4')-b).mean() for a,b in zip(G,G[1:])])
    for i in range(1,len(p)-1):
        w=np.r_[p[max(0,i-6):i],p[i+1:i+7]]
        if p[i]<9 or p[i]<2.2*np.median(w)+2 or p[i]<p[max(0,i-3):i+4].max():continue
        o=cv2.ORB_create(400);k1,e1=o.detectAndCompute(G[i],None);k2,e2=o.detectAndCompute(G[i+1],None);inl=0
        if e1 is not None and e2 is not None and len(k1)>8 and len(k2)>8:
            m=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(e1,e2)
            if len(m)>7:
                M,q=cv2.estimateAffinePartial2D(np.float32([k1[x.queryIdx].pt for x in m]),np.float32([k2[x.trainIdx].pt for x in m]),ransacReprojThreshold=3);inl=int(q.sum()) if q is not None else 0
        if inl<.22*min(len(k1),len(k2)) and (d[i]>.12 or p[i]>28):out.append(i+1)
    return out
def motion(G,a,b,fps):
    """global zoom (% per second) and slide (% of width per second), from background points"""
    a,b=a+1,b-2
    if b-a<4:return None
    p=cv2.goodFeaturesToTrack(G[a],300,.01,6);st=max(1,(b-a)//12);T=np.eye(3)
    for i in range(a,b-st+1,st):
        p=cv2.goodFeaturesToTrack(G[i],300,.01,6)
        if p is None or len(p)<12:return None
        n,s,_=cv2.calcOpticalFlowPyrLK(G[i],G[i+st],p,None);o=s.ravel()>0
        if o.sum()<10:return None
        M,_=cv2.estimateAffinePartial2D(p[o],n[o],ransacReprojThreshold=1.5)
        if M is None:return None
        T=np.vstack([M,[0,0,1]])@T
    s=np.hypot(T[0,0],T[1,0]);c=T@np.array([160,90,1.]);t=(b-a)/fps;return (s-1)*100/t,np.hypot(c[0]-160,c[1]-90)/3.2/t
if __name__=='__main__':
    f=sys.argv[1];a=float(opt('--from',0));b=float(opt('--to',0));fps,G,H=read(f,a,b);C=cuts(G,H,fps);E=[0,*C,len(G)];L=np.diff(E)/fps;Z=[motion(G,x,y,fps) for x,y in zip(E,E[1:])];V=[z for z in Z if z];mv=[abs(z[0])>1.5 or z[1]>1.5 for z in V]
    r=dict(seconds=round(len(G)/fps,1),cuts=len(C),shots=len(L),median=round(float(np.median(L)),2),mean=round(float(L.mean()),2),shortest=round(float(L.min()),2),longest=round(float(L.max()),2),moving_share=round(float(np.mean(mv)),2) if V else None,push_in=round(float(np.mean([z[0]>1.5 for z in V])),2) if V else None,measured_shots=len(V));print(json.dumps(r));print('cut times:',' '.join(f'{a+c/fps:.2f}' for c in C))
    if '--sach' in sys.argv:
        t=[float(x) for x in re.findall(r"\('[a-z]\d+',([\d.]+)\)",re.search(r'cuts=\[(.*?)\]',open(opt('--sach','')).read(),re.S).group(1))][:-1];k=[c/fps+a for c in C];hit=sum(any(abs(x-y)<.07 for y in k) for x in t);print(f'SELF-TEST: {hit}/{len(t)} true cuts found, {sum(not any(abs(x-y)<.07 for x in t) for y in k)} false')
