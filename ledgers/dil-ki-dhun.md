# Dil Ki Dhun song ledger (newest first)
BUILD RULES (read every run): (1) song_vo.wav is 24 kHz and assemble.mix() reads it as 48 kHz, so it MUST be resampled (ffmpeg -ar 48000) before mix(); build_round.py / build_kinare.py / build_lori.py now do this. Without it the voice plays at DOUBLE speed and drifts out of sync with the captions (this happened to every song before 2026-12-22 remake). (2) Before the full render, make a 4-second test clip (first lyric line, voice + music + captions) and check numerically that the voice in tmp/vo.wav is voiced between each sents t0..t1 of song_vo.json; only then build the rest.
Voice formats (rotate, never the same twice in a row): duet (nazm_duet_clean.py) | solo female (nazm_solo_clean.py, hf_beta) | solo male (nazm_solo_clean.py, hm_omega/hm_psi). History: every song up to 2026-12-22 10:40 was a duet; 2026-12-22 remake "Neend Aa Ja" = solo female lori (hf_beta, A minor).
Each run adds its song here so titles, hooks and story worlds don't repeat.

| Date | Title | Mood | Key / BPM | World | Hook |
| --- | --- | --- | --- | --- | --- |
| 2026-12-23 (10:40 duet) | Ek Kitaab, Do Naam (ایک کتاب، دو نام) | Sweet romantic duet nazm | A minor / 71 | Rainy old bookshop, two strangers in yellow and red raincoats, names on first and last page | "Ek kitaab, do naam" | Voice: duet dkd6_m = hm_omega .6 + am_puck .4, dkd6_f = hf_beta .6 + bf_isabella .4 |
| 2026-12-23 (10:40 solo male) | Mitti Ki Khushboo (مٹی کی خوشبو) | Sufi-style homecoming, solo male recitation | D minor / 63 | Dusk bus stop, well, neem tree, mud house; father returns to his small daughter | "Mitti ki khushboo, ghar bula raha hai" | Voice: solo male dkd5_m = hm_omega .6 + am_fenrir .4 |
| 2026-12-23 (10:40 solo female) | Nani Ki Chaandni (نانی کی چاندنی) | Soft lori, solo female | A minor / 75 | Night rooftop charpai, Nani and granddaughter, moon, fairies, cat | "Chaand ki godh, Nani ki baat" | Voice: solo female dkd4_f = hf_beta .6 + af_bella .4 |
| 2026-12-22 (20:00 solo female) | Maa Ki Rasoi (ماں کی رسوئی) | Warm nostalgic solo female nazm | D minor / 66 | Dawn kitchen, chulha, mother and daughter returning from the city | "Maa ki roti, maa ki dua" | Voice: solo female dkd1_f = hf_alpha .6 + af_heart .4 |
| 2026-12-22 (20:00 solo male) | Raah Dekhta Hai Diya (راہ دیکھتا ہے دیا) | Sufi longing solo male nazm | A minor / 64 | Lighthouse keeper waiting for his son's boat | "Diya jale, tu aa ja" | Voice: solo male dkd2_m = hm_omega .6 + am_onyx .4 |
| 2026-12-22 (20:00 duet) | Ek Cycle, Do Dost (ایک سائیکل، دو دوست) | Happy friendship duet nazm | D minor / 72 | Two kids on a bicycle through mustard fields to school | "Ek cycle, do dost" | Voice: duet dkd3_m = hm_psi .6 + bm_george .4, dkd3_f = hf_beta .6 + af_aoede .4 |
| 2026-12-22 (15:40) | Sardi Ki Chai (سردی کی چائے) | Warm happy duet nazm | A minor / 77 | Winter dawn rooftop, kettle, one cup, shared shawl, sparrows, sunrise | "Chai garam, dil naram" | Voice: duet hm_psi + hf_alpha, A minor |
| 2026-12-22 (solo male) | Tera Darwaza (تیرا دروازہ) | Sufi-style friendship/longing, solo male recitation | D minor / 73 | Night road to an old friend's mud-house door, lantern, dawn chai | "Tera darwaza, mera ghar" | Voice: solo male hm_omega, D minor |
| 2026-12-22 (remake) | Neend Aa Ja (نیند آ جا) | Lullaby, solo female | A minor / 77 | Night courtyard, mother, baby, diya, moon | "Neend aa ja, neend aa ja" |
| 2026-12-22 (10:40) | Do Kinare (ایک کشتی، دو کنارے) | Hopeful romantic duet nazm | D minor / 75 | Misty river dawn, one boat, two shores | "Ek kashti, do kinare" |
| 2026-12-21 (20:40) | Ek Chhatri, Do Dil (ایک چھتری، دو دل) | Sweet romantic duet nazm | D minor / 70 | Rainy bazaar at dusk, one umbrella shared | "Ek chhatri, do dil" |
| 2026-12-21 (17:30 manual) | Patang Ki Dor (پتنگ کی ڈور) | Sweet/bittersweet duet nazm | A minor / 80 | Rooftop kite-flying at dusk, cut kite returns | "Dor haath mein, dil aasmaan mein" |
| 2026-12-21 (extra) | Neem Ka Jhoola (نیم کا جھولا) | Sad/nostalgic | D minor / 88 | Village neem tree swing at dusk | "Jhoola khaali, dil bhaari" |
| 2026-12-21 (15:40) | Lehron Ka Khat (لہروں کا خط) | Sad-sweet recited nazm | A minor / 84 | Beach at dusk, name written in sand | "Lehron ka khat, lehron ka khat" |
| 2026-12-21 | Choodiyon Ki Khanak (چوڑیوں کی کھنک) | Happy/romantic | D major / 90 | Chaand raat bangle bazaar | "Choodi khanki, dil dhadka" |
| 2026-12-20 | Aakhri Train (آخری ٹرین) | Sad | D minor / 84 | Night railway platform | "Aakhri train, aakhri shaam" |
