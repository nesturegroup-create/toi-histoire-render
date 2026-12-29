"""Voice: the maker's own MP3 (words found automatically) or a ready Hindi/English voice."""
import os,re,json,sys,subprocess,tarfile,unicodedata,urllib.request,hashlib,wave,numpy as np
from .native import CACHE
from .sound import R,decode
KURL='https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_0.tar.bz2'
VOICES=dict(purush=34,purush2=33,mahila=31,mahila2=32)          # Hindi voices of Kokoro 82M (Apache-2.0)
def fetch(url,want,d,say=print):
    """download an archive once and keep only the wanted files"""
    os.makedirs(d,exist_ok=True)
    if all(os.path.exists(os.path.join(d,w)) for w in want):return d
    tmp=os.path.join(d,'dl.tar.bz2');say(f'  download: {url.split("/")[-1]} (ek hi baar)')
    if subprocess.run(['curl','-fsSL','--retry','3','-C','-','-m','560','-o',tmp,url]).returncode:urllib.request.urlretrieve(url,tmp)
    with tarfile.open(tmp) as z:
        for k in z:
            b=os.path.basename(k.name)
            if b in want and k.isfile():
                with z.extractfile(k) as a,open(os.path.join(d,b+'.part'),'wb') as f:
                    while(q:=a.read(1<<20)):f.write(q)
                os.replace(os.path.join(d,b+'.part'),os.path.join(d,b))
    os.remove(tmp);return d
def kokoro():return fetch(KURL,('model.onnx','voices.bin','tokens.txt'),os.path.join(CACHE,'kokoro'))
_k=None
def say(text,voice='purush',speed=1.12,pitch=1.,lang='hi'):
    """text -> 48 kHz array. voice: a name, a number or a mix like {'purush':.6,'purush2':.4}. pitch .9 = deeper"""
    global _k
    if _k is None:
        import onnxruntime as ort
        from piper.phonemize_espeak import EspeakPhonemizer
        d=kokoro();tok={}
        for l in open(d+'/tokens.txt',encoding='utf8').read().split('\n'):
            if l:k,v=l.rsplit(' ',1);tok[k if k else ' ']=int(v)
        o=ort.SessionOptions();o.log_severity_level=3;_k=(ort.InferenceSession(d+'/model.onnx',o,providers=['CPUExecutionProvider']),np.fromfile(d+'/voices.bin','f4').reshape(-1,510,256),tok,EspeakPhonemizer())
    s,V,tok,ph=_k;mix={voice:1.} if not isinstance(voice,dict) else voice;st=sum(w*V[VOICES.get(q,q)] for q,w in mix.items())/sum(mix.values());p=''.join(''.join(q) for q in ph.phonemize(lang,text));p=unicodedata.normalize('NFC',p);p=''.join(c if c in tok else unicodedata.normalize('NFD',c) for c in p);ids=[tok[c] for c in p if c in tok][:500]
    n=[i.name for i in s.get_inputs()];a=s.run(None,{n[0]:np.array([[0,*ids,0]],'i8'),n[1]:st[len(ids)][None].astype('f4'),n[2]:np.array([speed/pitch],'f4')})[0].ravel();i=np.flatnonzero(np.abs(a)>.012);a=a[max(0,i[0]-300):i[-1]+1200];m=int(len(a)*R/24000/pitch);return np.interp(np.linspace(0,len(a)-1,m),np.arange(len(a)),a)/np.abs(a).max()*.85
EQ='highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=350:t=q:w=1.2:g=-1.5,equalizer=f=3400:t=q:w=1.1:g=2.5,equalizer=f=9000:t=h:w=3000:g=1.5,acompressor=threshold=-20dB:ratio=3.2:attack=6:release=90:makeup=2'
def tone(x):
    """broadcast tone and even level"""
    y=decode(wav(x),EQ);return y/np.sqrt(np.mean(y[np.abs(y)>.02]**2))*.168
def wav(x,sr=R):
    import io;b=io.BytesIO();w=wave.open(b,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close();return b.getvalue()
def words(t):return [w for w in re.split(r'\s+',t or '') if re.search(r'\w',w)]
def syl(w):return max(1,len(re.findall(r'[\u0905-\u0914\u0960\u0961\u0915-\u0939\u0958-\u095f]',w))-len(re.findall('\u094d',w))+len(re.findall(r'\d',w))*2) if re.search(r'[\u0900-\u097f]',w) else max(1,len(re.findall(r'[aeiouy]+',w.lower()))+len(re.findall(r'\d',w))*2)
def lay(lines,out,mp3=None,d='.',offset=0.):
    """lines: [(id, text, options)]. options: gap (silence before), at (exact start), voice, speed, pitch, lang.
    Saves the voice track and a table of when every line and word is spoken."""
    T={};W=[]
    if mp3:
        x=decode(mp3,sr=16000);r=align(x,[w for _,t,*_ in lines for w in words(t)],[w for _,t,*_ in lines for w in words(t)]);y=np.concatenate([np.zeros(int(offset*R)),tone(decode(mp3)/max(1e-6,np.abs(decode(mp3)).max())*.85)]);k=0
        for i,t,*_ in lines:
            ws=words(t);q=r[k:k+len(ws)];k+=len(ws);T[i]=[round(q[0][0]+offset,3),round(q[-1][1]+offset,3)];W+=[[i,w,round(a+offset,3),round(b+offset,3)] for w,(a,b,*_) in zip(ws,q)]
    else:
        c=os.path.join(d,'awaaz');os.makedirs(c,exist_ok=True);t=offset;L=[]
        for i,tx,*o in lines:
            o=dict(o[0]) if o else {};gap=o.pop('gap',.12);at=o.pop('at',None);key=hashlib.sha1((tx+json.dumps(o,sort_keys=True,default=str)).encode()).hexdigest()[:10];f=f'{c}/{i}-{key}.npy'
            if not os.path.exists(f):np.save(f,tone(say(tx,**o)).astype('f4'))
            x=np.load(f).astype(float);t=at if at is not None else t+gap;L.append((t,x));e=t+len(x)/R;T[i]=[round(t,3),round(e,3)];ws=words(tx);z=np.cumsum([0]+[syl(w)+(.8 if re.search(r'[,।.!?]$',w) else 0) for w in ws]);W+=[[i,w,round(t+(e-t)*z[q]/z[-1],3),round(t+(e-t)*z[q+1]/z[-1],3)] for q,w in enumerate(ws)];t=e
        y=np.zeros(int((t+.5)*R))
        for a,x in L:p=int(a*R);y[p:p+len(x)]+=x[:len(y)-p]
    n=R//60;m=len(y)//n;e=np.sqrt((y[:m*n].reshape(m,n)**2).mean(1));e=np.clip(e/.17,0,1.2);np.save(out+'.npy',y.astype('f4'));json.dump(dict(lines=T,words=W,env=[round(float(q),2) for q in e],end=round(len(y)/R,2)),open(out+'.json','w'),ensure_ascii=False);return T

# ------------------------------------------------------------------ when is every word spoken
AURL='https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12.tar.bz2'
def align(x16,text,spoken):
    """[[start,end,score]] for each word; a speech model first, pauses as the fallback"""
    r=None
    try:d=fetch(AURL,('model.int8.onnx','tokens.txt'),os.path.join(CACHE,'align'));r=ctc(x16,spoken,(d+'/model.int8.onnx',d+'/tokens.txt'))
    except Exception as e:print('  (shabd-naap model nahi chala:',str(e)[:90],') -> khamoshi se naap raha hoon')
    if r is None:r=by_pauses(x16,text,spoken)
    elif np.mean([q[2] for q in r])<-5.2:print('  DHYAN DO: awaaz script se alag lag rahi hai. Script ya MP3 check karo.')
    for i in range(1,len(r)):r[i][0]=max(r[i][0],r[i-1][0]+.04)
    for i in range(len(r)):r[i][1]=max(r[i][0]+.06,min(r[i][1],r[i+1][0] if i+1<len(r) else len(x16)/16000))
    return r
def logits(x, path):
    import onnxruntime as ort
    o = ort.SessionOptions(); o.log_severity_level = 3; s = ort.InferenceSession(path, o, providers=['CPUExecutionProvider']); x = ((x - x.mean()) / (x.std() + 1e-7)).astype(np.float32); C, V, out, p = 24 * 16000, 2 * 16000, [], 0
    while p < len(x):
        a, b = max(0, p - V), min(len(x), p + C + V); y = s.run(None, {s.get_inputs()[0].name: x[a:b][None]})[0][0]; r = (b - a) / len(y); i0, i1 = round((p - a) / r), round((min(p + C, len(x)) - a) / r); out.append((y[i0:i1], p / 16000, r / 16000)); p += C
    return out

def ctc(voice16, spoken, paths):
    tok = {}
    for l in open(paths[1], encoding='utf8').read().split('\n'):
        if ' ' in l: k, v = l.rsplit(' ', 1); tok[k if k else ' '] = int(v)
    parts = logits(voice16, paths[0]); L = np.concatenate([p[0] for p in parts]); TM = np.concatenate([p[1] + (np.arange(len(p[0])) + .5) * p[2] for p in parts]); L = L - np.logaddexp.reduce(L, 1, keepdims=True)
    blank = 0; ids, own = [], []
    for wi, w in enumerate(spoken):
        g = [tok[c] for c in unicodedata.normalize('NFD', w.lower()) if c in tok and c != ' ' and re.match(r'[\w\u0900-\u0dff]', c)] or None
        if g is None: g = [-1]
        ids += g; own += [wi] * len(g)
        if ' ' in tok and wi < len(spoken) - 1: ids.append(tok[' ']); own.append(-1)
    n = len(ids); S = 2 * n + 1; Tn = len(L)
    if Tn < n: return None
    E = np.full((Tn, S), 0., np.float32); E[:, 0::2] = L[:, [blank]]; ia = np.array(ids); E[:, 1::2] = np.where(ia >= 0, L[:, np.maximum(ia, 0)], L.max(1, keepdims=True) - 2)
    sp = np.array([o == -1 for o in own]); dp = np.full(S, -1e9); dp[0] = E[0, 0]; dp[1] = E[0, 1]; bt = np.zeros((Tn, S), np.int8); same = np.zeros(S, bool); same[3::2] = ia[1:] == ia[:-1]
    for t in range(1, Tn):
        a = dp; b = np.concatenate([[-1e9], dp[:-1]]); c = np.concatenate([[-1e9, -1e9], dp[:-2]]); c[0::2] = -1e9; c[same] = -1e9
        m = np.stack([a, b, c]); k = m.argmax(0); bt[t] = k; dp = m[k, np.arange(S)] + E[t]
    s = S - 1 if dp[-1] > dp[-2] else S - 2; path = np.zeros(Tn, int)
    for t in range(Tn - 1, -1, -1): path[t] = s; s -= int(bt[t, s])
    res = []; own = np.array(own)
    for wi in range(len(spoken)):
        st = np.where(own == wi)[0]; f = np.where((path >= 2 * st[0] + 1) & (path <= 2 * st[-1] + 1))[0]; g = np.where((path % 2 == 1) & (path >= 2 * st[0] + 1) & (path <= 2 * st[-1] + 1))[0]
        if not len(g): return None
        res.append([TM[g[0]] - .03, TM[g[-1]] + .05, float(np.mean(E[g, path[g]]))])
    return res

def pauses(x, sr=16000):
    h = 160; r = np.sqrt(np.convolve(x ** 2, np.ones(400) / 400, 'same')[::h] + 1e-12); th = max(np.percentile(r, 15) * 2.4, np.percentile(r, 92) * .07); v = r > th; seg = []; i = 0
    while i < len(v):
        if v[i]:
            j = i
            while j < len(v) and v[j]: j += 1
            if seg and i - seg[-1][1] < 14: seg[-1][1] = j
            elif j - i > 5: seg.append([i, j])
            i = j
        else: i += 1
    return [(a / 100, b / 100) for a, b in seg] or [(0, len(x) / sr)]

def by_pauses(x, text, spoken):
    seg = pauses(x); n = len(spoken); w = np.array([syl(q) for q in spoken], float); cum = np.concatenate([[0], np.cumsum(w)]); tot = sum(b - a for a, b in seg); rate = tot / cum[-1]
    pun = [0 if re.search(r'[.!?।…]["\']?$', q) else .25 if re.search(r'[,;:—-]$', q) else 1.1 for q in text]; k = len(seg); stop = np.concatenate([[0], np.cumsum([1. if p == 0 else .25 if p == .25 else 0 for p in pun])])
    while k > n: g = min(range(k - 1), key=lambda i: seg[i + 1][0] - seg[i][1]); seg[g] = (seg[g][0], seg[g + 1][1]); seg.pop(g + 1); k -= 1
    D = np.full((k + 1, n + 1), 1e9); B = np.zeros((k + 1, n + 1), int); D[0, 0] = 0
    done = 0.
    for j in range(1, k + 1):
        done += seg[j - 1][1] - seg[j - 1][0]; gap = seg[j][0] - seg[j - 1][1] if j < k else 1.
        d = seg[j - 1][1] - seg[j - 1][0]
        for i in range(j, n - (k - j) + 1):
            e = (cum[i] - cum[:i]) * rate; c = D[j - 1, :i] + ((e - d) / (min(d, 1.2) + .35)) ** 2 * 5 + ((cum[i] * rate - done) / .8) ** 2 + (0 if j == k and i == n else pun[i - 1] * (min(gap, .6) / .3) ** 2) + .35 * (stop[i - 1] - stop[:i]); q = int(np.argmin(c)); D[j, i] = c[q]; B[j, i] = q
    cut = [n]
    for j in range(k, 0, -1): cut.append(B[j, cut[-1]])
    cut = cut[::-1]; res = []
    for j in range(k):
        a, b = seg[j]; i0, i1 = cut[j], cut[j + 1]; z = cum[i1] - cum[i0]
        for i in range(i0, i1): res.append([a + (b - a) * (cum[i] - cum[i0]) / z, a + (b - a) * (cum[i + 1] - cum[i0]) / z, 0.])
    return res

