import sys,os;sys.path[:0]=[''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'','.']
import cv2,film
F=film.Kahani();F.dir='.';i0=int(sys.argv[1]);n=int(film.Kahani.END*30);os.makedirs('prev',exist_ok=True);sel=set(sys.argv[2:])
L=list(range(0,n,6))
for j,i in enumerate(L):
    nm=[q for q,e in film.Kahani.cuts if i/30<e-1e-6]
    if not nm or (sel and nm[0] not in sel) or (j//40)%2!=i0:continue
    cv2.imwrite(f'prev/{i:06d}.jpg',F.frame(i,960,540)[:,:,::-1],[1,90])
