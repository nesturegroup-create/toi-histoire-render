import sys,glob,os;sys.path[:0]=[''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'','.']
import film
from PIL import Image,ImageDraw,ImageFont
C=film.Kahani.cuts;F=ImageFont.load_default(20);sel=set(sys.argv[2:]);out=sys.argv[1]
os.makedirs(out,exist_ok=True);[os.remove(f) for f in glob.glob(out+'/*')]
sh=lambda t:[n for n,e in C if t<e-1e-6][0]
L=[f for f in sorted(glob.glob('prev/*.jpg')) if not sel or sh(int(f[5:11])/30) in sel]
w,h=480,270
for k in range(0,len(L),20):
    im=Image.new('RGB',(w*4,(h+22)*5));d=ImageDraw.Draw(im)
    for j,f in enumerate(L[k:k+20]):x,y=(j%4)*w,(j//4)*(h+22);im.paste(Image.open(f).resize((w,h)),(x,y+22));t=int(f[5:11])/30;d.text((x+3,y),f'{t:.1f}s {sh(t)}',fill='yellow',font=F)
    im.save(f'{out}/s{k//20+1:02d}.jpg',quality=88)
print(len(L),len(glob.glob(out+'/*')))
