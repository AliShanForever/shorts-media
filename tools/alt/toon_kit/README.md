# TOON KIT: Style 3, "anime family story"
The look of the Lantern Tales reel "38 number aaye, toh Zain ne result chhupa diya" (instagram.com/reel/DhQMC8DzuTV): thick-ink 2D anime
characters with big eyes, blurred South Asian homes and streets, cold blue night light that turns warm at the emotional moment, a Hindi
narrator plus character voices, uppercase Hinglish captions (narrator yellow, dialogue cream), 30 to 48 s.

Setup (once per session): story-shorts scripts/setup.sh (Kokoro), `pip install -q --break-system-packages cairocffi`, fonts Nunito.ttf in
/home/claude/fonts/ AND Nunito.ttf + Kalam-Bold.ttf in ~/.fonts (raw.githubusercontent.com google/fonts, ofl/nunito, ofl/kalam), `fc-cache -f`.

Run: `python3 run_toon.py story.py WORKDIR vo` (timing only), `... stills` (WORKDIR/stills.jpg, 2 per shot, `stills 3,7` = only those shots),
`... all` (WORKDIR/final.mp4 + sheet.jpg; about 1 to 2 minutes, start it with setsid nohup and poll). Mixing, 48 kHz resampling, captions and lip
sync are done inside: do not add other steps.

## Story file: copy the structure of a file in ../toon_stories/ (galat_number.py, gullak_ka_chor.py, abbu_ki_class.py)
- VOICES {who: (blend recipe, speed)}; 'n' = narrator (yellow captions). Hindi base 0.55 to 0.6. Narrator 0.9, men 0.88 to 0.92, elders 0.82, kids 0.92 to 0.95.
- LINES [(who, Devanagari, Roman Hinglish, gap after)]: 10 to 13 short lines. Both texts must have the same words in the same order.
- SHOTS [(anchor, fn, opts)]: 13 to 16 shots, 1.2 to 4 s each. anchor 3.5 = halfway through line 3, 3.99 = its end. Never the same framing twice in a row.
  opts: bg=function(g) (still set), blur (8 close-up, 3 wide), mood ('night','rain','warm','gold','day','dusk','ward' or ('night','warm',anchor,seconds)),
  cam=(x0,y0,zoom0,x1,y1,zoom1), shake, par.
- fn(g, T, u, S): T seconds in the shot, u 0..1, S.t time, S.m(who) mouth level or None, S.after(anchor, d) 0..1 eased, S.T(anchor) seconds.
- MUSIC dict(a='sad|playful|tender', b='tender', turn=anchor, bpm, key, seed): change key, bpm and seed every video. SFX [(anchor, name, gain[, seconds])].

## Characters (toon.py): Char(age, sex, skin, hair, hc, outfit, c1, c2, c3, beard, glasses, cover, shawl, cap, grey, flower, iris, seed)
draw(g, x, y, scale, S.t, look=(x,y), op=eye open, brow=1 worried..-1 angry, wide, mouth='soft|smile|grin|sad|wavy|flat|o|talk', talk=S.m(who), tear, blush, sweat,
happy=True (closed smiling eyes), tilt, back=True, legs=True, armL/armR=(x,y), handL/handR='grip|palm|point', hide=(1,) or arms=False).
(x,y) = middle of the face. Close-up scale 1.4 to 1.5 at y about 690; keep the chin above y 1250 (captions sit at y 1470).
To hold a prop: draw(arms=False), draw the prop, then arm(g, side, (x,y), 'grip', rot). Hand on someone's head: arm(..., 'palm', .1, fold=.06), with the other head clearly LOWER (about 270 px).
ear() = on the phone, scribble() + pen() = handwriting, pov_phone(), hold(). Sets and props are in sets.py: room, classroom, lane, park, ward, door, window, table, bed, paper, gullak, tiffin, bat ...
Add new hair, outfits, sets and props there when a story needs them (every video gets a new cast and at least one new set or prop), using ink()/shaded() so the outline matches.

## Story rules
One small everyday secret between two people who love each other (family, neighbours, teacher, friends): a strange hook in line 0, a hidden object, a reveal that turns the light warm,
then a last line of 2 to 5 words that echoes the first half. Never a death used as a shock, no preaching, no moral spelled out. At most one tear scene per run. New premise, names, cast, voices every time (check the ledgers).
Used so far: failed result hidden in a box (Zain), wrong number every night (Hamza, Amma), thief who adds money (Kabir, Hina), father at night school (Meher, Yusuf).

## Check before posting
stills.jpg: no arm across a face, no doubled arms, no prop hidden by hands, nothing over the face, captions clear of faces. Then sheet.jpg of the final.

## Translation (same story, second language)
Every story file also has TR = dict(en=dict(voices={same keys as VOICES: (English blend, speed)}, text={'on-screen Hinglish writing': 'English'}, lines=[one English line per LINES row, same order])).
`TOON_LANG=en python3 run_toon.py story.py WORKDIR_EN all` redraws it with English voices, lip sync, measured caption times and translated on-screen writing. Shots follow the lines, so nothing else changes.
Write natural English of about the same length, not word for word; keep names. Other languages the voice model speaks: es, fr, it, pt (add TR['es'] and so on; no Urdu/Hindi needed, that is the original).
Who gets what: the Hindi/Urdu original goes to Jungle Ka Boss (Instagram only), the English version to Lantern Tales.
