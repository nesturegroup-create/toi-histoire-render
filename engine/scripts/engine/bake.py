"""Turn a Kit into a ready place: unwrap once, light it once, keep it in the cache."""
import os,sys,time,ctypes,hashlib,numpy as np,cv2
from .native import lib,ptr,threads
def unwrap(V):
    """light-map coordinates, one flat patch per smooth piece"""
    import xatlas
    n=len(V);P=V.reshape(-1,3);k=np.round(P*2000).astype(np.int64);_,i,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.ravel().reshape(-1,3).astype('u4');at=xatlas.Atlas();at.add_mesh(P[i],inv);co=xatlas.ChartOptions();co.max_cost=2.;co.max_iterations=1;po=xatlas.PackOptions();po.resolution=2048;po.padding=3;po.bruteForce=False;at.generate(chart_options=co,pack_options=po);vm,idx,uv=at[0]
    return uv[idx].astype('f4'),at.width,at.height
def make(kit,path,sky=(.62,.42,.62),spp=72,res=2048,say=print):
    t=time.time();V,C,X,E=kit.arrays();n=len(V);uv,aw,ah=unwrap(V);say(f'  jagah: {n} tukde, naksha {round(time.time()-t)} s')
    fn=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12;T=(uv*res).astype('f4');pts=np.zeros((0,3),'f4');own=np.full((res,res),-1,'i4');pos=np.zeros((res,res,3),'f4');L=lib();L.texels(ptr(T),ptr(V.astype('f4').copy()),n,res,ptr(own),ptr(pos));y,x=np.nonzero(own>=0);P=pos[y,x].copy();N=fn[own[y,x]].astype('f4').copy();m=len(P);o0=np.zeros((m,3),'f4');o1=np.zeros((m,3),'f4');lm=np.array(kit.lamps or np.zeros((0,7)),'f4').reshape(-1,7).copy();sk=np.array(sky,'f4');L.bake(ptr(V.astype('f4').copy()),ptr(C.astype('f4').copy()),ptr(E.astype('f4').copy()),n,ptr(P),ptr(N),m,spp,ptr(sk),ptr(lm),len(lm),ptr(o0),ptr(o1),threads())
    for nm,o in(('sky',o0),('lamps',o1)):a=np.zeros((res,res,3),'f4');a[y,x]=np.maximum(o,2e-6);np.save(f'{path}_{nm}.npy',a[::-1].astype('f2'))
    u1=np.where(np.abs(fn).argmax(1)[:,None]==0,V[:,:,1],V[:,:,0]);v1=np.where(np.abs(fn).argmax(1)[:,None]==2,V[:,:,1],V[:,:,2]);np.savez(f'{path}.npz',pos=V.astype('f4'),uv1=np.stack([u1,-v1],2).astype('f4'),uv2=uv.astype('f4'),tex=X,col=C,em=E);say(f'  roshni {m} jagah par, kul {round(time.time()-t)} s')
