"""Quality gates. Every gate prints PASS / FAIL lines with the place to fix and returns 1 when something failed."""
import re,os,sys,json,glob,subprocess,numpy as np
OK=lambda t:print('  PASS ',t)
class Gate:
    def __init__(s):s.bad=0
    def __call__(s,ok,name,why=''):
        if ok:OK(name)
        else:s.bad+=1;print('  FAIL ',name,'->',why)
        return ok
W=lambda t:re.findall(r"[\w\u0900-\u097f]+(?:['’]\w+)?",t)
def script(m,g):
    """pace and shape of the text. Limits come from references/toi-dna.md (measured on six transcripts)"""
    L=m.LINES;txt=' '.join(l[1] for l in L);sent=[W(x) for x in re.split(r'[.!?।…]+',txt) if W(x)];n=np.array([len(x) for x in sent]);R=getattr(m,'NIYAM',{})
    g(np.median(n)<=R.get('jumla',9),f'jumla median {np.median(n):.0f} lafz','9 se kam karo; lambe: '+' | '.join(' '.join(x[:7]) for x in sent if len(x)>16)[:200]);g((n<=4).mean()>=.12,f'chhote jumle {(n<=4).mean():.0%}','kam az kam 12% jumle 4 lafz tak ke hon');g((n>20).sum()==0,'koi jumla 20 lafz se lamba nahi','toro')
    if os.path.exists('awaaz.json'):
        j=json.load(open('awaaz.json'));T=j['end'];w=len(W(txt));p=w/T*60;lo,hi=R.get('raftar',(135,235));g(lo<=p<=hi,f'raftar {p:.0f} lafz/min',f'{lo}-{hi} hona chahiye');t=sorted(j['lines'].values());gap=[(b[0]-a[1],a[1]) for a,b in zip(t,t[1:])];x=max(gap) if gap else (0,0);g(x[0]<=R.get('khamoshi',3.),f'sab se lambi khamoshi {x[0]:.1f}s',f'{x[1]:.1f}s par');q=txt.count('?')/T*60;g(q>=1.5 or T<45,f'sawal {q:.1f}/min','1.5 se kam: narrator ya kirdar se sawal karwao')
    P=getattr(m,'PLANTS',None);g(bool(P),'PLANTS list mojood','film.py mein PLANTS={"naam":(plant_line_id,payoff_line_id)} likho')
    if P:
        ids=[l[0] for l in L]
        for k,(a,b) in P.items():g(a in ids and b in ids and ids.index(a)<ids.index(b),f'plant "{k}" payoff se pehle','line id ghalat ya order ulta')
def shots(m,g):
    F=m.Kahani();c=[0]+[b for _,b in F.cuts];L=np.diff(c);N=[n for n,_ in F.cuts];R=getattr(m,'NIYAM',{});lo,hi=R.get('shot',(1.,2.6));g(lo<=np.median(L)<=hi,f'median shot {np.median(L):.2f}s',f'{lo}-{hi}s hona chahiye');sl=[N[i] for i in range(len(L)) if L[i]>R.get('lamba',4.5)];g(not sl,'koi shot zaroorat se lamba nahi',' '.join(sl));same=[N[i] for i in range(2,len(L)) if abs(L[i]-L[i-1])<.05 and abs(L[i]-L[i-2])<.05];g(not same,'teen barabar lambai ke shots lagatar nahi',' '.join(same))
    if os.path.exists('awaaz.json'):e=json.load(open('awaaz.json'))['end'];g(c[-1]>=e-.45,'picture awaaz ke saath poori',f'video {c[-1]} s, awaaz {e} s')
    cut=[];small=[];sig=[];still=[];import cv2
    for n,a,b in F.shots:
        im=[]
        for q in(.08,.5,.92):
            t=a+(b-a)*q;F.heads=[];p=F.frame(int(t*30),320,180);im.append(p.astype('f4'));H=[h for h in F.heads if h[4]>0 and -.1<h[1]<1.1]
            H.sort(key=lambda h:-h[4])
            if H:
                h=H[0]
                if h[2]<-.012 and not h[6] and h[3]>.1:cut.append(f'{n}@{t:.1f}s({h[0]} {-h[2]:.0%})')
                if q==.5:sig.append((n,round(h[4],2),round(h[1],2),h[0]))
                if q==.5 and h[4]<.035:small.append(n)
            elif q==.5:sig.append((n,0,0,''))
        if np.abs(im[0]-im[-1]).mean()<1.2 and np.abs(im[0]-im[1]).mean()<1.2:still.append(n)
    g(not cut,'kisi mukhya sir ka upar se katna nahi','scene(...,main="naam") lagao ya jaan boojh kar ho to pose mein kat=1: '+' '.join(cut));tw=[y[0] for x,y in zip(sig,sig[1:]) if x[3]==y[3]!='' and abs(x[1]-y[1])<.02 and abs(x[2]-y[2])<.04];g(not tw,'padosi shots alag dikhte hain','size/side badlo: '+' '.join(tw));g(not still,'har shot mein harkat','ruke hue: '+' '.join(still));g(len(small)<=len(N)*.35,'chehre itne bare ke expression dikhe','bohot chhote: '+' '.join(small))
def sound(m,g):
    if not g(os.path.exists('stems.json'),'mix bana hua','pehle sound chalao'):return
    j=json.load(open('stems.json'));g(-19<=j['sangeet']<=-10,f"sangeet {j['sangeet']} dB",'-10 se -19 ke beech');g(-24<=j['asar']<=-11,f"asar {j['asar']} dB",'-11 se -24 ke beech');k=j.get('sabse_tez_asar');g(k is None or k<=-5,f'sab se tez effect {k} dB','voice se kam karo: MIX=dict(asar=-16)')
    x=json.load(open('sfx.json')) if os.path.exists('sfx.json') else [];e=getattr(m.Kahani,'END',0) or m.Kahani.cuts[-1][1];R=getattr(m,'NIYAM',{});r=len(x)/e*60;g(r<=R.get('sfx_min',40),f'effects {r:.0f}/min','sirf screen par nazar aane wali cheez ka sound rakho');o=[q for q in x if q[0]<5];g(len(o)<=R.get('sfx_shuru',4),f'pehle 5s mein {len(o)} effects','opening sparse rakho')
def final(m,g):
    v=sorted(glob.glob('*p.mp4')+glob.glob('*-4k.mp4'),key=os.path.getmtime)
    if not g(bool(v),'final video mojood','render chalao'):return
    from engine import sound as S;x=subprocess.run([S.ff(),'-hide_banner','-i',v[-1],'-af','ebur128=peak=true','-vf','blackdetect=d=0.4,freezedetect=n=0.0008:d=1.6','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',x)[-1]);P=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',x)[-1]);h,mi,s=re.search(r'Duration: (\d+):(\d+):([\d.]+)',x).groups();D=int(h)*3600+int(mi)*60+float(s);e=getattr(m.Kahani,'END',0) or m.Kahani.cuts[-1][1]
    g(-16.2<=I<=-13.8,f'loudness {I} LUFS','-16 se -14');g(P<=-1,f'peak {P} dBFS','-1 se neeche');g(abs(D-e)<.2,f'lambai {D:.1f}s',f'{e}s honi chahiye thi');b=[q for q in re.findall(r'black_start:([\d.]+)',x) if float(q)<e-.8];g(not b,'kaala frame nahi',' '.join(b));f=re.findall(r'freeze_start: ([\d.]+)',x);g(not f,'atka hua frame nahi',' '.join(f))
def run(m,name,here):
    g=Gate();print(f'DARWAZA {name}');dict(script=script,shots=shots,sound=sound,final=final)[name](m,g);print('DARWAZA PASS' if not g.bad else f'DARWAZA FAIL: {g.bad} cheezein theek karo, phir dobara chalao');return int(g.bad>0)
