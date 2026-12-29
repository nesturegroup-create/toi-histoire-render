# Darwaze (quality gates)

Nothing goes on before its gate says `DARWAZA PASS`. On FAIL fix the named shot or line, run the gate again.

| After | Run | Then a separate checker looks at |
|---|---|---|
| script | `darwaza DIR script` | logic, dates, plants and payoffs, nothing from a known video, weakest 20 seconds |
| shots | `darwaza DIR shots`, then `pura` and `patti` of every fast action | eyelines, objects that appear or vanish between shots, readable story without sound |
| sound | `darwaza DIR sound` | every effect has a visible cause |
| render | `darwaza DIR final` | 6 to 10 stills of the finished file |

- The checker is never the maker: use a sub-agent with only the pictures or the script, if the session has one and the user asked for it. Otherwise look again with the list in SKILL.md, from zero.
- A gate measures; it does not see jokes, eyelines or continuity. A PASS is needed, not enough.
- In `film.py` write `PLANTS={'naam':('plant line id','payoff line id')}`. Other limits for a special film: `NIYAM=dict(shot=(1.,3.),jumla=9,raftar=(135,235),sfx_min=40,sfx_shuru=4)`.
- A head cut on purpose: `'kat':1` in the pose.

# Lambi video

Parts of 1 to 2 minutes, one folder each, same `people` (keep them in one shared file and import it), same places. Each part passes all gates. Music fades only in the first and last part. Then `kahani.py jodo poori-film.mp4 part1 part2 ...` and look at every join.

Several machines: `render DIR --tukda 2/8` draws piece 2 of 8. Bring all `frames1080` files into one folder and run `render` once more there: it only writes the video.

# Teen round ki testing (always, before a film is called final)

1. **Before the full render** draw a small preview, one frame every 0.2 s: inside the story folder `python3 SCRIPTS/jaanch_preview.py 0 & python3 SCRIPTS/jaanch_preview.py 1`, then `python3 SCRIPTS/jaanch_sheet.py test`. Add shot names to redraw only those.
2. Round 1 and 2: separate testers who did not make the film look at every sheet with the script and list MUST FIX, SHOULD FIX, minor. Fix, draw the changed shots again, test again until no MUST FIX is left.
3. Only then the full render. Never start a second `render` while one runs: both write the same file and spoil it.
4. Round 3: a new tester sees sheets taken from the finished MP4, not from the frames.

What the gates cannot see and testers found: balloon or prop missing in a close-up, hands that do not touch, a person inside a table, an object doubled (baked in the place and also a prop), colours that change per person between shots, pupils with their back to the board, arms in front of a face, weather that jumps inside one scene.

Helpers: pose key `'aage':.85` brings a person who sits on the ground in front of the floor (legs stay visible); `hide=lambda centre,colour: mask` in `scene` switches off parts of a place. `examples/ghubare/` is a 3 minute film with 102 shots; its cuts are written from line times, so they move with the voice.
