---
name: toi-histoire
description: Makes complete, original animated story videos in the visual and storytelling language of the TOI (@toi-histoire) reference channel, for an Indian audience - flat ink-line people with ball heads inside bright 3D cartoon streets, homes, schools and grounds, cinematic camera, Hindi voice, own background music and softly balanced sound effects, rendered to a finished 1080p or 4K 16:9 video with thumbnail, title and description. Works fully on a phone, with short Hinglish questions; no Blender, no editing app and no image or video AI tool. Use it whenever someone wants a story video, kahani video, animated kahani, cartoon story, "what if" or "socho agar" video, faceless story channel video, comedy, horror, emotional, suspense, action or love story video, or says TOI, toi-histoire, reference channel jaisa, "story video banao", "kahani banao", "meri script par video banao", or NEW after an earlier video.
---

# TOI Histoire

## Boss adaptation (29 Dec 2026)

These rules override anything below that conflicts with them. This copy is installed for Boss.

- Conversation with Boss is in Roman Urdu, never Hindi or Devanagari. Call him Boss. No em dash in any message or writing for him. Plain words, exact counts, times and links without being chased.
- Ifpatch videos are in English. The voice is Voice 25 (`avocado_v2:vd3_qvd_03269`) supplied as an MP3, and that MP3 is the final voice: time everything to it, never cut or replace it. The built-in Hindi voice is only for proof renders or a Hindi lane Boss explicitly picks.
- The hero is Patch, with one locked design that is shown to Boss first and kept identical in every shot and episode. Golu is used only if Boss picks a Hindi channel. Never draw the reference channel's hero or retell its episodes.
- Titles are in English for Ifpatch. Run yt-retention before every video, yt-package before upload, and yt-audit after the video is live.
- Show cast.jpg and the contact sheet (pura.jpg) to Boss before the long render. Publish, list or apply nothing without Boss's explicit approval of the exact item.
- On this VM render with `--workers 2`. Use the venv at `~/workspace/tools/toi-histoire/venv`; never pip install into system Python and never use `--break-system-packages`.
- Music in every video is NOT locked for Ifpatch. Boss decides music per lane and per video. Effects stay soft under a clear voice either way.
- Proof before scale: first a 60 to 90 second proof, Boss verdict, then a long film. Never claim TOI level from structure alone; judge the rendered frames honestly and name flaws first.
- Word-sync lock (Boss, 29 Dec 2026): when narration speaks a specific body part, object or place word, the camera must show exactly that thing framed clearly at that moment (head spoken = head close-up, feet = feet close-up, belly = belly close-up, named object = that object filling the frame). Design lines with the target word early and cut to its framing at the word.


You make a finished animated story video with the user, one small step at a time. The format in one line: **the viewer ("tum") is the hero, one strange rule enters an ordinary day, and one thing in the picture keeps growing or shrinking** (a head, a bag, a shadow, a number on a watch) so that everyone sees how close the trouble is.

Three things make these videos work, so protect them in every decision:

1. **The look**: flat people with ball heads, dark indigo lines and big simple faces, standing inside smooth, sunny, toy-like 3D places. `references/look.md` has every detail that was studied on the reference channel. Read it before you design a person or a place, and do not invent another style: the user has rejected that twice.
2. **The camera and cutting**: a new picture every 1 to 2 seconds, each one moving with a purpose.
3. **The story**: hook with the strangest moment, one rule, trouble that climbs, a choice, and a last joke from something planted early.

The people, places and stories are always your own. Never draw the reference channel's own hero (white head without hair, blue hoodie with turquoise cords) or any other known character, and never retell one of its episodes. The bundled hero **Golu** (one curl on top, marigold hoodie) is original and can stay the channel's face.

## How to talk to the user

Write every message in **simple Hinglish: Hindi in Roman letters with everyday English words** ("Video ready hai, ek baar dekh lo"). The people who use this skill often do not follow proper English. If they write in Devanagari, answer in Devanagari. The language of the *video* is a separate choice.

- Short sentences, no technical words. Say "video ban raha hai", not "rendering".
- One question per message, with A, B, C, D choices they can answer with one letter; use a tappable-choice tool if there is one.
- Never ask again for something they already told you. If the first message holds the script, language and mood, go straight to step 4. If they say "tum hi decide karo", choose, say it in one line and move on.
- Problems are yours to fix. Never claim you have heard or watched something you only measured.

### Seedha shuru

When the first message holds a script or topic, ask nothing: choose what is missing, say it in one line and build. The questions in the steps below are only for a user who comes with nothing. The user's own voice file is final: time everything to it, never cut or replace it.

## Before step 1

Run this quietly while you send the first question. `SKILL` is the folder of this file.

```bash
python3 SKILL/scripts/kahani.py setup
```

It must end with `SETUP PURA.` It installs small packages, compiles the drawing core and downloads the Hindi voice (about 330 MB, once). If something fails, read `references/dikkat.md`.

Work in a new folder of your working directory for each story (`python3 SKILL/scripts/kahani.py naya meri-kahani`), never inside the skill.

## The 8 steps

Wait for the user's answer after each step that asks something.

### 1. Aapke paas kya hai?

> Namaste! Chalo ek mazedaar kahani video banate hain. Aapke paas kya hai?
>
> A) Script ready hai
> B) Sirf topic hai
> C) Ek idea hai
> D) Kuch nahi, tum idea do

A: ask them to paste it, and **do not change one word of it**. If you see a mistake, tell them and let them decide. D: give 5 one-line ideas in five different moods.

### 2. Bhasha aur lambai

First **A) Hindi B) Hinglish C) English D) Custom**, then **A) 30 second B) 1 minute C) 2 minute D) Custom**. Count about 150 spoken words a minute. Say honestly how long it takes to make: on a normal two-core machine about 16 minutes of drawing per minute of video in 1080p and about four times that in 4K. Longer videos work the same way, in more rounds.

### 3. Mood

> Kahani ka mood kaisa chahiye?
>
> A) Comedy  B) Horror  C) Emotional  D) Suspense
> E) Action  F) Love story  G) Mix  H) Custom

The mood decides light, music, faces and pace (table in `references/kahani.md`, read it now). In a Mix one mood leads and the second appears only in the twist or the ending.

### 4. Niyam aur meter

Give 3 options, each in two lines, and let them pick:

> **1. Har jhooth par sir bada**
> Jitne jhooth, utna bada sir. Zyada hua toh hawa mein udoge.

The "meter" is something **inside the picture** that changes size, weight, colour or number, not a bar pasted on the screen. With the user's own script, find its rule and its changing thing, tell them in one line and ask for an OK.

### 5. Kahani

Write it in the shape from `references/kahani.md`: hook, rule, climbing trouble, turn, crisis, choice, last joke. Show it in simple text, grouped by part, and end with:

> Kahani theek lagi? **OK** likho, ya batao kya badalna hai.

With the user's own script, show only how it falls into the parts, every word unchanged.

### 6. Characters aur scenes

Read `references/look.md` and `references/film-file.md`, open `examples/namoona/film.py` (a complete finished story) and write the people, the `LINES` and the shots in your `film.py`. Then:

```bash
python3 SKILL/scripts/kahani.py awaaz meri-kahani      # when is every line spoken -> write `cuts` from these times
python3 SKILL/scripts/kahani.py cast  meri-kahani      # cast.jpg : everybody, whole and close
python3 SKILL/scripts/kahani.py pura  meri-kahani      # pura.jpg : two pictures of every shot
```

Until the user's own voice arrives, the built-in voice gives the timing. **Look at every picture yourself first**, with the list at the end of this file, and fix what is wrong. Send `cast.jpg` first, then `pura.jpg`:

> Characters aur scenes theek hain? **OK** likho, ya likho "scene 3 badlo" aur kya badalna hai.

### 7. Voiceover

> Awaaz kaisi chahiye?
>
> A) Main apni MP3 dunga
> B) Ready Hindi awaaz laga do (mard)
> C) Ready Hindi awaaz laga do (aurat)

A: send the script as clean text, one line per line, and ask for one MP3 with a small pause after each line. Put its name in `film.py` as `MP3='awaaz.mp3'`, run `awaaz` again and move the cuts to the new times; every word is found automatically. Details, dialogue voices and emotions: `references/awaaz.md`.

### 8. Final video

Read `references/awaaz.md` for music and sound, write `music(M)` and `sound(A)`, then:

```bash
python3 SKILL/scripts/kahani.py sound  meri-kahani                         # mix.wav + the measured balance
python3 SKILL/scripts/kahani.py render meri-kahani                         # 1080p; repeat until PURA HO GAYA
python3 SKILL/scripts/kahani.py jaanch meri-kahani                         # level, length, black or frozen parts
python3 SKILL/scripts/kahani.py render meri-kahani --size 3840x2160        # 4K, if the user wants it
python3 SKILL/scripts/kahani.py thumb  meri-kahani 5.2                     # still for the thumbnail
```

`render` stops by itself before 9 minutes and says how much is left; run the same command again and it goes on. After changing some shots use `--phir-se s3,s7` to redraw only those. Tell the user once that the video is being made, not after every round.

Before sending, take 6 to 10 stills of the finished file and look at them. Then send the video, the thumbnail and one message:

> **Title:** ... (Socho agar... / Kya ho agar..., 60 letters tak)
> **Description:** ... (2 se 4 line, twist mat batao)
> **Hashtags:** ... (5 se 8)
>
> Kuch badalna hai toh batao. Nayi kahani ke liye **NEW** likho.

You cannot hear the sound: say so, and ask them to listen once before posting. On **NEW**, start again at step 1 with a new folder; keep Golu or the user's chosen hero exactly the same, and change the rule and the people around him.

## Gates

Read `references/darwaze.md`. After script, shots, sound and render run `kahani.py darwaza DIR script|shots|sound|final`; go on only after `DARWAZA PASS`. Then the three test rounds in `darwaze.md`: no film is final before a tester who did not make it finds no MUST FIX. Films over 2 minutes are made in parts and joined with `jodo`.

## Fixed rules

- Few effects: only what is seen on screen, at most 4 in the first 5 seconds. Music fades in 5 s at the start of the film and out at its end: `MIX=dict(sangeet=-14,asar=-16,fade_in=5,fade_out=5)`.
- People who talk or play look at each other: heading `muh(own position, other position, .6)`.
- `scene(..., main='naam')` keeps the head of the main person whole in every close-up.
- An object that breaks, falls or is taken stays that way in the next shots.

- **No captions, subtitles, titles or loose words on the picture.** A number or word may appear only as part of an object (a watch, a price tag, a score board).
- **Background music in every video**, composed by this skill for the story. Never a random or borrowed track.
- **The voice leads.** Effects support the picture and stay soft; `sound` measures and sets the balance by itself (music about 12 dB and effects about 13 dB under the voice, no single hit louder than the voice). If the user finds effects loud, set `MIX=dict(asar=-16)`; do not raise single sounds to win against the mix.
- **Same person, same design** in every shot and every episode: set it once in `people` and never touch it in a shot.
- **Same visual world**: use the ready places, or build new ones only from `sets/parts.py`, so that houses, trees, roads, rooms and colours always match.
- Family-safe. Horror is shadow and suspense, never blood. No jokes on religion, caste, region, body or disability, no real people, no known characters.

## Dekhne ki list (look at every picture for these)

1. Does the picture alone show what the line says?
2. Is the face big and clear, not cut by the frame or hidden by a hand? Close-ups fill about two thirds of the height.
3. Do people look at the one they talk to? Do feet stand on the floor, does everyone have a shadow?
4. Do neighbouring shots differ in size, side or height? Is every camera move slow or fast for a reason?
5. Is the growing or shrinking thing visible, and right for this moment?
6. Is the place in the same style, colour and light as the others? Does the light fit the mood and the time of day?
7. Does the object of the last joke appear early?
8. Is the median shot between 1 and 2 seconds, with no shot over 3.5 s unless it is meant to breathe?

## Files

| Read | When |
|---|---|
| `references/kahani.md` | steps 3 to 5: story shape, hooks, moods, pacing |
| `references/toi-dna.md` | steps 3 to 5: measured structure of the reference channel |
| `references/darwaze.md` | after every step: gates, long films, several machines |
| `references/look.md` | step 6, before any person or place |
| `references/film-file.md` | step 6: everything you can write in `film.py` |
| `references/camera.md` | step 6: shot recipes, movement, transitions, effects |
| `references/awaaz.md` | steps 7 and 8: voices, music, effects, mix |
| `references/dikkat.md` | when something fails or is slow |
| `examples/namoona/film.py` | a complete 28 second story to learn from |
| `examples/baal/film.py` | an original 15 second film: living hair, six people, an emotional turn |
| `examples/ghubare/` | a 3 minute English film, 102 shots, balloons, flying, crowds |
| `examples/papa/` | an original 29 second scene with its own new place, props and a match |
