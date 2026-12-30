# Avatar kit: 3D avatars drawn in code (three.js), rendered to 1080x1920 MP4

Style approved by Ali on 2026-12-23 from three samples: `examples/sheru.js`, `examples/jugnu.js`, `examples/lantern.js`. Match their look: soft clay-like 3D, big round eyes, fur and mane tufts, simple rich sets, close-ups mixed with wides, a new shot every 2 to 4 seconds.

## Steps
1. `bash setup.sh WORK`, then work in WORK. Voices: `bash tools/styles/voice_setup.sh` (Supertonic 3, plus Kokoro for songs and fallback).
2. `NAME.spec.json` for every video (format at the top of `voices.py`), then `python3 voices.py NAME1 NAME2 ...` in one call. It resamples to 48 kHz itself.
3. `NAME.js`: copy the nearest example. It must set `window.load` and `window.frame(t)`, load `NAME.json`, and import from `./lib.js` and `./avatars.js`. The same `t` must always give the same picture. Hang shots, acting and sound on the times in `sents`.
4. Stills: `npx esbuild NAME.js --bundle --minify --outfile=NAME.b.js --log-level=error && node r.js NAME still 1,3,5,8 && bash sheet.sh NAME 8 250`, then look at `sheet_NAME.jpg`.
5. `music.py`: `from synth import *`, one block per video, ending in `finish('NAME', tr, D, duck, music_gain)`. See `examples/music_examples.py`.
6. `nohup bash go.sh NAME1 NAME2 NAME3 > go.log 2>&1 &` and poll. About 25 s of rendering per second of video. Then look at `NAME.check.jpg`.

## The cast: 145 avatars that never run out (`cast100.js`, pictures in `cast.jpg` and `cast100.jpg`)
Import from `./cast100.js`: it holds the first 15 and the 130 added on 2026-12-23 (58 people, 45 animals, 12 wonders such as robots, a jinn and a dragon, plus 10 funny, 10 danger and 10 cute). `roster.json` lists every id with its character and voice type.

Never choose by hand. `python3 pick_cast.py REPO BRAND COUNT "TITLE"` gives the next ones and records them in `ledgers/cast-used.json`. Add `--want funny`, `--want danger` or `--want cute` when the story needs a comic, a villain or a baby; use each kind at least once per brand per run where it fits. All originals are used first; after that it returns remixes with new hair, clothes, colours, accessories and mood (`make('zara', 1)`, no limit). Give a remix a new name: to viewers it is a new person.

- Danger avatars are story villains: angry faces, big entrances, funny defeats. No weapons, blood or real harm.
- Wonders of the kinds ghost, jinn, snowman, cloud, star, lantern, moon and blob have no legs: move them with `c.g.position` and `c.sway(t)`, never with `walk()`.
- Some avatars rest in their own mood (villains angry, clowns laughing); `c.ex('happy')` changes it.
- `const c = make('zara', 0); S.sc.add(c.g)`. Fields: `g, hips, chest, head, A, L, E, br, hipY`; index 0 is screen left.
- `c.ex('shocked')` sets the mood: happy, proud, sad, angry, shocked, sly, shy, sleepy, worried, laughing. Change it at every story beat.
- `c.face(blink(t,[2,5]), lookX, lookY, env(D,t,'Z'))` EVERY frame: blink, eyes and lip-sync. `c.sway(t)` moves braids, ears and tails.
- `c.A[i].pose(out, forward, bend, twist)`, `c.L[i].pose(swing, knee)`, `walk(c, phase, amount)`.

## The first avatars (`avatars.js`)
`sheru()`, `chick(colour)`, `hen()`, `girl()`, `yeti({cols,base,skin,seed})`. Two-legged ones return `g, hips, chest, head, A` (arms), `L` (legs), `E` (eyes), `hipY`; index 0 is screen left. `arm.pose(out, forward, bend, twist)`, `leg.pose(swing, knee)`, `eye.set(open, lookX, lookY)`, `walk(avatar, phase, amount)`, `mouth()` or `talk()` from `env(D, t, who)`. Radians, Y up, avatars face +Z.

New avatar: write a function from the `lib.js` helpers (`ball, cap, lathe, tube, shell, fur, eye, hand, arm, leg`), render it with `lineup.js`, then add it here and to `avatars.js` in the repo. Original designs only: no known characters, brands or real people.

## Mistakes already fixed once
- Eyes: `eye.set(1)` is wide open, below 0.6 looks sleepy or bored. `{happy:1}` closes them as a laughing arc.
- Props held against fur or cloth disappear: place them in the scene at the hand's world position, in front of the body.
- Hair below the chin reads as a beard: keep the `shell` pulled in there.
- Do not put a prop or animal between the camera and the hero in the opening shot.
- Hang the braid upright when the head tilts, and keep captions off faces and off bright glows.
- 9:16 is narrow: at 8 units away with a 32 degree lens only about x -1.3 to 1.3 is visible.

> 2026-12-25 (Ali): the avatar look is no longer the default. Every video now takes its look from `tools/styles/` (README there). This folder stays as the shared engine: renderer, voices, captions, sound tools, and the 3D models for the `3d` styles.
