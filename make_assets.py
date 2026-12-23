import os
"""Draw the theme's images. Values are measured from the original mockup (test/reference.png): even white grain
(sd ~2.5) with 0.6% dark grains, and a teal that runs from green-gold at the top left to blue at the bottom right."""
import struct, zlib, pathlib
import numpy as np
OUT = pathlib.Path(__file__).parent / "style/contents/images"
def png(name, a):
    h, w, c = a.shape
    raw = b"".join(b"\0" + a[y].tobytes() for y in range(h))
    ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    (OUT / name).write_bytes(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6 if c == 4 else 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 9)) + ch(b"IEND", b""))
def u8(a): return np.clip(a, 0, 255).round().astype(np.uint8)
def c(x, a=255): return tuple(int(x[i:i+2], 16) for i in (0, 2, 4)) + (a,)
def ramp(t, stops):
    p = [s[0] for s in stops]
    return np.stack([np.interp(t, p, [s[1][i] for s in stops]) for i in range(4)], -1)
def vgrad(name, stops, h=64, w=8):
    png(name, u8(np.repeat(ramp((np.arange(h) + .5) / h, stops)[:, None], w, 1)))
def teal(name, lift=0, n=64):
    y, x = np.mgrid[0:n, 0:n] / (n - 1)
    # Bright only at the top edge: white letters lie on the middle and need 4.5:1 there (the mockup's own teal gives 2.6:1).
    a = ramp(y + .24 * x, [(0, (122, 180, 142, 255)), (.12, (78, 152, 140, 255)), (.26, (42, 124, 128, 255)), (.45, (36, 118, 128, 255)),
                           (.75, (36, 114, 127, 255)), (1.0, (36, 102, 124, 255)), (1.24, (36, 88, 118, 255))])
    a[..., :3] += lift
    png(name, u8(a))
SPECKS = float(os.environ.get("SG_SPECKS", .35))   # how much of the sparse dark grains: 1 = as the mockup, 0 = only the fine even grain. 1 looked like dust on big empty panels
def flecks(h, w, seed=11):
    """Signed grain: fine even speckle plus sparse dark grains, some with a light side."""
    r = np.random.default_rng(seed)
    n = r.normal(size=(h, w)) * 2.1
    ys, xs = np.nonzero(r.random((h, w)) < .0052)
    much = (r.gamma(2.2, 6.0, len(ys)) + 4) * SPECKS
    np.add.at(n, (ys, xs), -much); np.add.at(n, ((ys + 1) % h, xs), -much * .25)
    ys, xs = np.nonzero(r.random((h, w)) < .0022); np.add.at(n, (ys, xs), 8 * SPECKS)
    return n
def tile(name, size=512):
    n = flecks(size, size); a = np.zeros((size, size, 4))
    a[..., :3] = np.where(n[..., None] < 0, (104, 78, 44), (255, 255, 255))
    a[..., 3] = np.where(n < 0, -n / 145, n / 19) * 255          # alpha that shifts the sheet by about n levels
    png(name, u8(a))
def sheet(name, w=960, h=720):
    t = np.linspace(0, 1, h)[:, None, None]
    png(name, u8(np.array([246, 239, 227]) * (1 - t) + np.array([238, 225, 209]) * t + flecks(h, w)[..., None]))
def ripples(name, size=1024, seed=5):
    """Faint light lines, like sun through shallow water: ridges where smooth noise crosses zero. Tiles seamlessly."""
    r = np.random.default_rng(seed); f = np.fft.fftfreq(size) * size
    k2 = f[:, None]**2 + f[None]**2
    def smooth(scale):
        n = np.fft.ifft2(np.fft.fft2(r.normal(size=(size, size))) * np.exp(-k2 / (2 * scale**2))).real
        return n / n.std()
    a = np.zeros((size, size))
    for scale, gain in ((3.2, 1.0), (5.0, .7)):
        n = smooth(scale); gy, gx = np.gradient(n); d = np.abs(n) / np.maximum(np.hypot(gx, gy), 1e-6)   # distance to the line in px
        a += gain * (np.exp(-(d / 1.0)**2) * 11 + np.exp(-(d / 6)**2) * 5) * np.clip(smooth(4) * .5 + .6, .1, 1)
    o = np.full((size, size, 4), 255.); o[..., 3] = np.clip(a, 0, 44); png(name, u8(o))
def well(name, w=320, h=128):
    """For QML only (classic apps draw it in code): shade falling in from the top and left."""
    y, x = np.mgrid[0:h, 0:w]; a = np.zeros((h, w, 4)); a[..., :3] = (96, 72, 40)
    a[..., 3] = 8 + 46 * np.exp(-y / 7.5) + 26 * np.exp(-x / 4.5) + 10 * np.exp(-(w - 1 - x) / 3.5)
    png(name, u8(a))
def progress(name, w=256):
    """Neighbouring accents from cold to warm, so more reads as warmer."""
    a = ramp((np.arange(w) + .5) / w, [(0, (62, 134, 166, 255)), (.4, (68, 174, 182, 255)), (.75, (104, 184, 164, 255)), (1, (158, 200, 142, 255))])[None].repeat(24, 0)
    a[:8, :, :3] += 14; png(name, u8(a))
if __name__ == "__main__":
    ripples("ripples.png"); well("well.png"); progress("progress.png")
    tile("flecks.png"); sheet("sand.png")
    vgrad("cream.png",       [(0, (254, 252, 248, 255)), (.35, (251, 247, 239, 255)), (.7, (248, 242, 231, 255)), (1, (245, 238, 226, 255))])
    vgrad("pearl.png",       [(0, (255, 255, 252, 255)), (.5, (250, 246, 238, 255)), (1, (232, 224, 208, 255))])
    vgrad("cream-hover.png", [(0, c("ffffff")), (.5, c("fffcf7")), (1, c("f8f2e8"))])
    vgrad("cream-press.png", [(0, c("e6dbc9")), (.3, c("ede4d6")), (1, c("f3ecdf"))])
    teal("teal.png"); teal("teal-hover.png", 6); teal("teal-press.png", -14)
    vgrad("field.png", [(0, c("ddd0ba")), (.16, c("efe6d8")), (.4, c("fbf8f1")), (1, c("fdfbf6"))])
    vgrad("groove.png", [(0, c("cfc0a8")), (.3, c("e0d5c3")), (1, c("f1e9dc"))])
