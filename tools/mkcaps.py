"""words json -> caption events. group 1-3 words, break at punctuation. gold words (set) coloured gold. usage in python: import mkcaps"""
import re
def groups(words, gold=(), maxw=3, maxgap=.35):
    ev = []; cur = []
    def flush():
        if not cur: return
        txt = ' '.join(((r'{\c&H37C8FF&}' + w['w'] + r'{\c&HFFFFFF&}') if re.sub(r'\W', '', w['w']).lower() in gold else w['w']) for w in cur)
        ev.append(dict(t0=cur[0]['t0'], t1=cur[-1]['t1'], text=txt, style='main'))
    for w in words:
        if cur and (len(cur) >= maxw or w['t0'] - cur[-1]['t1'] > maxgap): flush(); cur.clear()
        cur.append(w)
        if re.search(r'[.,!?;]$', w['w']): flush(); cur.clear()
    flush()
    for i in range(len(ev) - 1): ev[i]['t1'] = max(ev[i]['t1'], min(ev[i + 1]['t0'], ev[i]['t1'] + .12))
    return ev
