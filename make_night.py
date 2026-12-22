"""Build style-night/ from style/: same shapes, night colours. Never edit style-night by hand."""
import json, pathlib, re, shutil
import make_assets as m
HERE = pathlib.Path(__file__).parent; DAY, NIGHT = HERE / "style", HERE / "style-night"
shutil.rmtree(NIGHT, ignore_errors=True); shutil.copytree(DAY, NIGHT)
meta = json.loads((DAY / "metadata.json").read_text()); meta["name"] = "Sand Glass Night"; (NIGHT / "metadata.json").write_text(json.dumps(meta))

SOLID = {(243, 234, 220): (22, 33, 32), (252, 249, 243): (14, 23, 23), (253, 250, 244): (14, 23, 23), (247, 241, 230): (27, 41, 40)}
INK = {(62, 54, 44): (214, 229, 225), (22, 40, 38): (214, 232, 228)}
def turn(match):
    n = [float(x) for x in match[1].split(",")]; rgb, a = tuple(int(x) for x in n[:3]), n[3] if len(n) > 3 else 1
    if rgb in INK: rgb = INK[rgb]
    elif rgb in SOLID and a == 1: rgb = SOLID[rgb]
    elif rgb == (255, 255, 255): a *= .15                                  # light on a dark thing is dim
    elif rgb[0] > rgb[2] and rgb[0] < 230: rgb, a = (0, 0, 0), min(.62, a * 1.7)   # brown shade -> black
    return f"rgb({rgb[0]}, {rgb[1]}, {rgb[2]})" if a == 1 else f"rgba({rgb[0]}, {rgb[1]}, {rgb[2]}, {a:.2f})"
css = NIGHT / "contents/css/sand.css"
PER_NAME = {(150, 128, 94): (150, 205, 198)}                           # scrollbar handles stay visible
INK.update(PER_NAME)
css.write_text(re.sub(r"rgba?\(([^)]+)\)", turn, css.read_text())
    + "checkbox > indicator, radiobutton > indicator { border: 1px solid rgba(170, 215, 208, 0.42); }\n")
(NIGHT / "contents/images/glass.ini").write_text("""; Night: deep water around wet stone, lit by the wallpaper's aqua and a little of its gold.
glassTop=#8c12383b
glassMiddle=#960c272b
glassBottom=#a80a1f22
shine=#20bff5ee
edge=#46bfeee6
sheetTop=#1c2b2a
sheetBottom=#131f1f
sheetEdge=#38a8dcd4
shade=#0a000000
ink=#dcebe8
sheetInk=#d6e5e1
heading=#b4cfca
pill=#58bfeee6
pearl=#e2f3ef
pearlRim=#7da7a2
auroraA=#2a2fb4bd
auroraB=#16e8c87a
terminal=#a80a181b
wash=#43aebb
""")
m.OUT = NIGHT / "contents/images"
def tile(name, size=512):
    n = m.flecks(size, size) * .8; a = m.np.zeros((size, size, 4))
    a[..., :3] = m.np.where(n[..., None] < 0, (0, 0, 0), (190, 235, 228)); a[..., 3] = m.np.where(n < 0, -n / 34, n / 200) * 255
    m.png(name, m.u8(a))
def sheet(name, w=960, h=720):
    y, x = m.np.mgrid[0:h, 0:w]; t = (y / h)[..., None]
    a = m.np.array([28, 43, 42]) * (1 - t) + m.np.array([19, 31, 31]) * t
    a = a + m.np.exp(-(x**2 + y**2) / 380**2)[..., None] * [3, 24, 26] + m.np.exp(-((w - x)**2 + (h - y)**2) / 330**2)[..., None] * [18, 14, 6]
    m.png(name, m.u8(a + (m.flecks(h, w) * .7)[..., None]))
def well(name, w=320, h=128):
    y, x = m.np.mgrid[0:h, 0:w]; a = m.np.zeros((h, w, 4)); a[..., 3] = 44 + 70 * m.np.exp(-y / 8) + 38 * m.np.exp(-x / 5); m.png(name, m.u8(a))
def c(r, g, b): return (r, g, b, 255)
tile("flecks.png"); sheet("sand.png"); well("well.png")
m.vgrad("cream.png", [(0, c(58, 82, 79)), (.08, c(48, 70, 68)), (1, c(35, 53, 52))])
m.vgrad("pearl.png", [(0, c(242, 251, 248)), (.45, c(206, 230, 225)), (1, c(136, 174, 169))])
m.vgrad("cream-hover.png", [(0, c(68, 96, 92)), (.08, c(57, 82, 79)), (1, c(42, 63, 61))])
m.vgrad("cream-press.png", [(0, c(22, 35, 34)), (1, c(32, 48, 47))])
m.vgrad("field.png", [(0, c(7, 13, 13)), (.16, c(13, 23, 23)), (.5, c(18, 31, 31)), (1, c(22, 36, 35))])
m.vgrad("groove.png", [(0, c(8, 14, 14)), (.4, c(14, 23, 23)), (1, c(24, 37, 36))])
shutil.copy(NIGHT / "contents/images/flecks.png", HERE / "menu/contents/images/flecks.png")
