#!/usr/bin/env python3
"""Kokoro narration. usage: vo.py spec.json outdir   (run from a dir that has kokoro.onnx + voices.bin, or set KOKORO_DIR)
spec: {"lead":0.3,"tail":0.8,"lines":[{"who":"N","v":"bm_daniel","sp":1.0,"pitch":1.0,"tempo":1.0,"lang":"en-us","tts":"text","cap":"caption text","gap":0.3}]}
out: vo.wav, vo.json {words:[{w,t0,t1,who}], sents:[{who,cap,t0,t1}], total}"""
import sys, json, os, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
kd = os.environ.get('KOKORO_DIR', os.path.expanduser('~/.cache/story-shorts'))
k = Kokoro(f'{kd}/kokoro.onnx', f'{kd}/voices.bin'); SR = 24000
t = spec.get('lead', .3); chunks = [np.zeros(int(SR * t), np.float32)]; words = []; sents = []
for i, L in enumerate(spec['lines']):
    a, sr = k.create(L['tts'], voice=L['v'], speed=L.get('sp', 1.0), lang=L.get('lang', 'en-us'))
    sf.write(f'{out}/_a.wav', a, sr); p = L.get('pitch', 1.0); tp = L.get('tempo', 1.0)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{out}/_a.wav', '-af', f'asetrate={int(SR*p)},aresample={SR},atempo={tp/p:.4f}', f'{out}/_b.wav'], check=True)
    a, _ = sf.read(f'{out}/_b.wav'); a = a.astype(np.float32)
    env = np.abs(a) > .01; i0 = np.argmax(env); i1 = len(a) - np.argmax(env[::-1]); a = a[max(0, i0 - 240):min(len(a), i1 + 600)]
    d = len(a) / SR
    toks = L['cap'].replace('...', ' ').split(); w = np.array([len(x.strip('.,!?')) + 1.5 for x in toks]); w /= w.sum(); c = t + .02
    for tok, f in zip(toks, w):
        words.append(dict(w=tok, t0=round(c, 3), t1=round(c + f * (d - .04), 3), who=L.get('who', 'N'))); c += f * (d - .04)
    sents.append(dict(who=L.get('who', 'N'), cap=L['cap'], t0=round(t, 3), t1=round(t + d, 3)))
    g = L.get('gap', .3); chunks += [a, np.zeros(int(SR * g), np.float32)]; t += d + g
y = np.concatenate(chunks + [np.zeros(int(SR * spec.get('tail', .6)), np.float32)]); t += spec.get('tail', .6)
y = y / np.abs(y).max() * .89; sf.write(f'{out}/vo.wav', y, SR)
json.dump(dict(words=words, sents=sents, total=round(t, 3)), open(f'{out}/vo.json', 'w'), ensure_ascii=False)
print(round(t, 2)); [print(s['t0'], s['t1'], s['who'], s['cap'][:50]) for s in sents]
