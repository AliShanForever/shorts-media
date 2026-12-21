#!/usr/bin/env python3
"""Recited nazm VO (Kokoro hm_psi, slow, lowered pitch, soft echo, one half-line per bar). usage: song_vo.py lyrics.json outdir
lyrics.json: {"bpm":84,"intro_bars":1,"outro_bars":1,"lines":[{"hi":"devanagari","ro":"roman","ur":"urdu","sec":"v"}]}
out: song_vo.wav, song_vo.json (bar, intro, total, words, sents)"""
import sys, json, subprocess, numpy as np, soundfile as sf, os
from kokoro_onnx import Kokoro
J = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
kd = os.path.expanduser('~/.cache/story-shorts'); k = Kokoro(f'{kd}/kokoro.onnx', f'{kd}/voices.bin')
BPM = J['bpm']; BAR = 4 * 60 / BPM; INTRO = J.get('intro_bars', 1) * BAR; L = J['lines']; SR = 24000
total = INTRO + len(L) * BAR + J.get('outro_bars', 1) * BAR
y = np.zeros(int(total * SR) + SR, np.float32); words = []; sents = []
for i, l in enumerate(L):
    a, sr = k.create(l['hi'], voice='hm_psi', speed=0.82, lang='hi'); sf.write(f'{out}/_s.wav', a, sr)
    d0 = len(a) / sr; tempo = max(1.0, d0 / (BAR * .88))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{out}/_s.wav', '-af', f'asetrate={int(SR*.93)},aresample={SR},atempo={tempo/.93:.4f},lowpass=f=6500', f'{out}/_s2.wav'], check=True)
    a, _ = sf.read(f'{out}/_s2.wav'); a = a.astype(np.float32); env = np.abs(a) > .01; i0 = np.argmax(env); i1 = len(a) - np.argmax(env[::-1]); a = a[max(0, i0 - 240):i1 + 600]
    t0 = INTRO + i * BAR + .12; d = len(a) / SR; y[int(t0 * SR):int(t0 * SR) + len(a)] += a
    toks = l['ro'].replace('...', ' ').split(); w = np.array([len(x.strip('.,')) + 1.5 for x in toks]); w /= w.sum(); c = t0
    for tok, f in zip(toks, w): words.append(dict(w=tok, t0=round(c, 3), t1=round(c + f * d, 3))); c += f * d
    sents.append(dict(i=i, sec=l.get('sec', ''), roman=l['ro'], urdu=l['ur'], t0=round(t0, 3), t1=round(t0 + d, 3)))
y = y / np.abs(y).max() * .85; sf.write(f'{out}/song_vo_dry.wav', y, SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{out}/song_vo_dry.wav', '-af', 'aecho=0.8:0.6:70|140|260:0.28|0.18|0.1', f'{out}/song_vo.wav'], check=True)
json.dump(dict(bpm=BPM, bar=BAR, intro=INTRO, total=round(total, 3), words=words, sents=sents), open(f'{out}/song_vo.json', 'w'), ensure_ascii=False)
print(round(total, 2)); [print(s['t0'], s['t1'], s['roman']) for s in sents]
