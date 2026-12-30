"""Hand-inked cel kit: every line is a filled variable-width polygon (no SVG stroke)."""
import numpy as np, hashlib, math

INK = "#170b08"
FINE = "#4d140a"

# ---- locked palette: "The Man Who Received Tomorrow's Newspaper" ----
PAL = {
    # cobalt (the blue)
    "cob": "#2c4c9e", "cob_d": "#1d3170", "cob_l": "#5b77c2",
    # salmon skin (whole cast)
    "skin": "#ee8467", "skin_d": "#c45a46", "skin_l": "#f9b495",
    # cream (the pale)
    "cream": "#f3e2bb", "cream_d": "#b7accb", "cream_l": "#fff3d6",
    # accents
    "gold": "#e3a530", "gold_d": "#a8701f", "gold_l": "#f7d36a",
    "ox": "#a5302a", "ox_d": "#6a1c1a", "ox_l": "#cf5a40",
    # derived
    "lilac": "#d9cfe6",       # eye whites / shock discs
    "mouth": "#3b0f0c",       # mouth interior
    "tongue": "#c9504a",
    "sky": "#bccbe6", "sky_l": "#d9e2f1",
}

def seed_of(name):
    return int(hashlib.md5(name.encode()).hexdigest()[:8], 16)

class R:
    """Reseeded random source; create one per body part so it redraws identically."""
    def __init__(self, name):
        self.r = np.random.default_rng(seed_of(name))
    def u(self, a=0.0, b=1.0, n=None):
        return self.r.uniform(a, b, n)
    def n(self, s=1.0, n=None):
        return self.r.normal(0, s, n)
    def noise(self, k=4, base=1.0):
        """returns f(x) smooth 1-D noise in ~[-1,1], x in arbitrary units"""
        fr = base * (1.0 + np.arange(k) * 0.93 + self.r.uniform(0, 0.5, k))
        ph = self.r.uniform(0, 2 * np.pi, k)
        am = 1.0 / (1 + np.arange(k))
        am = am / am.sum()
        def f(x):
            x = np.asarray(x, float)
            return sum(a * np.sin(2 * np.pi * q * x + p) for a, q, p in zip(am, fr, ph))
        return f

def catmull(pts, closed=False, step=2.5):
    P = np.asarray(pts, float)
    if len(P) < 2:
        return P
    if closed:
        P = np.vstack([P[-1], P, P[0], P[1]])
    else:
        P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        d = np.linalg.norm(p2 - p1)
        n = max(2, int(d / step))
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        t2, t3 = t * t, t * t * t
        seg = 0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3)
        out.append(seg)
    if not closed:
        out.append(P[-2][None])
    return np.vstack(out)

def _d(poly):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in poly) + " Z"

def _normals(C):
    T = np.gradient(C, axis=0)
    T /= (np.linalg.norm(T, axis=1, keepdims=True) + 1e-9)
    return np.stack([-T[:, 1], T[:, 0]], 1)

def stroke_poly(pts, w=4.0, ti=0.3, to=0.3, wob=0.7, pv=0.35, seed="s", endw=0.06, closed=False, widths=None):
    rr = R(seed)
    C = catmull(pts, closed=False, step=2.0)
    if len(C) < 3:
        return None
    seg = np.linalg.norm(np.diff(C, axis=0), axis=1)
    L = np.concatenate([[0], np.cumsum(seg)])
    tot = max(L[-1], 1e-6)
    t = L / tot
    N = _normals(C)
    nz = rr.noise(4, 1.0)
    C = C + N * (wob * nz(L / 90.0))[:, None]
    pz = rr.noise(3, 1.0)
    pres = 1 + pv * pz(L / 140.0)
    a = np.clip(t / max(ti, 1e-3), 0, 1) ** 0.75 if ti > 0 else np.ones_like(t)
    b = np.clip((1 - t) / max(to, 1e-3), 0, 1) ** 0.75 if to > 0 else np.ones_like(t)
    tap = endw + (1 - endw) * a * b
    if widths is not None:
        wv = np.interp(t, np.linspace(0, 1, len(widths)), widths)
    else:
        wv = w
    W = wv * pres * tap
    # very short strokes: shrink
    W = W * min(1.0, 0.35 + tot / 40.0)
    left = C + N * (W / 2)[:, None]
    right = C - N * (W / 2)[:, None]
    return np.vstack([left, right[::-1]])

def ink(pts, w=4.0, col=INK, op=1.0, **kw):
    P = stroke_poly(pts, w=w, **kw)
    if P is None:
        return ""
    o = f' fill-opacity="{op:.2f}"' if op < 1 else ""
    return f'<path d="{_d(P)}" fill="{col}"{o}/>'

def fine(pts, w=1.7, op=0.72, col=FINE, **kw):
    return ink(pts, w=w, col=col, op=op, **kw)

def fill_pts(pts, jit=0.8, seed="f", closed=True, step=3.0):
    rr = R(seed + "fill")
    P = np.asarray(pts, float) + rr.n(jit, (len(pts), 2))
    return catmull(P, closed=closed, step=step)

def fill(pts, col, jit=0.8, seed="f", op=1.0, extra="", smooth=True):
    C = fill_pts(pts, jit, seed) if smooth else np.asarray(pts, float)
    o = f' fill-opacity="{op:.2f}"' if op < 1 else ""
    return f'<path d="{_d(C)}" fill="{col}"{o}{extra}/>'

def outline(pts, w=4.0, seed="o", parts=2, overlap=0.04, col=INK, **kw):
    """ink around a closed shape, broken into overlapping strokes (hand feel)"""
    rr = R(seed + "ol")
    C = catmull(np.asarray(pts, float), closed=True, step=4.0)
    n = len(C)
    start = int(rr.u(0, n))
    C = np.roll(C, -start, axis=0)
    C = np.vstack([C, C[: int(n * overlap) + 2]])
    m = len(C)
    cuts = np.linspace(0, m, parts + 1).astype(int)
    out = []
    for i in range(parts):
        a = max(0, cuts[i] - int(n * overlap / 2))
        b = min(m, cuts[i + 1] + int(n * overlap / 2))
        seg = C[a:b]
        if len(seg) > 3:
            out.append(ink(seg[:: max(1, len(seg) // 60)], w=w, col=col, seed=f"{seed}-{i}", ti=0.12, to=0.12, **kw))
    return "".join(out)

def shape(pts, col, w=4.0, seed="sh", parts=2, jit=0.8, ink_col=INK):
    return fill(pts, col, jit, seed) + (outline(pts, w, seed, parts, col=ink_col) if w > 0 else "")

def blob(cx, cy, rx, ry, lump=0.06, n=14, seed="b", rot=0.0):
    rr = R(seed + "blob")
    a = np.linspace(0, 2 * np.pi, n, endpoint=False) + rr.u(0, 0.3)
    k = 1 + rr.n(lump, n)
    x, y = np.cos(a) * rx * k, np.sin(a) * ry * k
    c, s = math.cos(rot), math.sin(rot)
    return np.stack([cx + x * c - y * s, cy + x * s + y * c], 1)

def arc(cx, cy, rx, ry, a0, a1, n=12):
    a = np.radians(np.linspace(a0, a1, n))
    return np.stack([cx + rx * np.cos(a), cy + ry * np.sin(a)], 1)

# ---------------- textures ----------------
def ticks(region_pts, density, length=6, w=1.8, ang=None, col=INK, op=1.0, seed="tk", angj=0.5):
    """short tick marks scattered inside polygon"""
    rr = R(seed + "ticks")
    P = np.asarray(region_pts, float)
    x0, y0 = P.min(0); x1, y1 = P.max(0)
    area = (x1 - x0) * (y1 - y0)
    n = int(area * density / 1000.0)
    out = []
    from matplotlib.path import Path as MP
    mp = MP(P)
    pts = np.stack([rr.u(x0, x1, n), rr.u(y0, y1, n)], 1) if n > 0 else np.zeros((0, 2))
    if n:
        pts = pts[mp.contains_points(pts)]
    for i, (x, y) in enumerate(pts):
        a = (ang if ang is not None else rr.u(0, np.pi)) + rr.n(angj)
        l = length * rr.u(0.6, 1.3)
        dx, dy = math.cos(a) * l / 2, math.sin(a) * l / 2
        out.append(ink([(x - dx, y - dy), (x, y), (x + dx, y + dy)], w=w * rr.u(0.8, 1.2), col=col, op=op,
                       seed=f"{seed}{i}", ti=0.5, to=0.5, wob=0.2))
    return "".join(out)

def dots(region_pts, density, r=1.3, col=INK, op=1.0, seed="dt"):
    rr = R(seed + "dots")
    P = np.asarray(region_pts, float)
    x0, y0 = P.min(0); x1, y1 = P.max(0)
    n = int((x1 - x0) * (y1 - y0) * density / 1000.0)
    from matplotlib.path import Path as MP
    if n <= 0:
        return ""
    pts = np.stack([rr.u(x0, x1, n), rr.u(y0, y1, n)], 1)
    pts = pts[MP(P).contains_points(pts)]
    o = f' fill-opacity="{op:.2f}"' if op < 1 else ""
    return "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * rr.u(0.7, 1.3):.2f}" fill="{col}"{o}/>' for x, y in pts)

def dash_rows(x0, y0, x1, y1, row=9, dash=7, gap=5, w=1.8, col=INK, op=1.0, seed="dr", ang=0.0, clip=None):
    """rows of small dashes (knit/wool/fur); optional clip polygon"""
    rr = R(seed + "dash")
    out = []
    from matplotlib.path import Path as MP
    mp = MP(np.asarray(clip, float)) if clip is not None else None
    y = y0
    r_i = 0
    while y < y1:
        x = x0 + (r_i % 2) * (dash + gap) / 2 + rr.u(0, 3)
        while x < x1:
            cx, cy = x + dash / 2, y + rr.n(0.8)
            if mp is None or mp.contains_point((cx, cy)):
                a = ang + rr.n(0.15)
                dx, dy = math.cos(a) * dash / 2, math.sin(a) * dash / 2
                out.append(ink([(cx - dx, cy - dy), (cx, cy), (cx + dx, cy + dy)], w=w, col=col, op=op,
                               seed=f"{seed}{r_i}-{int(x)}", ti=0.5, to=0.5, wob=0.2))
            x += dash + gap + rr.u(-1, 1.5)
        y += row
        r_i += 1
    return "".join(out)

def crack(x, y, length, ang, w=2.2, seed="ck", depth=2, col=INK):
    rr = R(seed + "crack")
    out = []
    pts = [(x, y)]
    a = ang
    seglen = length / 5
    for i in range(5):
        a += rr.n(0.35)
        x += math.cos(a) * seglen; y += math.sin(a) * seglen
        pts.append((x, y))
        if depth > 0 and rr.u() < 0.35:
            out.append(crack(x, y, length * 0.45, a + rr.choice([-0.8, 0.8]) if hasattr(rr, 'choice') else a + 0.8 * (1 if rr.u() > .5 else -1),
                             w * 0.7, seed + f"b{i}", depth - 1, col))
    out.insert(0, ink(pts, w=w, col=col, seed=seed + "m", ti=0.15, to=0.6, wob=0.4))
    return "".join(out)

def sparkle(x, y, s=18, col="#fff7e0", seed="sp"):
    """4-point glint"""
    p = [(x, y - s), (x + s * 0.16, y - s * 0.16), (x + s, y), (x + s * 0.16, y + s * 0.16),
         (x, y + s), (x - s * 0.16, y + s * 0.16), (x - s, y), (x - s * 0.16, y - s * 0.16)]
    return f'<path d="{_d(p)}" fill="{col}"/>'

_CLIPN = [0]
def clip(cid, pts, body, jit=0.8, seed="cl"):
    _CLIPN[0] += 1
    cid = f"{cid}_{_CLIPN[0]}"
    C = fill_pts(pts, jit, seed)
    return f'<clipPath id="{cid}"><path d="{_d(C)}"/></clipPath><g clip-path="url(#{cid})">{body}</g>'

def halfplane(p0, p1, side_pt, big=4000):
    """polygon covering the side of line p0->p1 that contains side_pt"""
    p0, p1, s = map(lambda v: np.asarray(v, float), (p0, p1, side_pt))
    d = (p1 - p0) / np.linalg.norm(p1 - p0)
    n = np.array([-d[1], d[0]])
    if np.dot(s - p0, n) < 0:
        n = -n
    A, B = p0 - d * big, p0 + d * big
    return [tuple(A), tuple(B), tuple(B + n * big), tuple(A + n * big)]

def g(body, tx=0, ty=0, s=1.0, rot=0.0, flip=False):
    sx = -s if flip else s
    return f'<g transform="translate({tx:.1f},{ty:.1f}) rotate({rot:.2f}) scale({sx:.3f},{s:.3f})">{body}</g>'

def svg(w, h, body, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}{body}</svg>'
