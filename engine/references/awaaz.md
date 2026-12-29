# Awaaz, sangeet, asar

## Voice

`LINES=[(id, text, options)]`, options: `gap` silence before the line (default .12), `at` exact start, `voice`, `speed` (default 1.12), `pitch`, `lang` ('hi', 'en-us', ...). Write Hindi in Devanagari for the ready voice, even if the user typed Hinglish, and keep the words the same.

Ready voices: `purush`, `purush2`, `mahila`, `mahila2`, or a mix `{'purush':.6,'purush2':.4}`. Child: `purush2` or `mahila2` with `pitch=1.25` to `1.35`. Old person: `pitch=.88, speed=1.0`. The narrator keeps one voice in all videos; each speaking person gets their own.

- Commas and exclamation marks shape the reading. Numbers as words. A word read wrongly: spell it as it sounds.
- Leave .4 to .8 s before a new scene and before the last joke, so that the picture can land.

Own MP3: `MP3='awaaz.mp3'`. `awaaz` finds every word by itself (a second model of about 300 MB, once) and prints the times; `--shabd` prints each word. If it says the voice does not match the script, find the line that differs and ask the user. Dialogue in their MP3 works the same way; `s.mouth` follows it.

## Music

Every video gets its own tune: `MUSIC=dict(raag=..., sa=50, tempo=..., seed=NAAM, motif=[(degree,beats),...])`. Write a motif of 5 to 8 notes yourself (0 = sa, 2 = third note of the raag, 7 = sa above) or leave it out and one is made from the seed. Use it at the hook, changed at the turn, and once more at the end.

Raags: khamaj, bilawal, bhupali (light, happy), yaman (love, wonder), kafi (earthy, playful), bhairavi (emotional), bhairav, todi (fear, mystery), malkauns (night, power).

`M.bed(kind, from, to, k0, k1, tune=True)` fills a stretch, strength growing from k0 to k1. Kinds: tanav, jung, masti, samjhao, pyaar, udaas, dar, rahasya, jeet, raat. Also `M.motif(instrument,t,octave,beat,strength,upto,repeats)`, `M.n(instrument,t,length,midi,strength)`, `M.hit(t,k)` big accent with a short silence before it, `M.stop(t,d)`, `M.level((t,gain),...)`, `M.tanpura(a,b)`. Instruments: trem, strings, cello, pizz, santoor, taiko, brass, timp, shehnai, sitar, bansuri, harmonium, piano, choir, musicbox, bassoon, clarinet, guitar, marimba, bass.

Change the bed with the scene, not with every shot. Fewer notes under important lines.

## Effects

`A(name, t, gain, pan, speed)`; `A.whoosh(t,length,f0,f1,peak,gain)`, `A.steps([times],'mitti'|'pakka'|'lakdi'|'ghaas')`, `A.amb(name,from,to,gain)` place bed, `A.cloth`, `A.blow(t,g)` heavy hit, `A.shards`, `A.debris`, `A.chalk(a,b)`, `A.heart(a,b,bpm0,bpm1)`, `A.ring`, `A.sub`, `A.slide(t,f0,f1,length)`, `A.to(name,t)` ends exactly at t, `A.hush(t,d)`.

Find names: `python3 -c "import sys;sys.path.insert(0,'SKILL/scripts');from engine.sound import names;print(names('door'))"`. Families: applause, bell, bird, breath, bubbles, campfire, car_horn, cat, chicken, chime, clock_tick, cloth, cow, creak, crickets, crow, crowd, dishes, dog, doorClose, doorOpen, doorbell, drink, drip, eat, footstep_*, forest, gasp, glass, heartbeat, horse, impact*, laugh, leaves, magic, matchstick, metal*, monkey, owl, page_turn, pencil, phone_ring, pop, porcelain, rain, roar, scream, slap, snore, splash, thunder, traffic, twig_snap, water_flow, whip, whoosh, wind, wolf_howl, zipper, zombie, reverse-whoosh-*, boom-*.

What to place: a quiet bed for every place; one sound for every visible contact, on its exact time; cloth or air for gestures; a whoosh for fast camera moves; a small accent for the joke. Leave small things out when a line is spoken. Gains: beds .03 to .10, details .1 to .3, accents .3 to .6, the one or two biggest hits up to .9.

## Balance

`sound` measures all parts and prints `awaaz`, then `sangeet` and `asar` as dB against the voice, and `sabse_tez_asar`, the loudest effect against the loudest voice peak. Good: sangeet -11 to -16, asar -12 to -17, sabse_tez_asar below -6. Sudden hits are held down automatically and the whole video lands at -15 LUFS. To change: `MIX=dict(sangeet=-12, asar=-13)`; lower is quieter. The user asked for soft, natural effects under a clear voice, so go quieter when in doubt.
