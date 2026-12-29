# Camera, cutting, movement, effects

Measured on the camera reference: 73% of shots push in, about a third also travel sideways, only 9% stand nearly still, usual zoom about 5% per second. So: **every shot moves a little, and the big moves are kept for the big moments.**

## Shots

`cam_ = (eye, look, fov[, roll])`. People are 1.7 m tall, the head centre is at 1.39 m. Fields of view: 58 to 66 wide, 48 to 54 medium, 38 to 46 close.

| Shot | Recipe |
|---|---|
| Establishing | eye 5 to 7 m away, height 1.3 to 1.8, slow travel |
| Two people | eye 3 to 3.6 m, look between them at z 1.05, drift toward the one who acts |
| Close | eye 1.5 to 1.9 m from the face, height 1.1 to 1.3, look at z 1.3, `focus` = distance, `ap=.0025` to `.0035` |
| Extreme close | eye 0.9 to 1.2 m, look at the head centre, for one thought or a shock |
| Hero low | eye z .3 to .5, look up; for size, power, fear |
| High | eye z 4 to 12, look down; small, lonely, lost |
| Insert | object alone, fov 36 to 44, 0.4 to 0.8 s |
| Over the shoulder | eye behind one person's shoulder, look at the other |
| Point of view | camera at the person's eyes, nobody of them in the picture |

- Tilt the picture (`roll` .03 to .10) for trouble, keep it straight for calm.
- Change size, side or height at every cut. In a talk stay on one side of the two people.
- Keep 5 to 8% of space over the head; big heads need `look` higher and more distance.
- Rooms are open toward -y: the camera stays between y=-3.6 and the people, under z 2.9.

## Movement of the camera

`k=t/T` runs from 0 to 1 in a shot. `lerp(a,b,E3(k))` smooth, `out(k)` arrives fast and settles, `inn(k)` starts slowly and rushes.

- Push in: `lerp(far,near,E3(k))`. Crash zoom: `out(t/.35,4)` + `FX.zoomblur`.
- Whip to the next thing: move `eye` and `look` in .22 s + `FX.whip(im,t/.22)`; start the next shot already moving the same way.
- Follow a runner by moving eye and look with them.
- Hit: `+shake(t-t_hit,.08)` on the eye. Handheld nerves: `[.03*noise(t,1),0,.03*noise(t,2)]`.

## Movement of people

- Before a big action a small one the other way (.1 to .2 s), then fast, then `bounce` or `back` to settle, then hold.
- Head leads, body follows. Give every person a different phase (`khada(t,s)`), and a `blink(t+2.4)` now and then.
- Growing or popping things: `1+.3*bounce(t-t0,3,7)*(t>t0)` with `FX.pop` and the `pop-1` sound on the same moment.
- Walk about 1.3 m per second with `chal(t*.95)`; run about 4 m per second with `bhaag(t*2.)`. Move the position by the same speed, so feet do not slide.

## Transitions

Straight cuts for almost everything. Match cut on shape, movement or look. Whip between places. `FX.flash` or black for .1 s only at a real shock. Dissolve only for time passing or memory (mix two `frame` results).

## Effects (`FX.` on the finished picture; x, y in 1920x1080 units from `s.px(point)`)

| Call | Use |
|---|---|
| `FX.pop(im,x,y,t-t0,r)` | something appears, grows, surprises |
| `FX.speedlines(im,x,y,a,seed)` | rush toward a point, shock |
| `FX.streaks(im,x,y,dx,dy,n,seed,(l0,l1),spread)` | trail behind a fast thing (dx, dy = where the lines go) |
| `FX.zoomblur(im,x,y,k)`, `FX.whip(im,k)` | crash zoom, whip pan (x, y in real pixels for zoomblur) |
| `FX.sparkle(im,x,y,r,a)` | shine on metal, an idea |
| `FX.flash(im,k)` | white hit frame, k 1 to 0 in .1 s |
| `FX.big_text(im,x,y,'50')` | a number on an object only |
| `dhool(dust(pos,t))`, `tukde(fling(n,pos,t,seed))` | dust ring, flying pieces: give them to `props=` |
