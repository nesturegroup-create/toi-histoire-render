# film.py

One Python file per story. Start from `examples/namoona/film.py`. Parts:

```python
from engine.studio import *
NAAM='meri-kahani'                       # file name of the video
LINES=[('l1','Socho...'),('m1','Doodh piya?',dict(voice='mahila',gap=.1)), ...]   # see awaaz.md
# MP3='awaaz.mp3'                        # the user's own voice instead
class Kahani(Film):
    cuts=[('s1',1.9),('s2',3.05), ...]   # shot name, time where it ENDS, in seconds
    END=28.7                             # end of the video (a short black tail after the last shot is fine)
    def people(s): return dict(golu=Toon('golu'), maa=Toon('maa',hair='juda',top='saree',...))
    def s1(s,t,T,W,H):                   # t = seconds since this shot began, T = its length
        return s.scene('sadak',((0,-4,1.4),(0,0,1.1),52),'din',
                       [('golu',khada(t),face('khush',blink=blink(t)),(0,0),math.pi)],W=W,H=H)
MUSIC=dict(raag='khamaj',tempo=112,seed=NAAM)
def music(M): ...
def sound(A): ...
```

Axes: x right, y away from the usual camera, z up, metres. **Heading**: `math.pi` faces the usual camera, `0` faces away, `math.pi/2+math.pi`= screen right, `math.pi/2` = screen left; `math.pi±.4` is the normal three-quarter view. Positions are `(x,y)` or `(x,y,z)`.

## scene

`s.scene(place, cam, light, actors, props=[...], W=W, H=H, focus=None, ap=0, hide=None)` gives the finished picture. `actors` are `(name, pose, face, position, heading)`. People are hidden by things standing in front of them. Inside a pose: `air=1` for somebody in the air, `desk=1` when the hands lie on a table in front, `mul=(.7,.7,.8)` to darken one person. After `scene`, `s.px(point)` gives the screen place of a 3D point, for effects.

`main='golu'` keeps that head whole. `muh(a,b,.6)` is the heading of somebody at `a` who looks at `b`. The ready pieces of `sets/parts.py` also work on a `Thing`: `T=Thing(); curtains(T,...)` makes curtains that can disappear.

## Toon (a person)

`Toon(name, size=1, head=1, wide=1, hair, hair_col, top, top_col, trim, inner, bottom, bottom_col, shoe, shoe_col, pattern, pat_col, lash, mooch, mooch_col, beard, glasses, hat, hat_col, acc, age, badge)`

| Option | Values |
|---|---|
| size | .66 small child, .80 child, .92 teenager, 1 adult, 1.08 tall |
| hair | kuch_nahi (one curl, Golu), chhote, bowl, side, spiky, curly, afro, fade, bob, lambe, juda, ponytail, choti, ganja (grey tufts) |
| top | hoodie, tshirt, shirt, jacket, suit, coat, sweater, jersey, school, kurta, kurti, saree, frock |
| bottom | jeans, suit, pyjama, salwar, dhoti, shorts, skirt |
| pattern | check, dhari, dhari_khadi, patti, bindi, phool |
| hat | topi, pagdi, cap, oon, helmet, hat |
| mooch / beard | chhoti, badi / chhoti, lambi |
| glasses | a colour, or None |
| acc | tuple of: bindi, choodi, ghadi, basta, gamcha, medal, pehchan, apron, moze, phool, ribbon |
| age | jawan, boodha (grey brows, cheek lines) |

`inner` is the shirt under a jacket or the blouse of a saree. `lash=True` for eyelashes.

## Faces

`face(mood, **changes)`. Moods: normal, khush, hasna, ghamand, bore, gussa, gusse_me_chillana, hairan, dara, dukhi, rona, dard, soch, pyaar, sharm, thaka, neend, shaitan, chamak, shant, bol.

Changes: `eyes` (dot, half, angry, wide, happy, closed, squeeze, cry, heart, star, spiral, x; or a pair), `look=(x,y)` from -1 to 1 (+y is **down**), `brow=(height,tilt)` (tilt + angry, - sad), `brow2` for the other brow, `mouth` (line, flat, smile, smirk, frown, side, wavy, o, talk, open, shout, grit, grin, tongue), `k` mouth opening 0 to 1, `blink`, `blush=1`, `sweat=.2+t*.3` (runs down), `bags=1`, `laal=1` red face, `nas=1` angry vein, `pupil`, `stretch` (squash the head).

Talking person: `m=s.mouth(s.now,'m1')` then `mouth='talk' if m>.08 else 'line', k=m` for the line `m1`.

## Poses (`engine/moves.py`)

khada(t) stand, chal(phase) walk, bhaag(phase) run, baitha(t,z=.32,mez=None) sit (mez=.62 hands on a table), zameen(t) sit on the ground, leta(t) lie, so(t) doze, ishara(direction,'R'/'L',t) point, haath_hilao(t) wave, kamar(t) hands on hips, haath_baandh(t) arms folded, soch(t) think, bol(t) talk with hands, khushi(t) jump for joy, naach(t) dance, dar(t) tremble, chaunk(t) start, dhakka(t) push, kheench(t) pull, uthao(k,t) lift from floor to over the head, pakad(point,t) hold in front, phone(t), likho(t) write, mukka(k) punch, udo(t) thrown, sir_pakad(t) despair, namaste(t), taali(t) clap.

Combine: `{**khada(t),'head':(yaw,pitch,roll),'lean':.2,'sir':1.6}`, `blend(poseA,poseB,k)`. Parts of a pose:

- `head=(yaw,pitch,roll)`: yaw + own right, pitch + up. `lean` forward, `side`, `twist`, `hip=(x,y,z)` shift, `squash`, `sir` = head size, `string` cords and curl swing, `roll`/`tilt` with `pivot` turn the whole body.
- `hL`, `hR`: `dict(p=(x,y,z), hand=..., dir=(x,y,z), z='top')`. p is measured from the feet in own axes (hands hang at z .64, chest .95 to 1.05, face 1.35, highest about 1.45); `from='head'` or `'chest'` measures from there; `world=(x,y,z)` puts the hand on a point of the place. hand: rest, open, flat, stop, fist, hold, thumb, point, peace. `z='top'` draws the arm in front of body and head.
- `fL`, `fR`: `dict(p=(x,y,z), pitch, toe)`.
- Held things: `'over':cheez('phone')` inside the hand. Things: phone, cup, kalam, kitaab, balla, danda, jhola, tiffin, paisa, trophy, chabi, phool, mic, bottle, chocolate, kagaz, magnifier (second value = colour).

## Living hair

Pose key `'baal':baal(kind,t,k)` draws hair that shows a feeling and moves: jwalamukhi, badal, bijli, phool, disco, chaand, dhanak, jelly (fear), siren (lie) (k = growth 0 to 1). Give the person `hair='kuch_nahi'`. New kinds go into `engine/baal.py`, in units of the head radius. Example: `examples/baal/film.py`.

## Loose 3D things

Make them once in `people()` or `setup()`: `s.ball=gend()`, then `props=[s.ball.at((x,y,z),Rz(a)@Rx(b),scale)]`. Ready: gend football, dibba box, bori sack, pahiya wheel, truck, auto (rickshaw), kurta_pathar rock. Own: `T=Thing(); T.box(x,y,z,w,d,h,'#hex'); T.cyl(x,y,z,r,h,col); T.ball(x,y,z,r,col); T.lathe(x,y,z,[(r,z),...],col); T.tube(points,r,col)`. Wheels of truck (r .38 at x 1.75, -1.6; y ±.8) are separate, so that they can turn: `pahiya(.38).at((x,y,.38),Rx(math.pi/2)@Rz(-dist/.38))`.

## Commands

`naya, awaaz [--shabd], cast, photo 3.2 7.5, patti s4, pura, sound, render [--size --budget --workers --phir-se s3,s7], jaanch, thumb 5.2`. `photo` for single moments, `patti` to judge one movement, `pura` for the whole film. Look at `patti` for every fast action.

Thumbs up: `hand='thumb'` with `flip=1` in the hand dict. Without it the thumb can point DOWN; look at a photo, no gate catches this.

Longer English example with 38 shots and 7 places: `examples/demo-english/`.
