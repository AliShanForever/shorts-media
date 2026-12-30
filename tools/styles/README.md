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

## Cover (thumbnail): every video needs one (Ali, 2026-12-26)
The cover is what earns the click. It is a poster, not a leftover frame. Plan it with the story, before drawing.
**Pick ONE layout per cover, from what the most-viewed videos in these niches share (checked 2026-12-26). Use the layout, never anyone's actual picture, character, logo or wording.** Within a run each cover of a brand uses a different layout.
| Layout | When | How |
|---|---|---|
| **1. Big face** | a person or animal drives the story | head fills a third to half of the cover, looking at us or at the odd thing, one clear feeling. A real expression beats a scream |
| **2. One thing on flat colour** | explainers, tips, brand 4 | the subject alone on a single bright flat colour (yellow, white, sky, coral). Draw it as a cover pose at t 99 with no backdrop |
| **3. Arrow** | one detail is the surprise | layout 1 or 2 plus one curved red arrow to that detail: `--arrow x1,y1,x2,y2`. One arrow, never more, and never at nothing |
| **4. Big against tiny** | rivals, danger, scale | a huge one and a tiny one in the same picture: roaring lion and calm mouse, giant wave and one boat |
| **5. Two worlds** | before and after, right and wrong, two sides | cold dark half against warm bright half: `--split B.jpg` |
| **6. No words** | the picture is already unbelievable | `--plain`. Only when it passes the one-second test without the title |

Best starting points: Jungle Ka Boss 1 and 4; Lantern Tales 2 and 3; Second Look Daily 2, 3 and 5 (objects only, no faces); Paper Age History 1, 4 and 6.
**Score it at phone size, 1 point each; under 5, redo once:** (a) I can say what it shows in one second; (b) one subject, not three; (c) it raises a question; (d) the subject stands out from the background (bright on dark or dark on bright); (e) at most 3 words, 5 at the very most, and they add to the title instead of repeating it; (f) it is true to the video.
Bottom right stays empty on 16:9 covers: YouTube puts the length there.

- **One subject, very large**, with a strong feeling or something odd happening to it: shocked, laughing, caught, broken, too big, too small. Faceless brands use the main object at its strangest moment.
- **2 to 3 words, 5 at most,** that open a question the video answers. Not the title again, never a full sentence. Good: "STOP / YAWNING!", "GAJAR CHOR / KAUN?". Weak: "Yawning facts". It must be true: never promise something the video does not show.
- **Bright and simple:** the last line sits on a colour slab. Change the slab colour within a run (#ffe11f, #ff3b30, #35e0ff, #7dff5a, #ffd1e0) so the profile grid does not look the same.
- Words never cover a face. No small text, no real people, no logos.

Make it: `python3 cover.py NAME --t 3.2 --text "LINE ONE|LINE TWO" --focus .5,.3 --zoom 1.5` writes `NAME.cover.jpg` (1080x1920). It draws NAME.js without captions. `--focus` is the face or main object in the frame (0 to 1), not the body. Options: `--slab '#ff3b30'`, `--ring .5,.7,.13` (circle a detail), `--pos bottom`. If NAME.js draws its own caption text instead of drawCap, skip that text when `window.NOCAP` is set. If no moment is strong enough, add a cover pose to NAME.js, for example when t is 99, and use `--t 99`.
Check a brand's covers together, once: `python3 cover.py --sheet A.cover.jpg B.cover.jpg C.cover.jpg`, then look at `covers.jpg`. It is phone size: if you cannot read the words or tell what the picture is in one second, redo that cover once.
Long 16:9 films: draw the picture without words, then `cover.py --img art.png --size 1280x720 --side left --text "..." --focus x,y --out thumb.jpg`, and the tall cover from the same or a stronger picture. Same layouts and score.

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
