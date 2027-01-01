# Styles kit: Drive styles (Ali, 2026-12-25), the ten C++ looks and the four cartoon styles (Ali, 2026-12-28)

**Engine `cartoon` = stickman, neon, island, tumble: follow `tools/cartoon/README.md`.** They share the rotation with the C++ looks.

**Engine `cpp` = Ali's ten favourite C++ looks: follow `tools/cpp/README.md`** for the scene file, stills, render and cover art. Everything else here (covers, limits, quality, voices) applies to them too. `pick_style.py` gives EVERY video a C++ look or a cartoon style (Ali, 2026-12-28). The Drive styles below are only the fallback when a C++ or cartoon video still fails after one fix: `pick_style.py ... --cpp 0`.

49 prompt documents from Ali's Drive folder "ALL PROMPTS", turned into settings in `styles.json`. 45 can be drawn in code. The 4 photoreal ones with living things or cities (`"ready": false`) need an AI video tool and are never picked. This kit replaces the avatar look, the studio look, director, inked, anime and drawn-template styles as defaults.

## Pick, never choose
`python3 pick_style.py REPO BRAND "TITLE 1" "TITLE 2" "TITLE 3"` prints a style per video and records it in `ledgers/style-used.json`. Follow the printed RULE: it is the look. Fit the story to the style's topic, then to the brand.

## Set up (npm registry only)
`bash tools/avatar/setup.sh WORK && bash tools/styles/setup.sh WORK && bash tools/styles/voice_setup.sh`, then work in WORK. The avatar folder still supplies the renderer, voices, captions, sound tools and 3D models.

## Make a video (copy `examples/yawn.*`, the approved pattern)
1. `NAME.spec.json`, then `python3 voices.py NAME ...`. Hang every shot on `D.sents`.
2. `NAME.js`: set `window.load` and `window.frame(t)` (same t, same picture), import from `./s2.js` (drawing), `./toon.js` (characters), `./sets.js` (backdrops, finishes), `./lib.js` (env, blink, capsFrom, drawCap).
3. Stills: `npx esbuild NAME.js --bundle --minify --outfile=NAME.b.js --log-level=error && node r.js NAME still 1,3,5 && bash sheet.sh NAME 6 300`, look once.
4. Sound: copy `examples/yawn.sfx.py`; end with `finish(NAME, tr, D, duck, gain)`.
5. `nohup bash go.sh NAME1 NAME2 > go.log 2>&1 &`, poll, look at `NAME.check.jpg`. 2D renders are much faster than 3D.

## Cover (thumbnail): every video, every brand, clickbait style (Ali, 2027-01-01)
**Follow `tools/thumbs/README.md`, and look at `tools/thumbs/approved.jpg` once.** It replaces the old cover style, its slab colours, its layout table and `cover.py`. Wherever a job or a skill says `cover.py`, use the thumbnail kit instead. Plan the hook with the story, before drawing.

## Engines
- **toon**: `toon(x, look, pose)` draws at feet 0,0, about 600 tall. `look` is a name from `LOOKS` (picture: `cast2d.jpg`) or `{...LOOKS.west, hatC:'#333', topC:'#246'}`. Change hair, clothes, hat, colours and skin so every video has new people. Pose: `mood` (happy proud laughing sad worried angry shocked smug sleepy neutral), `talk` 0..1 (use `env(D,t,'A')`), `open` (use `blink`), `look:[x,y]`, `turn` -1..1, `head`, `lean`, `hop`, `walk` phase, `A:[[upper,lower],[upper,lower]]` arm angles from hanging down, outward positive (0 screen left), `flip`, `s`. It returns both hand positions, for props. Tops: hoodie suit vest tee shirt uniform dress robe fur cape bare none. Heads: human round lion wolf bear rabbit monkey fox elephant. Sheru in 2D is `sheru2d`.
- `backdrop(set, palette, {seed})` returns a 1400x1920 canvas; draw it at x -160 and drift it. Sets and palettes: `sets.js`, picture `sets.jpg`. Ground y 1240, feet y 1290 to 1400, captions y 1560. For `office` draw `desk(x)` after the person.
- `finish(x, name, t)`: grain sepia grey ink oil none. Call before captions. For ink draw the crimson parts after it.
- **beast** `worlds/savanna.js`: lion(), zebra(), grass, acacia; call `load()` first. New animals: copy zebra() and change the parts. **paper** `worlds/papercut.js`. **collage** `worlds/collage.js`: halftone(), cutout(), torn(), strip(), tape(). **shader** `worlds/space.js`. **stick** extras `worlds/knights.js`: castle, horse, rider, helm. **3d**: `tools/avatar` models, demo `examples/pixar_carrot.js`. Each world file also holds its approved 5 s demo in `frame(t)`, 1920x1080: redraw for 1080x1920, never just crop.

## Voices (Ali, 2026-12-30: use the Supertonic 3 samples he heard in all Shorts)
Recipes in the spec: `"st:1"` or a blend `"st:1:.7,st:4:.3"`. IDs 0-4 are women, 5-9 men; each speaks English (`en`) and Hindi (`hi`, Devanagari text).
| Who | Base voice (.65 to .8) | Partner |
|---|---|---|
| Lantern Tales narrator, woman | st:1 lively | another 0-4 |
| Lantern Tales narrator, man | st:7 mid-pitch | another 5-9 |
| Second Look narrator, man | st:6 deep | another 5-9 |
| Second Look narrator, woman | st:4 calm | another 0-4 |
| Sheru, always | plain `st:9`, no blend | none |
| Titu and other male friends | st:7, st:5 or st:8 | another 5-8 |
| Women, children, Dadi | st:0 to st:4 | another 0-4 |
Alternate woman and man narrators. Speeds: narrators and Sheru 0.76, other characters 0.78, elders 0.72. Speak whole words, no digits. Give odd names a simple spelling in the TTS text ("tapeetum") and the right one in the caption. If setup printed "Supertonic missing", use the old Kokoro blends that run (Sheru plain hm_omega 0.88) and say so in the report. Paper Age History stays on Kokoro af_heart 0.88, because its names need exact IPA.

## Audio column
`sfx` = voice plus natural sound, no music. `paper` = voice plus paper sounds, no music. `rumble` = voice plus low space tone. `music` = voice, effects and music that fits the mood. Exception: Dil Ki Dhun keeps soft music under the nazm.

## Quality
Hook in the first 2 seconds, a new shot every 2 to 4 seconds, close-ups mixed with wides, someone acting in every shot, camera always drifting, props that move. Add detail to sets and props for each story: the presets are a starting point, not the finished picture. No text in the picture except captions and what the style allows.

## Limits
**No holy figures, for every brand (Ali, 2026-12-26):** never show, voice or put on a cover any prophet, the families or companions of prophets, God or gods, angels, or similar holy figures of any religion, and make no story about them. Kings, rulers and ordinary people of any faith are fine, and so are buildings in the background.
Original people and characters only. No real people's likeness, no known characters, no copying a creator's videos or naming them. No gore, weapons aimed at people, politics, conspiracy claims as fact, weight or calorie targets, medical or investment advice. Check facts with WebSearch.
