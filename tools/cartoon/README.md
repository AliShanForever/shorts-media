# Cartoon kit: four styles Ali approved (2026-12-28)

`stickkit` stickman people, `neonkit` neon signs (anime.js), `islekit` low-poly island (Three.js), `tumblekit` real physics (Matter.js). `pick_style.py` prints which one (engine `cartoon`, field looks). Pictures: `looks.jpg` (the four patterns, top to bottom). Look at it once.

## Make a video (work in WORK; `tools/styles/setup.sh` has already copied this kit there)
1. `NAME.spec.json`, `python3 voices.py NAME`, exactly as for the other styles.
2. `NAME.js`: copy the pattern and change the story, cast, props and every shot. `Q[i]` = when line i starts: hang every shot and event on it. Same t, same picture: no `Math.random`, no clocks.
3. Stills, sound, render, cover as in `tools/styles/README.md` steps 3 to 5: esbuild, `node r.js NAME still ...`, `sheet.sh`; `NAME.sfx.py`; `nohup bash go.sh A B > go.log 2>&1 &`; `python3 cover.py NAME --t ...`. In the patterns `t>90` jumps to a strong moment, so `--t 99` gives cover art without captions. Render: 3 to 7 minutes per Short; one `go.sh` at a time.

| Style | Pattern | Brands |
|---|---|---|
| stickman | `toon_rain.js` | Lantern Tales |
| neon | `toon_neon.js` | Lantern Tales, Second Look Daily |
| island | `toon_isle.js` | Lantern Tales, Second Look Daily (`people:false`) |
| tumble | `toon_tower.js` | Jungle Ka Boss; Second Look Daily with THING pieces only |

## stickkit
Order in a frame: `K.city(cam,mood)`, `x=K.layer('act',cam)`, draw people and props on x, optional `K.rain(cam,t,amount,umbrella)`, then `x=K.show(cam,t,{wet,rain,warm})`, then captions on that x.
- cam `{x,y,z}` = the centre of the picture and the zoom: z 1.2 two people, 2 one face (y about 900). Ground line `GY` 1400.
- moods: dusk night day storm dawn. Own set: draw on `K.layer('sky',cam,.2)`, `'far'` .45, `'near'` .75, `'mid'`, or on `K.ctx` for a cutaway (see soil()).
- People: `K.folk(skin,top,{hair})`, new ones each video. `K.actor(x,'id',WHO,pose,cam)`. Pose: `x y s face breath look(-1..1) lookY blink brow sad(+ worried, - angry) mouth(-1..1) open(0..1, use env(D,t,'N')) wide laugh tilt headX headY bend hands{l,r} showH{l,r} tuck glasses`. `y=K.standY(GY,s)`. Keep the head clear of the props.
- Hands: `K.handTo(pose,'r',[worldX,worldY])`, reach about 190; then `K.gripHand` over the prop. An idle arm ends without a hand.
- Walk: `w=K.makeWalk({pts:[[x0,GY],[x1,GY]],t0,t1,steps,s})`, `q=w.at(t)`, `K.walkPose(pose,q)`, with pose.x=q.c[0]. Never slide a standing person. `w.plants(D.total)` gives the footstep times.
- Props: umbrella, cup, clock, lamp; `kf(t,[[t0,v0],[t1,v1]])` for smooth values.

## neonkit
`N.begin()`, draw, `x=N.end(t,{zoom,at,room})`, captions. `await N.fonts()` in load.
- `N.tube(path,colour,on,width,transform,draw,off)`: path a Path2D, on 0..1, `transform=c=>{c.translate(..);c.scale(..)}`, `draw=[progress,length]` draws it on, off = how visible the dead glass is (0 for moving shapes).
- `N.sign('word',y,size,colour,on)`: 1 or 2 short words (size 330 for 4 letters, 160 for 11). `N.flick(t,t0)` = switch-on flicker.
- Shapes that melt: `N.shape([...18 points around 0,0...])`, about 500 wide, then `tl.add(o.s,{d:OTHER,duration:600},ms)`. Every shape has exactly 18 points; go round the same way and start near the same place. Ready: HEART BIRD_UP BIRD_DOWN; MOON and BOLT are plain paths.
- 2 to 4 colours at a time, one main subject, tubes 8 to 14 wide. Always something flickering or moving. No text except short sign words.

## islekit
`x=K.scene(t,{night,lamp,beamAt:[x,z],beam,boat,windows:[0..1 x3],dock,people,wave,moon,cam:{ang,dist,h,look},update})`, then captions. Metres, y up; the island is about 4 in radius, top at .68, lighthouse at -1.2,-1.0.
- cam: dist 25 whole island, 13 to 15 half, 11 one thing; ang 0 = from the front, change it slowly. A new cam per line.
- `K.course([[x,z],...])(u)` boat path; `K.HOME` = comes in lost, turns, docks.
- New things: `K.add(geometry,K.M('#colour'),[x,y,z],K.isle)` (from `K.THREE`), moved in `update(t)`. Hide parts with `K.P3.lighthouse.visible=false` (also boat, dock, beam, trees[i]). Do not repeat the lighthouse story: use other things (well, windmill, bridge, lonely tree, kite, bell, balloon, snow).

## tumblekit
`S=K.tower(list,{wobble,release,dur,kick,sway})` in load; list bottom first, `{k,t}` with t = when it drops in. Then `K.camera(t,zoom,K.shake(S,t),bg,[cx,cy],follow)`, `K.drawTower(S,t,{mood,look,talk})`, `K.uncam()`, `K.leaves(t)`, captions.
- Animals: elephant hippo lion monkey fox frog, chick (`K.chick`, Chotu). Give any a new `w,h`. Moods: ok worry shock dizzy happy. `talk:i=>env(D,t,'S')` moves the mouth. New animals: add a branch in animal().
- `lion` is Sheru: suit, chain, shades. He must be in every episode, and stand up for his last line: `S.A[i].calm=second; S.A[i].calmX=690`.
- Things: `{k:'book'|'crate'|'block'|'ball',w,h,c:'#colour',label}` on `K.plain(colour,floor)`. Add your own to THING.
- `S.hits` = [second, speed] of every bump, `S.lands` = drop-in times, for the sound. `S.at(t)[i]` = [x,y,angle,top]. A tower with a passenger on top must be under 1250 tall, or zoom to .9.
- Not every story is a falling tower: use drops, piles, one piece pulled out (`kick` small), a lone ball.

## Quality and limits
As in `tools/styles/README.md`: hook in 2 seconds, a new shot every 2 to 4 seconds, acting in every shot, no holy figures, no real people, no known characters. The patterns are examples: never post them or reuse their stories, casts or lines. If a video still fails after one fix, use a Drive style (`--cpp 0`) and say so in the report. Improve the kit when a story needs it, keep old calls working, and push.
Licences: stickkit's engine is MIT (`LICENSE-stickman-skill.txt`); anime.js, Three.js and Matter.js are MIT, Pacifico is OFL.

## Thumbnails (Ali, 2027-01-01)
Clickbait style for every video: `tools/thumbs/README.md`. It replaces any `cover.py` step above.
