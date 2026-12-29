# The look

Source: about 35 full-size stills from 20 videos of the reference channel, plus notes on sampled frames of all 37 (moving video was not played). What is written here is what is visible there; the engine already draws it. Your work is to choose designs, faces, places and light inside it.

## People

- **Head**: a perfect ball, about 37% of the whole height, pale lavender-white, never skin-coloured. One soft violet crescent along the shaded edge, one thin white shine line. No nose, no neck, ears only if hair needs them.
- **Line**: one dark indigo line around every shape, thick and even (about 2% of the head's width). Never black, never sketchy.
- **Body**: small under the big head. Soft trapezoid for the top, sleeves and trouser legs like thick tubes with a shine strip and a darker side, few fold lines, white hands with four fat fingers, small shoes.
- **Eyes** carry everything. Tall indigo ovals with two white dots for normal, sad, scared; flat lid with half a pupil for bored, smug, clever; white eyes with tiny pupils for shock; arcs for happy. Thick rounded brows. A small mouth low on the face, opening only when needed.
- **Everyone has the same head and body.** Persons differ by hair, clothes, height, width and one or two things (glasses, moustache, bindi, bag, cap). Give each person one strong colour, so that they are known even when tiny.
- **State shows on the body**: eye bags, sweat, red face, dirt, bump, a bigger head.
- **Acting**: the pose holds and the face changes; short clear gestures (a finger, both hands up, hands on hips); blinks; small breathing. Big moves are fast with squash and stretch, then hold.

`Toon(...)` options are in `film-file.md`. Good Indian casts: school child with choti or spiky hair, maa in saree with juda and bindi, papa in shirt with small moustache, dada-dadi with glasses and grey hair, chacha in kurta, teacher in sweater, bhaiya in jersey, shopkeeper with apron or topi.

**Keep it original.** Do not combine a hairless white head with a blue hoodie and turquoise cords; that is the reference channel's own hero. Golu's curl and marigold hoodie are his mark.

## Places

Smooth 3D, no ink lines, soft shadows, clean saturated colours, a little toy-like. The background goes slightly soft in close-ups, so the person stands out.

| Thing | How it looks |
|---|---|
| Houses | plain warm walls (rose, butter, peach, cream, mint, lilac), cream stone corners and window frames, bright shutters, black balcony rails, orange-red clay tiles, square chimneys, flower boxes |
| Shops | striped awning with round edge, big window, wooden crates with fruit |
| Trees | brown trunk with branches, crown of 10 to 14 smooth green balls; bushes and hedges from the same balls |
| Ground | violet-grey road with cream kerb and white dashes, pinkish paving, fresh green grass with tiny flowers |
| Far away | light green hills, simple small houses, round trees, puffy white clouds, deep blue sky |
| Rooms | two-colour walls with a white rail, wooden or tiled floor, window with curtains and a view, round rug, shelf with jars, books or toys, lamp, clock, framed picture |
| Extras | paper flags, lamp posts, bollards, benches, white fences |

Ready places: `sadak` (town street), `ghar` (kitchen), `kamra` (bedroom), `kaksha` (classroom), `dukaan` (shop), `maidan` (ground with running track), `bazaar` (market stalls), `mall` (two-floor shopping mall with hat shop; `hatobj` draws hats), `schoolyard` (school front with bench and flag), `padosi` (two neighbour houses, gardens, chess table; also for flying scenes at z 8 to 14). The text at the top of each file in `scripts/sets/` tells where to stand and where the camera goes. The Indian feeling comes from people, names, clothes, food, situations and words, not from another building style.

**A new place**: copy the closest file from `scripts/sets/` into the story folder under a new name, change it with pieces from `sets/parts.py` (`house`, `tree`, `room`, `table`, `shelf`, `fence`, `awning`, ...) and the shapes of `engine/kit.py`, and use its name in `scene(...)`. Take colours only from the existing files. The first use lights it (1 to 3 minutes).

## Light

| `light=` | Use |
|---|---|
| `din` | normal day outside, hard warm sun, clear blue sky |
| `subah`, `shaam` | gentle start; end of day, long shadows, orange and violet, windows lit |
| `raat` | blue-violet, lit windows and lamps, people cooler and darker |
| `badal` | dull, sad, before a storm |
| `ghar_din`, `ghar_shaam`, `ghar_raat` | inside by day with sun patches; warm; dark with small lamps |
| `khatra` | red alarm, only for seconds |
| `sapna` | dream, memory |

Change parts with `look('din',sun=(-.8,-.5,.5),mul=(1,.95,.9))`. Keep one light for one scene.
