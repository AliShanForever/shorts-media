"""Cut-out compositor: rasterise each part once (rsvg), then per frame place parts with one affine each."""
import sys, os, hashlib, math, json, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, cv2
from ink import svg as svgdoc, PAL
from finish import finish

FW, FH = 1080, 1920
CACHE = "/home/claude/cache"; os.makedirs(CACHE, exist_ok=True)
_mem = {}

def raster(key, fn, bbox, rs):
    """fn() -> svg body in local coords; bbox=(x0,y0,x1,y1) local; rs=pixels per local unit. returns (BGRA uint8, x0, y0, rs)"""
    rs = round(max(0.15, min(rs, 3.0)) * 20) / 20.0  # bucket
    k = (key, rs)
    if k in _mem:
        return _mem[k]
    h = hashlib.md5(f"{key}|{rs}|{bbox}".encode()).hexdigest()
    p = f"{CACHE}/{h}.png"
    x0, y0, x1, y1 = bbox
    if not os.path.exists(p):
        W, H = int((x1 - x0) * rs) + 2, int((y1 - y0) * rs) + 2
        body = f'<g transform="scale({rs}) translate({-x0},{-y0})">{fn()}</g>'
        sp = p + f".{os.getpid()}.svg"
        open(sp, "w").write(svgdoc(W, H, body))
        tmp = p + f".{os.getpid()}.tmp.png"
        subprocess.run(["rsvg-convert", sp, "-o", tmp], check=True)
        os.replace(tmp, p)
        os.remove(sp)
    img = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    if img.shape[2] == 3:
        img = np.dstack([img, np.full(img.shape[:2], 255, np.uint8)])
    r = (img, x0, y0, rs)
    if len(_mem) > 900:
        _mem.clear()
    _mem[k] = r
    return r

def mat(a, b):
    A = np.vstack([a, [0, 0, 1]]); B = np.vstack([b, [0, 0, 1]])
    return (A @ B)[:2]

def T(x, y): return np.array([[1, 0, x], [0, 1, y]], float)
def S(sx, sy=None): return np.array([[sx, 0, 0], [0, sx if sy is None else sy, 0]], float)
def Rd(deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0]], float)

def paste(dst, spr, M, alpha=1.0):
    img, x0, y0, rs = spr
    # sprite px -> local -> screen
    Mp = mat(M, mat(T(x0, y0), S(1 / rs)))
    h, w = img.shape[:2]
    pts = np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1]], float) @ Mp.T
    X0, Y0 = np.floor(pts.min(0)).astype(int); X1, Y1 = np.ceil(pts.max(0)).astype(int)
    X0, Y0 = max(X0, 0), max(Y0, 0); X1, Y1 = min(X1, dst.shape[1]), min(Y1, dst.shape[0])
    if X1 <= X0 or Y1 <= Y0:
        return
    Mr = Mp.copy(); Mr[0, 2] -= X0; Mr[1, 2] -= Y0
    out = cv2.warpAffine(img, Mr, (X1 - X0, Y1 - Y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = out[:, :, 3:4].astype(np.float32) * (alpha / 255.0)
    roi = dst[Y0:Y1, X0:X1].astype(np.float32)
    dst[Y0:Y1, X0:X1] = (out[:, :, :3].astype(np.float32) * a + roi * (1 - a)).astype(np.uint8)

def ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)

def spring(dt, f=2.6, d=7.0):
    """0 -> 1 with overshoot; dt<0 -> 0"""
    if dt <= 0: return 0.0
    return 1 - math.exp(-d * dt) * math.cos(2 * math.pi * f * dt)

def kick(dt, amp=1.0, f=3.0, d=8.0):
    """decaying wobble starting at dt=0 (for overshoot on a snap)"""
    if dt <= 0: return 0.0
    return amp * math.exp(-d * dt) * math.sin(2 * math.pi * f * dt)

class Frame:
    def __init__(self, shot, t, words, fi, set_layers=None):
        self.t, self.shot, self.words, self.fi = t, shot, words, fi
        self.T = shot["dur"]; self.u = t / self.T
        self.items = []      # (z, kind, data)
        self.camv = (540, 960, 1.0); self.blur = 0; self.blur_z = 34
        self.setname = None; self.scam = (540, 960, 1.0); self.setWH = None
    def cue(self, word, k=0):
        n = 0
        for w in self.words:
            if w["w"].lower().strip(".,:!?'\u2019").startswith(word.lower()):
                if n == k: return w["t0"]
                n += 1
        raise KeyError(word)
    def since(self, word, k=0):
        return self.t - self.cue(word, k)
    def cam(self, cx, cy, z):
        self.camv = (cx, cy, z)
    def put(self, key, fn, bbox, x, y, s=1.0, rot=0.0, z=35, world=True, flip=False, alpha=1.0, rs_extra=1.0, sx=1.0, sy=1.0, M_extra=None, parallax=1.0, rs_fixed=None):
        self.items.append((z, dict(key=key, fn=fn, bbox=bbox, x=x, y=y, s=s, rot=rot, world=world, flip=flip, alpha=alpha, rs_extra=rs_extra, sx=sx, sy=sy, M_extra=M_extra, parallax=parallax, rs_fixed=rs_fixed)))
    def draw(self, z, cb):
        """cb(dst) draws directly (cv2) at depth z"""
        self.items.append((z, dict(cb=cb)))

def cam_matrix(camv, setWH=None, p=1.0, base=None):
    cx, cy, z = camv
    if setWH:
        W, H = setWH
        cx = min(max(cx, FW / 2 / z), W - FW / 2 / z)
        cy = min(max(cy, FH / 2 / z), H - FH / 2 / z)
    if base is not None and p != 1.0:
        bx, by = base
        cx = bx + (cx - bx) * p; cy = by + (cy - by) * p
    return np.array([[z, 0, FW / 2 - cx * z], [0, z, FH / 2 - cy * z]], float), (cx, cy, z)

def compose(fr, setL=None, setWH=None, base=None, zmax=1.0):
    dst = np.full((FH, FW, 3), 200, np.uint8)
    camM, cv = cam_matrix(fr.camv, setWH)
    items = sorted(fr.items, key=lambda it: it[0])
    blurred = False
    for z, d in items:
        if fr.blur and not blurred and z >= fr.blur_z:
            small = cv2.resize(dst, (FW // 2, FH // 2), interpolation=cv2.INTER_AREA)
            small = cv2.GaussianBlur(small, (0, 0), fr.blur / 2)
            dst = cv2.resize(small, (FW, FH), interpolation=cv2.INTER_LINEAR)
            blurred = True
        if "cb" in d:
            d["cb"](dst, camM); continue
        if d["world"]:
            p = d.get("parallax", 1.0)
            M0 = camM if (p == 1.0 or base is None) else cam_matrix(fr.camv, setWH, p, base)[0]
            eff = getattr(fr, "zmax", cv[2]) * d["s"]
        else:
            sx_, sy_, sz_ = fr.scam
            M0 = np.array([[sz_, 0, FW / 2 - sx_ * sz_], [0, sz_, FH / 2 - sy_ * sz_]], float); eff = d["s"] * getattr(fr, "szmax", sz_)
        M = mat(M0, mat(T(d["x"], d["y"]), mat(Rd(d["rot"]), S(d["s"] * d["sx"] * (-1 if d["flip"] else 1), d["s"] * d["sy"]))))
        if d["M_extra"] is not None:
            M = mat(M, d["M_extra"])
        rs = d.get("rs_fixed") or eff * d["rs_extra"] * 1.12
        spr = raster(d["key"], d["fn"], d["bbox"], rs)
        paste(dst, spr, M, d["alpha"])
    if fr.blur and not blurred:
        dst = cv2.GaussianBlur(dst, (0, 0), fr.blur)
    return dst

# -------- whips --------
def motion_blur(img, dx, dy):
    n = max(3, int(math.hypot(dx, dy)))
    k = np.zeros((n, n), np.float32)
    c = n // 2
    cv2.line(k, (int(c - dx / 2), int(c - dy / 2)), (int(c + dx / 2), int(c + dy / 2)), 1.0, 1)
    k /= k.sum()
    return cv2.filter2D(img, -1, k)

def zoom_blur(img, amt):
    acc = img.astype(np.float32)
    n = 6
    for i in range(1, n):
        s = 1 + amt * i / n
        M = cv2.getRotationMatrix2D((FW / 2, FH / 2), 0, s)
        acc += cv2.warpAffine(img, M, (FW, FH), borderMode=cv2.BORDER_REFLECT)
    return (acc / n).astype(np.uint8)
