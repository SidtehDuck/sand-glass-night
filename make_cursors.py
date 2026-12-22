"""Cursors: Bibata Modern Ice (GPL-3.0, github.com/ful1e5/Bibata_Cursor) in the colours of the theme: a pearl with a deep water rim.
python3 make_cursors.py [SOURCE] -> data/icons/SandGlass-cursors. Without Bibata installed the finished set in data/ stays as it is."""
import os, pathlib, shutil, struct, sys
import numpy as np
SOURCE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/usr/share/icons/Bibata-Modern-Ice")
OUT = pathlib.Path(__file__).parent / "data/icons/SandGlass-cursors"; SIZES = {24, 32, 40, 48, 64, 72, 96}
DARK, TOP, LOW = np.array([13, 47, 52.]), np.array([255, 254, 250.]), np.array([176, 214, 208.])
def paint(px):
    """Black becomes deep water, white becomes a pearl that is lit from above, real colours (the busy ring, the red of `forbidden`) are kept."""
    b, g, r, a = (px[..., i].astype(float) for i in range(4)); alpha = np.maximum(a, 1)
    rgb = np.stack([r, g, b], -1) * 255 / alpha[..., None]; rgb = np.minimum(rgb, 255)
    light = rgb.mean(-1) / 255; colour = np.clip((rgb.max(-1) - rgb.min(-1) - 24) / 60, 0, 1)[..., None]
    rows = np.where((a > 200).any(1))[0]; h = px.shape[0]
    top, low = (rows[0], rows[-1]) if len(rows) else (0, h - 1)
    t = np.clip((np.arange(h) - top) / max(1, low - top), 0, 1)[:, None, None] ** 1.3
    pearl = TOP * (1 - t) + LOW * t
    new = DARK * (1 - light[..., None]) + pearl * light[..., None]
    new = (new * (1 - colour) + rgb * colour) * alpha[..., None] / 255
    out = np.empty_like(px); out[..., 0], out[..., 1], out[..., 2] = (np.rint(np.minimum(new[..., i], a)) for i in (2, 1, 0)); out[..., 3] = px[..., 3]
    return out
def convert(data):
    magic, header, version, count = struct.unpack_from("<4sIII", data); assert magic == b"Xcur"
    images = []
    for i in range(count):
        kind, size, at = struct.unpack_from("<III", data, header + 12 * i)
        if kind != 0xfffd0002 or size not in SIZES: continue
        w, h, hx, hy, delay = struct.unpack_from("<IIIII", data, at + 16)
        images.append((size, w, h, hx, hy, delay, paint(np.frombuffer(data, np.uint8, w * h * 4, at + 36).reshape(h, w, 4)).tobytes()))
    head = struct.pack("<4sIII", b"Xcur", 16, 0x10000, len(images)); at = 16 + 12 * len(images); toc = body = b""
    chunks = []
    for size, w, h, hx, hy, delay, px in images:
        toc += struct.pack("<III", 0xfffd0002, size, at); chunk = struct.pack("<IIIIIIIII", 36, 0xfffd0002, size, 1, w, h, hx, hy, delay) + px; chunks.append(chunk); at += len(chunk)
    return head + toc + b"".join(chunks)
if not SOURCE.is_dir(): sys.exit(f"{SOURCE} is not there, keeping data/icons/SandGlass-cursors")
shutil.rmtree(OUT, ignore_errors=True); (OUT / "cursors").mkdir(parents=True)
for f in sorted((SOURCE / "cursors").iterdir()):
    to = OUT / "cursors" / f.name
    if f.is_symlink(): to.symlink_to(os.readlink(f))
    else: to.write_bytes(convert(f.read_bytes()))
(OUT / "index.theme").write_text("[Icon Theme]\nName=Sand Glass\nComment=Pearl cursors, recoloured from Bibata Modern Ice (GPL-3.0)\nInherits=breeze_cursors\n")
