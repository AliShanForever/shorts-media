# Diya kit: emotional Hindi stories for Dil Ki Dhun (Ali, 2027-01-02)
Ali approved "Maa Ka Diya" and wants EVERY Dil Ki Dhun video like it, 5 a day. Look: 2D ink lines, painted night, one small warm light; voices with lip movement; Hindi captions with Roman under them; original soft music. All drawn in code, free. Look once at `approved.jpg` (the film), `cast.jpg` (people) and read `examples/maa.js` once: it is the pattern for every shot.

## The story is the job
- 50 to 80 seconds, 12 to 17 short lines, 2 or 3 speakers plus narrator (often the main person himself, "main"). One relationship, one object, one wound, one reveal, one answer that makes people cry, one closing line that turns to the viewer.
- The reveal is a FACT that changes what we already saw (she lights the lamp every night -> she is blind -> it was for him). Plan it first, then hide it in the early shots. Show it, do not only say it.
- Ordinary lives: father and his old cycle, a teacher's last class, two brothers and one umbrella, a grandmother's voice message, a tailor, a bus driver, a soldier's letter, a friend's tiffin. Not every story is a mother; not every one ends in death. Never the same relationship or object twice in a run, and not one from the last 15 rows of `ledgers/dil-ki-dhun.md`.
- Limits: no holy figures or worship scenes, no suicide or self-harm, no gore, no abuse shown, no politics, no real people, no copied film, ad or viral story.

## Steps
1. `bash tools/styles/voice_setup.sh && bash tools/diya/setup.sh WORK`, then work in WORK.
2. `NAME.spec.json` (copy `maa.spec.json`): N narrator, S the same person speaking inside the story (same recipe), others their own. Speeds .70 to .78, elders .70 to .72. Gaps .4 to .7, about 1.3 before the reveal, 2.4 after the answer, tail 4.5. Then `python3 voices.py NAME`, which prints when each line starts and ends. Voice rules: `tools/styles/README.md`.
3. `NAME.js`: exports `SC` (one row per shot: start, end, draw(x,t)) and `CAP` (one row per spoken line, pieces "Hindi|Roman", up to about 28 letters each). Shots must join and cover the whole length. 15 to 21 shots, each 2 to 5 s, cut just before the line starts. Mix tiny figures, two people, a face that fills the screen, hands.
4. `node engine.js NAME sheet 1,4,8,... 4`, one still per shot; look once at NAME.sheet.jpg, fix, look once more at what changed.
5. `NAME.music.py` (copy `maa.music.py`): change the chords, tempo and flute tune every time; put a sound on every action. `nohup bash make.sh NAME ... > make.log 2>&1 &` (about 3 minutes per film), then look at NAME.check.jpg.
6. COVERS IN ROMAN LETTERS ONLY (Ali, 2027-01-02): Urdu and Hindi viewers must both be able to read them. Copy the pattern of `examples/covers.js` (one `mk(name,'LINE ONE','LINE TWO',draw)` per film, `node engine.js cover covers.js`): one huge face with a strong feeling, the object, and a 4 to 8 word question in A-Z letters that does not give the answer away. No Devanagari on signs in the picture either; signs inside the films are Roman too.

## The cast: 100 people (Ali, 2027-01-02: "change characters, add 100 characters and use them in different videos")
Every person in a new film comes from `people.js`. Do NOT use `K.ma`, `K.son`, `K.kaka`, `K.kid`, `K.miss` or `K.back` for people any more (old films keep them); `K.hand` stays. Look once at `people.jpg` (all 100 with names).
- Cast first, one call per film: `python3 pick_people.py REPO "TITLE" "old m:farmer" "child f" "adult m:driver"` (age child teen adult mid old any, sex m f any, words from the job). It gives people who were never used, then those used longest ago, and saves them in `ledgers/people-used.json` (commit it). Write the story around who comes out. `--left` counts the unused.
- `const N=require('./people.js')`; `at(x,X,Y,s,()=>N.draw(x,'jagat',{...acting}))` with the same acting options and size as before (turn gx gy open sad smile brow tear m breath hy tilt lit happy wide blind wind t); `N.back(x,'jagat',{lit,tilt})` from behind; `K.hand(x,X,Y,s,r,{...N.arm('jagat'),curl,mir,arm,sy})` gives the right skin and sleeve (scale about .6 to .8 of an adult's for a child).
- The same person younger, older or in other clothes: `as`, for example `{as:{age:'old',hc:'#dedae0',fc:'#dedae0',bc:'#d9d4cf'}}` or `{as:{cloth:'jacket',c1:'#2c3a66',c2:'#e9e4d6'}}`. A child who is an adult later needs two people who look related, or `as` with `age`.
- In `stand(...)` and crowds use them too, other people for background figures. New people: add a row in `mklist.py`, run it, then `node psheet.js`.

## Pieces (`const {...}=require('./parts.js')`)
- People, origin = middle of the face, about 400 tall head, body down to 1500: `K.ma` woman, `K.son` man, `K.kaka` old man, `K.kid(x,'son'|'ma',o)` child, `K.back(x,o)` from behind (`sari:'#..'` for a woman), `sit(x,o,t)` seated woman. Put them with `at(x, X, Y, scale, ()=>K.ma(x,{...}))`.
- Change the look every time: skin, hairC, glasses, jacket, shirt, beard 0..1, strap (bag); woman: sari, border, blouse, grey 0..1, age 0..1, hood:0 (no pallu, braid 1/-1/0), bindi:0, jewel:0; old man: turban '#..' or 0, kurta, shawl.
- Acting: turn -1..1, gx gy (eyes), open (`blink(t)`), sad, smile, brow, tear 0..1, blind, m (`mouth('M')` = lip movement of that speaker), breath `br(t)`, hy and tilt (head), lit -1/1 side of the light, lb light from below.
- `K.hand(x,X,Y,scale,angle,{curl,arm,sleeve,sy,bangle,mir,sk})`: fingers up. Long `arm` so that its end is off screen. A hand on a cheek goes beside the mouth, never over an eye.
- Sets: `S.sky(x,t,{moon:[x,y,r],k:'name',c:[4 colours]})`, `S.house`, `S.city`, `S.tree`, `S.palm`, `S.hut`, `S.mist`, `S.matka`, `porch`, `rain`, `leaves`. Draw new sets for each story (bus, classroom, shop, hospital corridor, rooftop, kitchen) with `bg('unique-name',w,h,g=>...)`, `sh` (shape with shadow and rim), `ln` (pen line), `paint` (brush strokes). Do not use the mud house in every film.
- Order in a shot: sky or set, `x.save();cam(...)`, people, props, `sp()` for the lamp's place on screen, `x.restore()`, `light(x, cold colour, [[x,y,radius,'#ffae5c',strength]])`, `glow`, weather. Every shot has one warm light: lamp, window, phone, bulb, stove, headlight.
- `flame`, `diya`, `lim` (thick limb). The side-view walk in `maa.js` is the weakest shot; prefer walking seen from behind.
Improve the kit when a story needs it, keep old calls working, and push. The idea of this look comes from github.com/sanskarprajapati/claude-2D-animation (MIT, licence in LICENSE-sfx.txt); `sfx.py` is from there.
Added 2027-01-02 (Khaali Stop, Masterji Ka Tiffin; see `examples/stop.js`, `examples/roti.js`):
- Caption colours per speaker: export `COL:{D:'#ffd27a'}` next to SC and CAP. Anger: `sad:-1.5,smile:-.75,brow:-.7`. `cap:'#..'` on `K.kid` or `K.kaka` = knitted cap. Little girls: `bindi:0,jewel:0`.
- `K.hand(...{point:1})` = one finger; only for pressing a button, tilted. Raised upright it looks like a rude sign: show "look there" with an open hand.
- Film files run as two render halves: a `bg('name',...)` used in two shots must be drawn by one shared function, or the second half misses it.
- Sets to borrow and restyle, not repeat soon: bus (side, front, inside), hospital, bus stop; class room, dhaba, book room, roti, tiffin box.
Added later on 2027-01-02 (chutkula, jhandi, chalk, joote, jeb in `examples/`):
- `props.js` (Q): `wall(x,key,g=>..)` cached painted backdrop, `fillw`, `txt` (Roman sign text), `box`, `desk`, `planks`, `bulb`, `lampT`, `streetlamp`, `steam`, `stand` (whole person in a wide shot). Start every new story from it.
- `score.py`: `compose(bar,chords,style,level,quiet,phrases,end)` plus `tune('72:1 74:.5')`, `steps`, `heart`, `birds`, `horn`, `hiss`, `tick`, `sparkle`. Change key, bar and tune each time.
- `K.miss(x,{jacket,shirt,braid})` = young woman in a coat or track suit. `stache` and `browC` on `K.kaka` make him young. Roman caption line is now bigger.
- A caption row must not be cut into pieces shorter than about half a second: look at NAME.pauses.json.

## Fastest way to make films (2027-01-02, ten films in one go): start here
Pattern files: `examples/gen10.py`, `examples/deewar.js`, `examples/deewar.music.py`, `examples/covers10.js`.
1. One table per film like in `gen10.py`: voices, then a line per sentence `WHO speed gap hindi|roman / hindi|roman`. It writes NAME.spec.json and NAME.cap.json (captions). Then `voices.py` for all films in one call.
2. `NAME.js` with `shots.js`: sets (`f` draws, `amb` cold colour, `L` warm lights, `sky:1` when the set uses S.sky) and a list of shots `[line, at, S('set',[people],{options})]`. Times follow the voice by themselves: at 0..1 is a place inside the line, 1.2 is 0.2 s after it. People: `{id,X,Y,s,say:'K',turn,gx,gy,sad,smile,tear,back,as}`; any number may be `[from,to,start,end]` or a function of t. Options: z, cx, cy, desk, pre, prop, hands, over (in front of the hands), old, flash, end.
3. `python3 stills.py NAME ...` checks the joins and short captions and draws one still per shot.
4. Music: `from score import *`, `auto(bar,chords,style,turn_line,answer_line,motifs,end_chords)` builds the score from the script; sounds sit on `at(line,part)`.
5. All covers of a run in one file like `covers10.js`.
