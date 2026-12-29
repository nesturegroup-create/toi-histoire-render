"""Compile the small C core once and load it."""
import os,sys,ctypes,subprocess,shutil,hashlib,platform
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));_L=None
CACHE=os.environ.get('KAHANI_CACHE') or os.path.join(os.path.expanduser('~'),'.cache','toi-histoire')
def ptr(a):return None if a is None else a.ctypes.data_as(ctypes.c_void_p)
def threads():
    try:return max(1,len(os.sched_getaffinity(0)))
    except AttributeError:return os.cpu_count() or 1
def compilers():
    o=[[c] for c in('gcc','cc','clang') if shutil.which(c)]
    try:import ziglang;o.append([sys.executable,'-m','ziglang','cc'])
    except ImportError:pass
    return o
def build(force=False):
    src=[os.path.join(HERE,f) for f in('cine.c','bake.c')];h=hashlib.sha1(b''.join(open(f,'rb').read() for f in src)+platform.machine().encode()+platform.node().encode()).hexdigest()[:12];os.makedirs(CACHE,exist_ok=True);out=os.path.join(CACHE,f'core-{h}.so')
    if os.path.exists(out) and not force:return out
    err=''
    for c in compilers():
        for fl in(['-march=x86-64-v2'],[]):
            r=subprocess.run(c+['-O3','-ffast-math','-fno-finite-math-only','-shared','-fPIC','-pthread','-std=gnu11',*fl,'-o',out+'.tmp',*src,'-lm'],capture_output=True,text=True)
            if r.returncode==0:
                try:ctypes.CDLL(out+'.tmp')
                except OSError as e:err=str(e);continue
                os.replace(out+'.tmp',out);return out
            err=r.stderr[-600:]
    raise RuntimeError('C compiler nahi mila ya chala nahi: '+err)
def lib():
    global _L
    if _L is None:_L=ctypes.CDLL(build())
    return _L
