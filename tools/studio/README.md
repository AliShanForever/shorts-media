# Studio kit: faceless motivational and life-tip videos (Ali's 4th brand, see brand.json)

Look approved by Ali on 2026-12-24 (`examples/stand_next_to.js`): dark studio, one warm key light, glossy table with reflections, slow camera, small white captions with gold key words. NO people, faces, hands, avatars or animals. Realistic objects only. 1080x1920, 22 to 42 s.

## Steps (after `bash tools/avatar/setup.sh WORK` and `bash tools/studio/setup.sh WORK`)
1. `NAME.spec.json` (same format as the avatar kit, one narrator), then `python3 voices.py NAME1 NAME2 ...`
2. `NAME.js`: copy `examples/small_domino.js` (shortest) and import from `./studio.js`. Hang every shot on `T[i]` (start of line i). The same `t` must always give the same picture.
3. Stills: esbuild + `node r.js NAME still 1,3,5` + `bash sheet.sh NAME 6 260`, look once.
4. Music: copy `examples/music_example.py` or `examples/small_domino.music.py` into WORK, change key, tempo, chords and hits.
5. `nohup bash go.sh NAME1 NAME2 > go.log 2>&1 &` (about 20 s per second of video), then `bash pack.sh NAME1 NAME2`. Upload NAME.post.mp4, never NAME.mp4 (over 95 MB).

## studio.js
- `const S=await K.init('NAME')` gives `T, D, sc, cam, key, rim, root`. Add objects to `S.root` (reflections come from it).
- `K.MATS()`: ivory (the hero, "you"), gold / gold2 (value, others' success), roy (deep red), noir, grey (the past), wood, glass, green, chai, saf. Flat boxes: use roy or gold2, because noir goes black.
- Objects: `cup(mat,trim,liquid)`, `card(big,small,bg,ink,accent,unit)`, `box(m,w,h,d)`, `pillar(m,w)` with `scale.y` = height, `ball`, `coin`, `candle` (`.flame`), `hourglass(M)` (`.set(0..1)`), `sprout(M)`, `lat(points,m)` for any turned shape. All stand on y=0. Build new ones from `lat`, `box` and `mesh`, and add good ones to studio.js.
- `K.shot([camera],[look at],fov)`, `K.steamAt(t,[[x,y,z]])` every frame (`K.steamAt(t)` for none), `return K.render(t,{warm,bokeh,hz,hot:/^(gold|words)$/,labels:[[[x,y,z],'YOU',alpha]]})`.

## Framing
- 9:16 is narrow: at distance d with a 28 degree lens the half width is only d x 0.14. Show rows of objects from a diagonal, not from the side.
- Captions sit at y 1455 of 1920: keep objects above them by aiming the camera low (look-at y about .3 to .6).
- One idea per shot, a new shot every 2 to 4 s, the camera always drifting. First shot is a close-up with the object already in frame.

## Script
Hook on a concrete object, a small surprise, the turn ("you do this too"), one line to act on. Plain words, narrator at 0.86 to 0.88. No quotes put in real people's mouths. True stories and numbers are checked with WebSearch first. No investment, medical or legal advice, no "get rich" promises.

> 2026-12-25 (Ali): retired as a look. Second Look Daily now uses `tools/styles/` too, still with no people or avatars. `brand.json` and `pack.sh` here stay in use.
