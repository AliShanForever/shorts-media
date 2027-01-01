# C++ kit: Ali's ten favourite looks (2026-12-28)

One scene file, ten looks. Engine adapted from github.com/petergpt/cpp-3d-styles (MIT; keep `LICENSE-cpp-3d-styles.txt`). The scenes, cast and props here are ours. Never re-render or post the original author's own films.
Pictures: `looks.jpg` (same scene in all ten), `cast.jpg` (heads, tops, hats, gestures), `sets.jpg` (sets and props). Look at each once.

Looks: `night` 529 ninja anime, `day` 489 anime, `clay` 4, `pixel` 535, `felt` 419, `origami` 279, `woodblock` 305, `comic` 594, `voxel` 234, `neon` 341. `pick_style.py` prints which one (engine `cpp`, field looks).

## Make a video (work in WORK, after `bash tools/cpp/setup.sh WORK`; F=REPO/tools/cpp/film.py)
1. `NAME.spec.json` and `python3 voices.py NAME` exactly as for the other styles. Extra key `"hot":["word"]` = gold caption words (lower case).
2. `NAME.cpp`: copy the nearest pattern and change the story, cast, set, props and every shot: `cpp_sheru.cpp` (characters talking), `cpp_moon.cpp` (explainer, one person), `cpp_plant.cpp` (faceless, objects only; Second Look Daily).
3. `python3 $F still NAME LOOK 1,3,5,8` and look at `NAME.LOOK.sheet.jpg` once. Put one time in each shot.
4. Sound: `NAME.sfx.py` as in the patterns, ending in `finish(...)`, then run it.
5. `nohup python3 $F video A LOOKA B LOOKB > film.log 2>&1 &` and poll. About 15 to 20 s per second of video, 5 to 8 minutes for a Short. It adds captions and sound and writes `NAME.mp4` and `NAME.check.jpg` (look once). One film command at a time.
6. Cover: `python3 $F cover NAME LOOK 3.2`, then `python3 cover.py --img NAME.art.jpg --text "TWO|WORDS" --focus X,Y --zoom Z --out NAME.cover.jpg`. A special cover pose: draw it when `t>90` in film(), and use 99.
Labels in the picture: `NAME.labels.json` = `[[t0,t1,x,y,"EARTH",72],...]`, x and y 0 to 1 (keep y under .70).

## Scene file
```cpp
#include "kit.hpp"
#include "NAME.talk.hpp"            // made by film.py: Q[i], QE[i] = start and end of line i, TOTAL, talk("S",t), shot(...)
void film(Stage&d,float t){float u;int k=shot(t,{0,Q[1]-.2f,Q[2]-.2f},u);   // k = shot number, u = seconds in it
 setVillage(d,SUNSET,3);            // ONE set call first
 Act a;a.at={-.4f,0,0};a.turn=.3f;a.open=blink(t);a.talk=talk("S",t);gest(a,"wave",t);
 person(d,SHERU(),a);
 cam({0,1.3f,6},{0,1.05f,0},2.4f-.05f*u);}   // eye, target, metres across the picture
```
- Metres, x right, y up, z to the camera, ground y=0. A person is 1.95 tall and faces the camera at turn 0 (+ turns to screen right). Two people stand at x -.45 and .45; small ones at size .7.
- `cam` width: 1.1 face, 1.5 chest up, 2.4 full body, 3 two people with room, 4 wide. Drift it a little in every shot. Keep heads between 15 % and 60 % of the height: captions sit at 76 %.
- **Fig** (who): `kind` HUMAN LION BEAR RABBIT MONKEY FOX ELEPHANT WOLF CAT TIGER; `skin muz hair top topC inC pants shoe hs hat hatC body size`, `shades chain beard glasses`. `top` TEE SUIT KURTA HOODIE VEST; `hs` SHORT LONG BUN SPIKY BALD BRAID; `hat` CAP TURBAN CROWN COWBOY CHEF SCARF. `SHERU()` is fixed: add only a hat. New people in every video.
- **Act** (doing): `at turn talk open mood(-1..1) brow(-1 angry..1 surprised) yaw nod(+ down) tilt lean crouch(0..1) hop(m) walk(phase 0..1, -1 stands) look{x,y} hand[2]` (body space; [0] = screen left). `gest`: rest wave point pointup hips cross think cheer shrug hold phone namaste talk. Set `hand[]` after gest() to change it. `Body b=person(...)` returns `b.hand[0..1]` and `b.head.p`, to put things in hands.
- **Sets**: `setJungle setVillage setCity setLake setDesert setSnow setRoom (d,NOON|SUNSET|EVENING,seed)`, `setStage(d,seed)`, `setSpace(d,seed)`, `setPlain(rgb(0xf6cf5a))`. After it you may change `W.ground, W.hor, W.zen, W.disc, W.discR, W.wall`.
- **Props**: table book cup clock_ coin coins bulb sprout pot door hourglass heart boat planet moon arrow3 burst dust tree palm bush rock house lampPost; arguments are in `sets.hpp`.
- **New props** from shapes: `d.ell(MAT,centre,{rx,ry,rz},col,rot)`, `d.solid(MAT,a,b,r1,col,r2)` cylinder or cone, `d.box(MAT,centre,half,col,rot)`, `d.ring`, `d.tube(MAT,n,sides,[&](float u){return V;},col,r1,r2)`, `turn(d,MAT,Space{p,rot},col,{{y,rx,rz},...})` a lathe, `d.grid(MAT,nu,nv,[&](float u,float v){return Vertex{pos,col,{u,v,0}};})`. Rotations `rx ry rz(a)`. Materials: CLOTH SKIN SILK WOOD LEAF MATTE normal; METAL GOLD GLAZE shiny; BRIGHT glows; INK flat dark detail; PAINT whites; PANE far background; SET scenery.
- Easing: `s(a,b,x)` 0 to 1 smooth, `pulse(a,b,c,d,x)`, `mix(p,q,k)`, `frac`, `rnd(int)`, `bipolar(int)`. Same t must give the same picture: no static state, no rand().

## Quality
Every shot: someone or something acts, props move, the camera drifts. New shot every 2 to 4 s. Add at least two props of your own per story. Each look must suit the story (RULE line). Pixel and voxel need big shapes. Improve the kit when a story needs it, keep old calls working, and push.
All limits in `tools/styles/README.md` apply: no holy figures, no real people, no known characters.
If a C++ video still fails after one fix, make that story in a Drive style instead and say so in the report.

## Fights
Hero fights with real contact, dialogue and an Urdu copy: `tools/cpp/fight/FIGHT.md` (Bijli Rani).

## Thumbnails (Ali, 2027-01-01)
Clickbait style for every video: `tools/thumbs/README.md`. It replaces any `cover.py` step above.
