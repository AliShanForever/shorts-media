"""Old-cartoon finish pass. Input/output uint8 RGB numpy arrays."""
import numpy as np, cv2, subprocess, os, tempfile

def rsvg(svg_text, w=None, h=None, out=None):
    fd, sp = tempfile.mkstemp(suffix=".svg"); os.close(fd)
    open(sp, "w").write(svg_text)
    op = out or sp.replace(".svg", ".png")
    cmd = ["rsvg-convert", sp, "-o", op]
    if w: cmd += ["-w", str(w)]
    if h: cmd += ["-h", str(h)]
    subprocess.run(cmd, check=True)
    os.remove(sp)
    if out:
        return out
    img = cv2.imread(op, cv2.IMREAD_UNCHANGED); os.remove(op)
    return img  # BGRA or BGR

_mottle_cache = {}
def _mottle(h, w, t, seed=7):
    key = (h, w)
    if key not in _mottle_cache:
        rng = np.random.default_rng(seed)
        a = rng.normal(0, 1, (h // 24 + 2, w // 24 + 2)).astype(np.float32)
        b = rng.normal(0, 1, (h // 24 + 2, w // 24 + 2)).astype(np.float32)
        _mottle_cache[key] = (a, b)
    a, b = _mottle_cache[key]
    m = a * np.cos(t * 0.6) + b * np.sin(t * 0.6)
    m = cv2.resize(m, (w, h), interpolation=cv2.INTER_CUBIC)
    m = cv2.GaussianBlur(m, (0, 0), 18)
    return m

_vig = {}
def finish(bgr, t=0.0, frame=0, strength=1.0):
    """bgr uint8 -> bgr uint8"""
    h, w = bgr.shape[:2]
    img = bgr.astype(np.float32)
    # 1) soften ink ~1px
    img = cv2.GaussianBlur(img, (0, 0), 0.75)
    # 2) unsharp radius 5, 60% -> faint pale rim on strokes
    bl = cv2.GaussianBlur(img, (0, 0), 5 / 2.0)
    img = img + 0.6 * (img - bl)
    # 3) slow slight mottling on fills
    m = _mottle(h, w, t)
    img = img * (1 + 0.025 * m[..., None])
    img = np.clip(img, 0, 255)
    # 4) chroma: blur colour channels more than brightness, shift 2px off register
    ycc = cv2.cvtColor(img.astype(np.uint8), cv2.COLOR_BGR2YCrCb).astype(np.float32)
    cr = cv2.GaussianBlur(ycc[..., 1], (0, 0), 2.2)
    cb = cv2.GaussianBlur(ycc[..., 2], (0, 0), 2.2)
    M1 = np.float32([[1, 0, 2], [0, 1, 0]]); M2 = np.float32([[1, 0, -1], [0, 1, 1]])
    cr = cv2.warpAffine(cr, M1, (w, h), borderMode=cv2.BORDER_REFLECT)
    cb = cv2.warpAffine(cb, M2, (w, h), borderMode=cv2.BORDER_REFLECT)
    ycc[..., 1], ycc[..., 2] = cr, cb
    img = cv2.cvtColor(np.clip(ycc, 0, 255).astype(np.uint8), cv2.COLOR_YCrCb2BGR).astype(np.float32)
    # 5) gentle bloom (quarter size)
    sm = cv2.resize(img, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    br = np.clip(sm - 170, 0, 255)
    br = cv2.GaussianBlur(br, (0, 0), 6)
    br = cv2.resize(br, (w, h), interpolation=cv2.INTER_LINEAR)
    img = img + 0.35 * br
    # 6) warm tone + lift blacks to deep brown
    img = img * np.array([0.95, 0.99, 1.03], np.float32)  # BGR: less blue, more red
    lift = np.array([10, 16, 26], np.float32)  # deep brown floor (BGR)
    img = lift + img * (1 - lift / 255.0)
    # 7) light vignette
    if (h, w) not in _vig:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
        _vig[(h, w)] = (1 - 0.22 * np.clip(r - 0.55, 0, 1) ** 1.6)[..., None]
    img = img * _vig[(h, w)]
    # 8) fine grain in brightness only
    rng = np.random.default_rng(frame)
    gr = rng.normal(0, 4.0, (h, w)).astype(np.float32)
    img = img + gr[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)
