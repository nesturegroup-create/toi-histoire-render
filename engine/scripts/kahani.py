#!/usr/bin/env python3
"""TOI Histoire studio. Usage: python3 kahani.py COMMAND [project folder] [options]
 setup                 first-time preparation (checks, small downloads)
 naya  DIR             start a new story folder from the template
 awaaz DIR             make or read the voice, print when every line is spoken   [--shabd: every word]
 cast  DIR             sheet of all people of the story                          -> cast.jpg
 photo DIR 3.2 7.5 ..  still pictures at these seconds                           -> photo.jpg
 patti DIR s4          one shot as a strip of 8 pictures (motion check)          -> patti.jpg
 pura  DIR             two pictures of every shot on one sheet                   -> pura.jpg
 sound DIR             music, effects and final mix                              -> mix.wav
 render DIR [--size 1920x1080|3840x2160] [--budget 540] [--tukda 2/8]   draws frames; run again until it says PURA HO GAYA, then writes the video
 jaanch DIR            checks picture, sound level and timing of the finished video
 darwaza DIR script|shots|sound|final   quality gate: PASS or a list of what to fix (exit code 1)
 jodo OUT.mp4 DIR1 DIR2 ..   joins finished parts of a long film into one video
 thumb DIR 5.2         4K still for the thumbnail                                -> thumbnail.png"""
import sys,os,time,json,importlib.util,subprocess,math,glob,shutil,faulthandler
faulthandler.enable()
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
NEED=dict(numpy='numpy',scipy='scipy',cv2='opencv-python-headless',cairo='pycairo',xatlas='xatlas',onnxruntime='onnxruntime',piper='piper-tts',imageio_ffmpeg='imageio-ffmpeg')
def setup():
    miss=[p for m,p in NEED.items() if importlib.util.find_spec(m) is None]
    if miss:
        print('Zaroori cheezein daal raha hoon:',', '.join(miss));base=[sys.executable,'-m','pip','install','-q',*miss]
        for ex in([],['--break-system-packages'],['--user','--break-system-packages']):
            if subprocess.run(base+ex,capture_output=True,text=True).returncode==0:break
        else:print('pip se install nahi hua. Ye packages khud daalo:',' '.join(miss));return 1
        importlib.invalidate_caches()
    from engine import native
    if not native.compilers():
        for ex in([],['--break-system-packages'],['--user','--break-system-packages']):
            if subprocess.run([sys.executable,'-m','pip','install','-q','ziglang',*ex],capture_output=True).returncode==0:break
        importlib.invalidate_caches()
    native.build();from engine import sound;sound.ff();print('Engine taiyar.')
    if '--bina-awaaz' not in sys.argv:
        from engine import voice
        try:voice.kokoro();print('Awaaz taiyar.')
        except Exception as e:print('Awaaz ka model download nahi hua (',str(e)[:80],'). Apna MP3 dene par bhi video ban jayega.')
    print('SETUP PURA.')
def load(d):
    d=os.path.abspath(d);sys.path.insert(0,d);os.chdir(d);sp=importlib.util.spec_from_file_location('kahani_film',os.path.join(d,'film.py'));m=importlib.util.module_from_spec(sp);sys.modules['kahani_film']=m;sp.loader.exec_module(m);m.Kahani.dir=d;return m
def opt(n,df=None):return sys.argv[sys.argv.index(n)+1] if n in sys.argv else df
def awaaz(d):
    m=load(d);from engine import voice;mp3=getattr(m,'MP3',None);T=voice.lay(m.LINES,'awaaz',mp3,'.',getattr(m,'SHURU',.15));j=json.load(open('awaaz.json'));print(f"Awaaz {j['end']} second. Har line ka samay:")
    for i,t,*_ in m.LINES:print(f'  {i:5s} {T[i][0]:7.2f} - {T[i][1]:7.2f}  {t}')
    if '--shabd' in sys.argv:print('  '.join(f'{w}@{a:.2f}' for _,w,a,b in j['words']))
    e=m.Kahani.cuts[-1][1] if m.Kahani.cuts else 0
    if e and e<j['end']-.4:print(f'DHYAN DO: video {e} s par khatam hoti hai par awaaz {j["end"]} s tak hai.')
def grid(ims,n):
    import numpy as np;h,w=ims[0].shape[:2];ims=ims+[np.zeros_like(ims[0])]*(-len(ims)%n);return np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)])
def save(f,im):import cv2;cv2.imwrite(f,im[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,90]);print('->',os.path.abspath(f))
def label(im,t):import cv2;cv2.putText(im,t,(8,24),0,.7,(0,0,0),4);cv2.putText(im,t,(8,24),0,.7,(255,255,255),2);return im
def cast(d):
    m=load(d);import numpy as np;from engine.toon import Pen,face;from engine.render import cam;from engine import moves as M;F=m.Kahani();n=len(F.T);W,H=max(900,260*n),560;out=[]
    for row in range(2):
        C=cam((0,-4.6 if row==0 else -2.2,1.0 if row==0 else 1.35),(0,0,.86 if row==0 else 1.33),2*math.degrees(math.atan(W/H*.215 if row==0 else W/H*.19)),W,H);im=np.full((H,W,3),(126,200,110) if row==0 else (150,205,240),np.uint8);st=(.94 if row==0 else .40*0+.86)
        for i,(k,c) in enumerate(F.T.items()):
            if row:
                w=W//n;C2=cam((0,-1.75,1.36*c.size),(0,0,1.22*c.size),29,w,H);p=Pen(w,H,3);c.draw(p,C2,M.khada(.3),face(('hasna','ghamand','gussa','hairan','dukhi')[i%5]),(0,0),math.pi-.35);x=i*w
            else:w=W;x=0;p=Pen(W,H,3);c.draw(p,C,M.khada(.4*i),face('khush'),((i-(n-1)/2)*st,0),math.pi+(.35 if i%2 else -.35))
            a=p.array().astype('f4');k_=a[...,3:]/255;im[:,x:x+w]=np.clip(im[:,x:x+w]*(1-k_)+a[...,2::-1],0,255).astype(np.uint8)
        out.append(im)
    save('cast.jpg',np.vstack(out))
def photo(d,ts,W=960,H=540,name='photo.jpg',n=None):
    m=load(d);F=m.Kahani();o=[]
    for t in ts:o.append(label(F.frame(int(round(t*30)),W,H).copy(),f'{t:.2f}s'));print(f'  {t:.2f}s',flush=True)
    save(name,grid(o,n or (1 if len(o)==1 else 2)))
def patti(d,s):
    m=load(d);F=m.Kahani();a,b=[(x,y) for n,x,y in F.shots if n==s][0];o=[]
    for i in range(8):t=a+(b-a)*(i+.5)/8;o.append(label(F.frame(int(t*30),640,360).copy(),f'{s} {t:.2f}'))
    save('patti.jpg',grid(o,2))
def pura(d):
    m=load(d);F=m.Kahani();o=[]
    for n,a,b in F.shots:
        for q in(.2,.8):t=a+(b-a)*q;o.append(label(F.frame(int(t*30),480,270).copy(),f'{n} {t:.1f}'))
        print(' ',n,flush=True)
    save('pura.jpg',grid(o,4))
def sound(d):
    m=load(d);import numpy as np;from engine import sound as S;F_=m.Kahani;end=getattr(F_,'END',0) or F_.cuts[-1][1];v=np.load('awaaz.npy').astype(float) if os.path.exists('awaaz.npy') else np.zeros(int(end*S.R));A=S.Effects(end);m.sound(A);k=getattr(m,'MUSIC',{});M=S.Music(end,**k);m.music(M);r=S.mix(v,M.render(),A.B.out(.4,.35),A.hushes,end,'mix.wav',**getattr(m,'MIX',{}));json.dump(sorted(A.log),open('sfx.json','w'));print('mix.wav taiyar |',r,'| effects:',len(A.log))
def worker(a):
    d,k,n,W,H,out,dead=a
    import resource;m=load(d);F=m.Kahani();F.threads=1;end=getattr(F,'END',0) or F.shots[-1][2];T=int(round(end*30));import cv2;c=0;lo,hi=[int(x) for x in os.environ.get('TUKDA',f'0:{T}').split(':')]
    for i in range(lo,min(hi,T)):
        if (i//3)%n!=k:continue
        f=f'{out}/{i:06d}.jpg'
        if os.path.exists(f):continue
        mem=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss;lim=float(os.environ.get('KAHANI_MEM_KB','6500000'))
        if time.time()>dead:print(f'worker {k} time budget khatam frame {i}',flush=True);return c,2
        if mem>lim:print(f'worker {k} memory guard frame {i}: {mem/1e6:.2f} GB > {lim/1e6:.2f} GB',flush=True);return c,3
        print(f'worker {k} frame {i} mem {mem/1e6:.2f} GB',flush=True)
        im=F.frame(i,W,H);ok=cv2.imwrite(f[:-4]+'_.tmp.jpg',im[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,96])
        if not ok or os.path.getsize(f[:-4]+'_.tmp.jpg')==0:print(f'worker {k} frame {i} write fail',flush=True);return c,4
        os.replace(f[:-4]+'_.tmp.jpg',f);c+=1
    return c,0
def render(d):
    W,H=map(int,opt('--size','1920x1080').split('x'));bud=float(opt('--budget','540'));m=load(d);F=m.Kahani;end=getattr(F,'END',0) or F.cuts[-1][1];T=int(round(end*30));out=os.path.abspath(f'frames{H}');os.makedirs(out,exist_ok=True)
    from engine import native,studio;n=int(opt('--workers',max(1,min(native.threads(),6))));src=os.path.getmtime('film.py');[os.remove(p) for p in glob.glob(out+'/*_.tmp.jpg')]
    if '--phir-se' in sys.argv:      # redraw only some shots after a change:  --phir-se s3,s7
        q=opt('--phir-se').split(',');a=0.
        for nm,b in F.cuts:
            if nm in q:[os.path.exists(p) and os.remove(p) for p in(f'{out}/{i:06d}.jpg' for i in range(int(round(a*30)),int(round(b*30))))]
            a=b
    need=T
    if '--tukda' in sys.argv:        # only piece i of k, for several machines at once:  --tukda 2/8
        i,k=map(int,opt('--tukda').split('/'));lo,hi=T*(i-1)//k,T*i//k;os.environ['TUKDA']=f'{lo}:{hi}';need=hi-lo
    have=lambda:sum(os.path.exists(f'{out}/{i:06d}.jpg') for i in range(*[int(x) for x in os.environ.get('TUKDA',f'0:{T}').split(':')]))
    dead=time.time()+bud;t0=time.time();n0=have()
    while time.time()<dead and have()<need:
        before=have()
        ps=[subprocess.Popen([sys.executable,os.path.abspath(__file__),'_w',os.getcwd(),str(k),str(n),str(W),str(H),out,str(dead)],env={**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1'}) for k in range(n)];rc=[p.wait() for p in ps]
        print(f'render round: frames {before} -> {have()} of {need}, worker codes {rc}',flush=True)
        if have()==before and any(rc):print('Render ruk gaya, upar worker frame aur code dekho.');return 1
    c=have();sp=(time.time()-t0)/max(1,c-n0)
    if need<T and c>=need:print(f'TUKDA PURA: {need} frames in',out);return 0
    if c<need:print(f'{c}/{need} frames ({100*c//need}%). Lagbhag {math.ceil((need-c)*sp/60)} minute aur. YAHI COMMAND DOBARA CHALAO.');return 1
    from engine import sound as S;nm=getattr(m,'NAAM','video');f=f'{nm}-{ {2160:"4k",1080:"1080p"}.get(H,str(H)+"p")}.mp4';au=['-i','mix.wav'] if os.path.exists('mix.wav') else []
    r=subprocess.run([S.ff(),'-y','-v','error','-framerate','30','-i',out+'/%06d.jpg',*au,'-t',f'{T/30:.4f}','-c:v','libx264','-preset','medium' if H<=1080 else 'fast','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',*(['-c:a','aac','-b:a','256k'] if au else []),'-movflags','+faststart',f]);print('PURA HO GAYA ->' if r.returncode==0 else 'encode fail',os.path.abspath(f))
def jaanch(d):
    import re,numpy as np,cv2;sp=load(d);from engine import sound as S;v=sorted(glob.glob('*-4k.mp4')+glob.glob('*-1080p.mp4')+glob.glob('*p.mp4'),key=os.path.getmtime)[-1];x=subprocess.run([S.ff(),'-hide_banner','-i',v,'-af','ebur128=peak=true','-vf','blackdetect=d=0.4,freezedetect=n=0.0008:d=1.6','-f','null','-'],capture_output=True,text=True).stderr;I=re.findall(r'I:\s+(-?[\d.]+) LUFS',x)[-1];P=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',x);print('file:',v);print('avaaz ka level:',I,'LUFS (theek: -16 se -14) | sabse tez:',P[-1] if P else '?','dBFS (theek: -1 se neeche)')
    print('lambai:',re.search(r'Duration: ([\d:.]+)',x).group(1),'|',re.search(r'Video: .*',x).group(0)[:90]);[print('kaala hissa:',q) for q in re.findall(r'black_start:.*',x)];[print('ruka hua hissa:',q) for q in re.findall(r'freeze_(?:start|duration): [\d.]+',x)];c=[0]+[b for _,b in sp.Kahani.cuts];L=np.diff(c);print(f'shots: {len(L)} | beech ka shot {np.median(L):.2f} s | sabse lamba {L.max():.2f} s')
    if os.path.exists('stems.json'):print('level:',open('stems.json').read())
def thumb(d,t):m=load(d);F=m.Kahani();import cv2;im=F.frame(int(t*30),3840,2160);cv2.imwrite('thumbnail.png',im[:,:,::-1]);cv2.imwrite('thumbnail.jpg',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA)[:,:,::-1],[1,92]);print('-> thumbnail.png, thumbnail.jpg (1280x720)')
def darwaza(d,g):
    from darwaza import run;return run(load(d),g,HERE)
def jodo(out,ds):
    """joins parts: every part must have the same size; loudness was already set per part"""
    from engine import sound as S;L=[]
    for d in ds:
        v=sorted(glob.glob(os.path.join(d,'*p.mp4'))+glob.glob(os.path.join(d,'*-4k.mp4')),key=os.path.getmtime)
        if not v:print('Is hisse ki video nahi mili:',d);return 1
        L.append(os.path.abspath(v[-1]))
    t=out+'.txt';open(t,'w').write(''.join("file '"+p.replace("'","'\\''")+"'\n" for p in L));r=subprocess.run([S.ff(),'-y','-v','error','-f','concat','-safe','0','-i',t,'-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',out]);os.remove(t);print('JUD GAYA ->' if r.returncode==0 else 'jodna fail',os.path.abspath(out));return r.returncode
if __name__=='__main__':
    a=sys.argv[1:]
    if not a or a[0] in('-h','--help'):print(__doc__);sys.exit()
    c=a[0]
    if c=='setup':sys.exit(setup() or 0)
    if c=='_w':n,rs=worker((a[1],int(a[2]),int(a[3]),int(a[4]),int(a[5]),a[6],float(a[7])));print(f'worker done frames {n} code {rs}',flush=True);sys.exit(rs)
    d=a[1]
    if c=='jodo':sys.exit(jodo(a[1],a[2:]))
    if c=='darwaza':sys.exit(darwaza(d,a[2] if len(a)>2 else 'script'))
    if c=='naya':os.makedirs(d,exist_ok=True);f=os.path.join(d,'film.py');os.path.exists(f) or shutil.copy(os.path.join(HERE,'..','examples','namoona','film.py'),f);print('->',os.path.abspath(f));sys.exit()
    if c=='photo':photo(d,[float(x) for x in a[2:] if not x.startswith('-')])
    elif c=='patti':patti(d,a[2])
    elif c=='thumb':thumb(d,float(a[2]))
    else:sys.exit(dict(awaaz=awaaz,cast=cast,pura=pura,sound=sound,render=render,jaanch=jaanch)[c](d) or 0)
