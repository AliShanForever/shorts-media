"""Compact script -> tools/vo.py spec. usage: mkspec.py script.json spec.json
script: {"lang":"hi","gap":.45,"last_gap":1.0,"voices":{"N":["voicename",speed]},"lines":[["N","tts text","caption"]]}  (optional 4th item: gap)"""
import json, sys
s = json.load(open(sys.argv[1])); L = []
for i, l in enumerate(s["lines"]):
    v, sp = s["voices"][l[0]]
    g = l[3] if len(l) > 3 else (s.get("last_gap", 1.0) if i == len(s["lines"]) - 2 else s.get("gap", .45))
    L.append(dict(who=l[0], v=v, sp=sp, pitch=1.0, tempo=1.0, lang=s.get("lang", "en-us"), tts=l[1], cap=l[2], gap=g))
json.dump(dict(lead=.3, tail=s.get("tail", .7), lines=L), open(sys.argv[2], "w"), ensure_ascii=False)
