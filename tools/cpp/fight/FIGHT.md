# Fight kit: Bijli Rani (Ali approved it on 2027-01-01)

Original heroes only. Never draw Ben 10, Spider-Man, Goku or any other known character, or a look-alike.
What Ali wants in a fight video: no narrator, each character speaks in their own voice, hits really touch the body and never pass through it, an English and an Urdu version of every episode.

## Characters
| Who | Made by | Voice in the spec (speed) | `low` in cfg |
|---|---|---|---|
| H Bijli Rani: mustard kurta, pink dupatta, blue hair streak, three glass bangles (one bangle, one strike) | `hero()` | `st:3:.75,st:0:.25` (.84) | none |
| V the moth, eats light. Enemy in episode 1, friend from episode 2 (Urdu: Parwana) | `vill()` | `st:6:.8,st:9:.2` (.92) | 84 |
| G stone giant from the moon, one red eye, broken in episode 2 | `golem()` in `examples/ep2.cpp` | `st:9:.8,st:6:.2` (.95) | 76 |
| M the eye in the moon | drawn in the film files | `st:9:.6,st:6:.4` (.95) | 74 |
Story so far: 1 she beats the moth, the moon opens an eye. 2 the giant falls from the moon, the moth saves her and gives the lights back, they win and become friends; the giant's eye says "My brothers are coming".

## Daily episodes (Ali, 2027-01-01)
One new episode a day, made in English and in Urdu: these are 2 of the 3 Lantern Tales videos. Read `ledgers/bijli-rani.md` first and add a row after. 45 to 75 seconds.
- Go on from the last cliffhanger. Each episode: a clear goal, 6 to 12 real hits, a turn nobody expects, one joke, one warm moment, a new cliffhanger. 9 to 14 short lines.
- New enemy, new place or new trick every time: the setting, moves, camera and breakables must differ from the last 3 episodes. Bijli, her bangles and the friendly moth stay the same. New enemies get a new shape AND a new voice, and go in the table above.
- No blood, no weapons used on people, no choking, no holy figures, no real people, no known characters or look-alikes.
- Cheapest way: copy `ep2.cpp` to the new name, keep `pose()` helpers, change the story, enemy drawing, hits, shots and props.

## Make an episode (in WORK, after the normal set-ups; copy `tools/cpp/*.hpp`, this folder's files and `examples/*` there)
0. `bash tools/cpp/fight/setup.sh WORK`. Then steps 1 to 6; `bash episode.sh prep NAME` runs 1, 2, 4, 5 and 6 together, and `episode.sh render NAME` makes both videos.
1. `NAME_lines.spec.json` (all lines, in order) and `python3 voices.py NAME_lines`. Urdu: `"hi"`, Devanagari text, Roman Urdu caption, simple Urdu words.
2. `NAME.cfg.json`: `hits` [name, fight second, freeze], `talk` [fight second, pause after] one per line, `words` [hit, comic word, height]. `python3 timeline.py NAME` stops the fight clock for each line, so a fight drawn once fits any language.
3. `NAME.cpp`, from `examples/ep2.cpp` (the newer pattern). `pose(f)` gives every fighter at fight second f. `strike()` a punch, `footTo()` a kick, `fistTo()` anything else, aimed at `onChest()` / `onHead()` / `kneeOf()`. `solve()` finds the distance between the bodies for each hit: list new ones in `AX`.
4. `bash check.sh NAME`: every hit `short 0.000`, gap under about .08, nothing passing through by more than about .05. Fix before rendering.
5. `python3 NAME.sfx.py NAME`, then `film.py still`, look once, then `film.py video NAME night`. film.py must look in WORK first: `-I.` comes before the kit folder.
6. Urdu copy: same `.cpp` with the two include names changed, its own cfg and lines.
Every speaker gets a face close-up, mouth visible. After a hit the body must react: fold, snap back, fly, break something.

## Thumbnails (Ali, 2027-01-01)
Clickbait style for every video: `tools/thumbs/README.md`. It replaces any `cover.py` step above.
