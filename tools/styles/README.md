# Drive styles kit: the only look for every video (Ali, 2026-12-25)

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
- **One subject, very large**, with a strong feeling or something odd happening to it: shocked, laughing, caught, broken, too big, too small. Faceless brands use the main object at its strangest moment.
- **2 to 5 words** that open a question the video answers. Not the title again, never a full sentence. Good: "STOP / YAWNING!", "GAJAR CHOR / KAUN?". Weak: "Yawning facts". It must be true: never promise something the video does not show.
- **Bright and simple:** the last line sits on a colour slab. Change the slab colour within a run (#ffe11f, #ff3b30, #35e0ff, #7dff5a, #ffd1e0) so the profile grid does not look the same.
- Words never cover a face. No small text, no real people, no logos.

Make it: `python3 cover.py NAME --t 3.2 --text "LINE ONE|LINE TWO" --focus .5,.3 --zoom 1.5` writes `NAME.cover.jpg` (1080x1920). It draws NAME.js without captions. `--focus` is the face or main object in the frame (0 to 1), not the body. Options: `--slab '#ff3b30'`, `--ring .5,.7,.13` (circle a detail), `--pos bottom`. If NAME.js draws its own caption text instead of drawCap, skip that text when `window.NOCAP` is set. If no moment is strong enough, add a cover pose to NAME.js, for example when t is 99, and use `--t 99`.
Check a brand's covers together, once: `python3 cover.py --sheet A.cover.jpg B.cover.jpg C.cover.jpg`, then look at `covers.jpg`. It is phone size: if you cannot read the words or tell what the picture is in one second, redo that cover once.
Long 16:9 films: the paper-history-film skill draws its own 1280x720 thumbnail.

## Engines
- **toon**: `toon(x, look, pose)` draws at feet 0,0, about 600 tall. `look` is a name from `LOOKS` (picture: `cast2d.jpg`) or `{...LOOKS.west, hatC:'#333', topC:'#246'}`. Change hair, clothes, hat, colours and skin so every video has new people. Pose: `mood` (happy proud laughing sad worried angry shocked smug sleepy neutral), `talk` 0..1 (use `env(D,t,'A')`), `open` (use `blink`), `look:[x,y]`, `turn` -1..1, `head`, `lean`, `hop`, `walk` phase, `A:[[upper,lower],[upper,lower]]` arm angles from hanging down, outward positive (0 screen left), `flip`, `s`. It returns both hand positions, for props. Tops: hoodie suit vest tee shirt uniform dress robe fur cape bare none. Heads: human round lion wolf bear rabbit monkey fox elephant. Sheru in 2D is `sheru2d`.
- `backdrop(set, palette, {seed})` returns a 1400x1920 canvas; draw it at x -160 and drift it. Sets and palettes: `sets.js`, picture `sets.jpg`. Ground y 1240, feet y 1290 to 1400, captions y 1560. For `office` draw `desk(x)` after the person.
- `finish(x, name, t)`: grain sepia grey ink oil none. Call before captions. For ink draw the crimson parts after it.
- **beast** `worlds/savanna.js`: lion(), zebra(), grass, acacia; call `load()` first. New animals: copy zebra() and change the parts. **paper** `worlds/papercut.js`. **collage** `worlds/collage.js`: halftone(), cutout(), torn(), strip(), tape(). **shader** `worlds/space.js`. **stick** extras `worlds/knights.js`: castle, horse, rider, helm. **3d**: `tools/avatar` models, demo `examples/pixar_carrot.js`. Each world file also holds its approved 5 s demo in `frame(t)`, 1920x1080: redraw for 1080x1920, never just crop.

## Audio column
`sfx` = voice plus natural sound, no music. `paper` = voice plus paper sounds, no music. `rumble` = voice plus low space tone. `music` = voice, effects and music that fits the mood. Exception: Dil Ki Dhun keeps soft music under the nazm.

## Quality
Hook in the first 2 seconds, a new shot every 2 to 4 seconds, close-ups mixed with wides, someone acting in every shot, camera always drifting, props that move. Add detail to sets and props for each story: the presets are a starting point, not the finished picture. No text in the picture except captions and what the style allows.

## Limits
Original people and characters only. No real people's likeness, no known characters, no copying a creator's videos or naming them. No gore, weapons aimed at people, politics, conspiracy claims as fact, weight or calorie targets, medical or investment advice. Check facts with WebSearch.
