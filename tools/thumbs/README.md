# Thumbnails: the clickbait style (Ali approved it on 2027-01-01, for EVERY video of EVERY brand)
Look at `approved.jpg` once: that is the level. The old style (white text, a coloured slab, a leftover frame) is retired.

## What every thumbnail has
1. **One huge subject** cut out with a white outline and a glow, filling half the picture or more, with a strong feeling: scared, frozen, shocked, towering. Never a small figure in an empty scene.
2. **A hook of 1 to 4 words** in giant letters near the bottom (y about .80), as a question or a shock that is NOT the title: GAME OVER? / NO POWERS! / JAM GAYA?! / PICK ONE! / SHE KNEW?
3. **Two or three extras** that point at the secret: red arrow, red ring, label sticker (2 LEFT!, REAL, FAKE, LIGHT OFF), health bars, a big number or sum of money, OR badge.
4. **A full background**: glow and rays behind the subject, skyline, snow, trees or cash, flying pieces, sparks. Two strong opposite colours.
5. **True to the video.** Exaggerate feelings, never facts. No invented numbers ("99 % pick wrong"), no object or person that is not in the video, no result the video does not give. Open the script first and take its strongest line: the penny video says "a million dollars or one penny?", so that is the cover.

Brand rules: Jungle Ka Boss and Urdu videos in Roman Hinglish or Urdu, the rest English. Second Look Daily: objects only, never a person, face, hand or animal. Paper Age History: paper look, 16:9 plus a tall one. No known characters, no real people, no logos, no holy figures.

## Layouts (`layouts.py`, one function each; copy the nearest and change pieces, words, colours)
| Function | Use it for |
|---|---|
| `A` danger | hero in front, enemy or problem filling the dark behind, health bars |
| `B` giant | tiny subject in a ring against something enormous |
| `C` reaction | the worst or funniest second of the story, a friend reacting |
| `D` two states | same thing before and after, on and off, right and wrong |
| `E` choice | this OR that, with a sum or a number |
| `Fp` torn | one picture torn into two truths, a witness beside it (16:9 paper) |
Different layout for each of a brand's covers in one run, and new colours.

## Make them (all covers of a run in one script)
1. `bash tools/thumbs/setup.sh WORK_THUMBS` (its own folder). `cov.cpp` holds the pieces: each `if(n==K)` draws one person or thing on plain grey. Change or add pieces: same people, clothes and objects as in the video, bigger and with a stronger face. The cast and props are those of `tools/cpp/README.md`; covers of videos in any other style are drawn with them too.
2. `python3 cut.py cov day 100,104,...` cuts them out exactly (`cov.100.png`, ...). Look `day` is brightest; `neon`, `clay`, `felt` and the others also work.
3. Put the pieces together in a copy of `layouts.py`. Tools in `viral.py`: `Cover glow rays put text tag arrow ring bar bolt skyline debris embers eye`. Positions are 0 to 1. Keep words and faces between y .13 and .87: the profile grid cuts the rest. Words never cover a face. Arrows end ON the thing they show.
4. `python3 sheet.py A.jpg B.jpg C.jpg`, look at `covers.jpg` once. At the small size: can I read it, do I see one subject, do I want to know more? If not, redo that one once.
5. Save as the video's name with `.jpg`, 1080x1920 (films: 1280x720 under 2 MB, and a tall one).
Paper Age History faces: `paper/scenes.js` and `wife.js` show how (run in the film's engine folder: `node shots.js thumb`, then `node wife.js`), then `Fp`.

## More pieces and finished examples (2027-01-02)
`cov.more.hpp` has pieces 30 to 53 (cut as 130 to 153): tiger seth, groom, guard bear, squirrel, rhino, chef hippo, laddoo, buffalo, pocket watch, little girl bear, shocked boy, bearded father, gullak, curly boy, father with bag, crying daughter, fluffy monster calm and laughing, feather, wrinkled fingers, tyre, shocked girl, gut pipe, plain shadow shape. `batch1.py` = eleven finished covers (needs pieces 109 and 115 too); copy from it. Use `fig()` for people, so that no flat cut shows. Never give the ending away (a thief is a shadow without his hat). Every item in `youtube-pending.json` needs its `thumbnail` link, or YouTube gets no cover.
