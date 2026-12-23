"""Draw the Plasma theme (panel, start menu, popups, tooltips): python3 make_plasma.py -> data/plasma/sand-glass-night
Same glass as the windows. QtSvg knows no clipping, so every one of the nine pieces of a frame is its own path."""
import base64, gzip, json, pathlib, shutil, subprocess
IMAGES = pathlib.Path(__file__).parent / "style-night/contents/images"
OUT = pathlib.Path(__file__).parent / "data/plasma/sand-glass-night"
def data(png): return "data:image/png;base64," + base64.b64encode(png).decode()
class Picture:
    """A 9-piece frame cut from one painted picture, for what QtSvg cannot draw: soft inner shade, glow and texture.
    `body` is SVG for a w x h picture; the pieces are r wide at the edges."""
    def __init__(self, prefix, w, h, r, body, scale=2):
        self.prefix = prefix + "-" if prefix else ""; self.size = h
        text = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w * scale}" height="{h * scale}" viewBox="0 0 {w} {h}">{body}</svg>'
        whole = subprocess.run(["rsvg-convert", "--unlimited"], input=text.encode(), capture_output=True, check=True).stdout
        def shot(x, y, pw, ph): return data(subprocess.run(["magick", "png:-", "-crop", f"{pw * scale}x{ph * scale}+{x * scale}+{y * scale}", "+repage", "-strip", "-define", "png:exclude-chunks=date,time", "PNG32:-"], input=whole, capture_output=True, check=True).stdout)
        cols = (("left", 0, r), ("", r, w - 2 * r), ("right", w - r, r)); rows = (("top", 0, r), ("", r, h - 2 * r), ("bottom", h - r, r))
        self.parts = [((v + u) or "center", x, y, pw, ph, shot(x, y, pw, ph)) for v, y, ph in rows for u, x, pw in cols]
    def svg(self, x, y):
        return "", "".join(f'<image id="{self.prefix}{name}" x="{x + px}" y="{y + py}" width="{pw}" height="{ph}" preserveAspectRatio="none" xlink:href="{src}"/>' for name, px, py, pw, ph, src in self.parts), self.size
class Frame:
    """One 9-piece frame: a vertical gradient fill, a 1 px lit edge, and maybe a streak of light at the bottom."""
    count = 0
    def __init__(self, prefix="", radius=12, fill=(("#fff", 0), ("#fff", 0)), edge=("#a8dcd4", 0, 0), streak=None):
        Frame.count += 1; n = self.n = f"f{Frame.count}"; r = self.r = radius; self.prefix = prefix + "-" if prefix else ""
        (top, ta), (low, la) = fill; colour, up, down = edge
        self.defs = (f'<linearGradient id="{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}" stop-opacity="{ta}"/><stop offset="1" stop-color="{low}" stop-opacity="{la}"/></linearGradient>')
        k = r - 1
        def corner(c, a, e, at):       # drawn as top left, then turned into place
            ring = f'<path d="M0 {r}A{r} {r} 0 0 1 {r} 0V1A{k} {k} 0 0 0 1 {r}z" fill="{colour}" fill-opacity="{e}"/>' if e else ""
            return f'<g transform="{at}"><path d="M0 {r}A{r} {r} 0 0 1 {r} 0V{r}z" fill="{c}" fill-opacity="{a}"/>{ring}</g>'
        def bar(w, h, c, a, line, e): return f'<path d="M0 0H{w}V{h}H0z" fill="{c}" fill-opacity="{a}"/>' + (f'<path d="{line}" fill="{colour}" fill-opacity="{e}"/>' if e else "")
        w = self.w = 32; middle = (up + down) / 2
        light = ""
        if streak:
            tone, power = streak
            self.defs += "".join(f'<linearGradient id="{n}{k_}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{tone}" stop-opacity="0"/><stop offset=".5" stop-color="{tone}" stop-opacity="{power * q}"/><stop offset="1" stop-color="{tone}" stop-opacity="0"/></linearGradient>' for k_, q in (("s", 1), ("g", .28)))
            light = f'<path d="M2 {r - 6}H{w - 2}V{r}H2z" fill="url(#{n}g)"/><path d="M7 {r - 3.5}H{w - 7}V{r - 1.5}H7z" fill="url(#{n}s)"/>'
        self.parts = {
            "topleft": (0, 0, corner(top, ta, up, "")), "topright": (r + w, 0, corner(top, ta, up, f"translate({r}) scale(-1 1)")),
            "bottomleft": (0, r + w, corner(low, la, down, f"translate(0 {r}) scale(1 -1)")), "bottomright": (r + w, r + w, corner(low, la, down, f"translate({r} {r}) scale(-1 -1)")),
            "top": (r, 0, bar(w, r, top, ta, f"M0 0H{w}V1H0z", up)), "bottom": (r, r + w, bar(w, r, low, la, f"M0 {r - 1}H{w}V{r}H0z", down) + light),
            "left": (0, r, bar(r, w, f"url(#{n})", 1, f"M0 0H1V{w}H0z", middle)), "right": (r + w, r, bar(r, w, f"url(#{n})", 1, f"M{r - 1} 0H{r}V{w}H{r - 1}z", middle)),
            "center": (r, r, f'<path d="M0 0H{w}V{w}H0z" fill="url(#{n})"/>') }
    def svg(self, x, y): return self.defs, "".join(f'<g id="{self.prefix}{name}" transform="translate({x + px} {y + py})">{body}</g>' for name, (px, py, body) in self.parts.items()), 2 * self.r + self.w
def hints(prefix="", inset=False, **sides):
    kind = "inset" if inset else "margin"
    return "".join(f'<path id="{prefix}hint-{side}-{kind}" d="M0 0H{v if side in ("left", "right") else 4}V{v if side in ("top", "bottom") else 4}H0z" fill="none"/>' for side, v in ((s, v or .01) for s, v in sides.items()))  # an empty element would not count
def all_sides(v): return dict(left=v, top=v, right=v, bottom=v)
def shadow(r, pad=18, power=.34, drop=4):
    """Falls outside the frame only: glass must not be darkened by its own shadow."""
    z = r + pad; steps = [(r / z, power), ((r + pad * .3) / z, power * .52), ((r + pad * .62) / z, power * .16), (1, 0)]
    d = f'<radialGradient id="sh" gradientUnits="userSpaceOnUse" cx="{z}" cy="{z}" r="{z}"><stop offset="0" stop-opacity="0"/><stop offset="{r / z - .001}" stop-opacity="0"/>' + "".join(f'<stop offset="{o}" stop-opacity="{a}"/>' for o, a in steps) + "</radialGradient>"
    d += '<linearGradient id="se" x1="0" y1="1" x2="0" y2="0">' + "".join(f'<stop offset="{q}" stop-opacity="{a}"/>' for q, a in ((0, power), (.3, power * .52), (.62, power * .16), (1, 0))) + "</linearGradient>"
    corner = f'<path d="M0 0H{z}V{z}H0z" fill="url(#sh)"/>'; edge = f'<path d="M0 0H20V{pad}H0z" fill="url(#se)"/>'
    at = {"topleft": (corner, ""), "topright": (corner, f"translate({z}) scale(-1 1)"), "bottomleft": (corner, f"translate(0 {z}) scale(1 -1)"), "bottomright": (corner, f"translate({z} {z}) scale(-1 -1)"),
          "top": (edge, ""), "bottom": (edge, f"translate(0 {pad}) scale(1 -1)"), "left": (edge, "matrix(0 1 1 0 0 0)"), "right": (edge, f"matrix(0 1 -1 0 {pad} 0)")}
    body = "".join(f'<g id="shadow-{k}" transform="translate({300 + 60 * i} 300)"><g transform="{t}">{b}</g></g>' for i, (k, (b, t)) in enumerate(at.items()))
    return d, body + '<path id="shadow-center" d="M300 400h20v20h-20z" fill="none"/>' + hints("shadow-", **all_sides(pad))
def write(names, frames, extra="", defs="", tile=False):
    y, body = 0, extra + ('<path id="hint-tile-center" d="M800 0h5v5h-5z" fill="none"/>' if tile else '<path id="hint-stretch-borders" d="M800 0h5v5h-5z" fill="none"/>')
    for f in frames:
        d, b, size = f.svg(0, y); defs += d; body += b; y += size + 4
    text = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="900" height="{max(y, 460)}" viewBox="0 0 900 {max(y, 460)}"><defs>{defs}</defs>{body}</svg>'
    for name in names.split():
        p = OUT / f"{name}.svgz"; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(gzip.compress(text.encode(), mtime=0))
def everywhere(name): return " ".join(d + name for d in ("", "solid/", "translucent/"))   # the same glass over any window
shutil.rmtree(OUT, ignore_errors=True)
BLACK = (("#000", 1), ("#000", 1)); INK, TEAL, WARM = "#bfeee6", "#5fd0d6", "#f0a080"
def lin(id_, *stops): return f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + "</linearGradient>"
def soft(id_, d): return f'<filter id="{id_}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{d}"/></filter>'
def texture(name, w, h, opacity, size): return f'<pattern id="{name}" width="{size}" height="{size}" patternUnits="userSpaceOnUse"><image width="{size}" height="{size}" xlink:href="{data((IMAGES / (name + ".png")).read_bytes())}"/></pattern>', f'<rect width="{w}" height="{h}" fill="url(#{name})" opacity="{opacity}"/>'
def rounded(w, h, r, x=0, y=0): return f'x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"'

# The task bar is an island: a short pill of plain glass in one even colour (Plasma repeats its middle). The current app
# lies on the same soft pebble as the tool buttons of the windows, the other open ones have a small light. Sid's choice
# out of three, after glossy keys (too Vista) and a hanging stone tab (uncanny).
def island(w=288, h=52, r=24): return f'<rect {rounded(w, h, r)} fill="#2a686b" fill-opacity=".44"/><rect {rounded(w - 1, h - 1, r - .5, .5, .5)} fill="none" stroke="#d8fff8" stroke-opacity=".20"/>'
d, s = shadow(24, 16, .22)
write(everywhere("widgets/panel-background"), [Picture("", 288, 52, 24, island()), Frame("mask", 24, BLACK)],
      s + hints(**all_sides(4)) + hints("thick-", **all_sides(5)) + hints(inset=True, **all_sides(0)), d, tile=True)
def pane(top, low, z=640, r=20, ripples=1.5):
    water, watered = texture("ripples", z, z, ripples, 1024)   # no grain: that belongs to stone, not to glass
    return (f'<defs>{lin("a", (0, *top), (1, *low))}{lin("e", (0, "#d8fff8", .26), (1, "#d8fff8", .16))}{water}<radialGradient id="g" cx=".14" cy="0" r=".7"><stop offset="0" stop-color="#bff5ee" stop-opacity=".07"/><stop offset="1" stop-color="#bff5ee" stop-opacity="0"/></radialGradient><clipPath id="c"><rect {rounded(z, z, r)}/></clipPath></defs>'
        f'<g clip-path="url(#c)"><rect width="{z}" height="{z}" fill="url(#a)"/><rect width="{z}" height="{z}" fill="url(#g)"/>{watered}</g><rect {rounded(z - 1, z - 1, r - .5, .5, .5)} fill="none" stroke="url(#e)"/>')
d, s = shadow(20, 26, .20, 6)
write(everywhere("dialogs/background"), [Picture("", 640, 640, 20, pane(("#367b7d", .40), ("#1d5054", .50)), 1), Frame("mask", 20, BLACK)], s + hints(**all_sides(9)) + hints(inset=True, **all_sides(0)), d)
d, s = shadow(12, 14, .30)
write(everywhere("widgets/tooltip"), [Frame("", 12, (("#1c3a3c", .84), ("#0e2224", .90)), (INK, .30, .12)), Frame("mask", 12, BLACK)], s + hints(**all_sides(6)) + hints(inset=True, **all_sides(0)), d)
d, s = shadow(16, 14, .26)
write("widgets/background widgets/translucentbackground", [Frame("", 16, (("#143d41", .66), ("#091c1f", .78)), (INK, .30, .12)), Frame("mask", 16, BLACK)], s + hints(**all_sides(12)) + hints(inset=True, **all_sides(0)), d)

def key(top, low, a=1, light="", rim=.42):   # raised: lit from above, throws a shadow
    return (f'<defs>{lin("a", (0, top, a), (.5, low, a), (1, low, a))}{lin("e", (0, "#e6fffa", rim), (.4, "#bfeee6", rim * .2), (1, "#000", .25))}{soft("b", 1.5)}</defs>'
        f'<rect {rounded(41, 41, 10, 3.5, 4.5)} fill="#000" opacity="{.42 * a}" filter="url(#b)"/><rect {rounded(42, 41, 10.5, 3, 3)} fill="url(#a)"/><rect {rounded(41, 40, 10, 3.5, 3.5)} fill="none" stroke="url(#e)"/>{light}')
def well():                                  # pressed in: shade falls from the top edge
    return (f'<defs>{lin("a", (0, "#020a0b", .72), (.3, "#071618", .58), (1, "#0f3136", .52))}{lin("e", (0, "#000", .55), (.6, "#000", .10), (1, "#d8fff8", .42))}{soft("b", 2.2)}'
        f'<clipPath id="c"><rect {rounded(42, 42, 10.5, 3, 3)}/></clipPath></defs><g clip-path="url(#c)"><rect width="48" height="48" fill="url(#a)"/><path d="M-4 -6H52V6H-4z" fill="#000" opacity=".55" filter="url(#b)"/></g><rect {rounded(41, 41, 10, 3.5, 3.5)} fill="none" stroke="url(#e)"/>')
STONE = ("#47696a", "#274245")
def light(a): return f'<circle cx="26" cy="47.300" r="1.700" fill="{INK}" opacity="{a}"/>'
def pebble(a, edge=0, colour=INK): return f'<rect {rounded(44, 44, 13, 4, 4)} fill="{colour}" opacity="{a}"/><rect {rounded(43, 43, 12.5, 4.5, 4.5)} fill="none" stroke="#d8fff8" stroke-opacity="{edge}"/>'
tasks = {"normal": light(.6), "normal-hover": pebble(.07) + light(.8), "minimized": light(.25), "minimized-hover": pebble(.07) + light(.4), "focus": pebble(.15, .16), "focus-hover": pebble(.19, .18),
         "attention": pebble(.20, .10, WARM), "attention-hover": pebble(.26, .12, WARM), "hover": pebble(.07), "progress": pebble(.22, 0, TEAL)}
write("widgets/tasks", [Picture(name, 52, 52, 22, body) for name, body in tasks.items()],
    "".join(hints(p + "-", **all_sides(9)) for p in tasks) + "".join(f'<path id="group-expander-{side}" d="M700 {20 * i}h1v1h-1z" fill="none"/>' for i, side in enumerate(("top", "bottom", "left", "right"))))
# Switches: a pearl that rolls in a groove. Buttons: the same keys and wells.
def groove(on):
    fill = lin("a", (0, "#2f7f8c", 1), (1, "#5cc0b8", 1)) if on else lin("a", (0, "#030b0c", .80), (1, "#143034", .62))
    return (f'<defs>{fill}{lin("e", (0, "#000", .50), (.6, "#000", .08), (1, "#d8fff8", .40))}{soft("b", 1.4)}<clipPath id="c"><rect {rounded(40, 22, 11)}/></clipPath></defs><g clip-path="url(#c)"><rect width="40" height="22" fill="url(#a)"/>'
            f'<path d="M-4 -5H44V3.500H-4z" fill="#000" opacity="{.34 if on else .55}" filter="url(#b)"/></g><rect {rounded(39, 21, 10.5, .5, .5)} fill="none" stroke="url(#e)"/>')
def pearl(id_, x, ring=""):
    body = (f'<defs><radialGradient id="p" cx=".36" cy=".28" r=".85"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#dcebe8"/><stop offset="1" stop-color="#86a9a5"/></radialGradient>{soft("b", 1)}</defs><circle cx="11" cy="12" r="8.500" fill="#000" opacity=".45" filter="url(#b)"/><circle cx="11" cy="11" r="8.500" fill="url(#p)"/>{ring}')
    png = subprocess.run(["rsvg-convert"], input=f'<svg xmlns="http://www.w3.org/2000/svg" width="66" height="66" viewBox="0 0 22 22">{body}</svg>'.encode(), capture_output=True, check=True).stdout
    return f'<image id="{id_}" x="{x}" y="300" width="22" height="22" xlink:href="{data(png)}"/>'
write("widgets/switch", [Picture("inactive", 40, 22, 10, groove(False)), Picture("active", 40, 22, 10, groove(True))],
      pearl("handle", 500) + pearl("handle-hover", 530, f'<circle cx="11" cy="11" r="8.500" fill="none" stroke="{TEAL}" stroke-opacity=".7"/>') + pearl("handle-pressed", 560) + '<path id="handle-shadow" d="M590 300h22v22h-22z" fill="none"/><path id="handle-focus" d="M620 300h22v22h-22z" fill="none"/><path id="hint-bar-size" d="M650 300h40v22h-40z" fill="none"/>')
write("widgets/slider", [Picture("groove", 24, 8, 3, f'<defs>{lin("a", (0, "#030b0c", .80), (1, "#17383c", .60))}</defs><rect {rounded(23, 7, 3.5, .5, .5)} fill="url(#a)" stroke="#d8fff8" stroke-opacity=".12"/>'),
    Picture("groove-highlight", 24, 8, 3, f'<defs><linearGradient id="a"><stop offset="0" stop-color="#3e86a6"/><stop offset=".5" stop-color="#44aeb6"/><stop offset="1" stop-color="#8cc8a0"/></linearGradient></defs><rect {rounded(23, 7, 3.5, .5, .5)} fill="url(#a)" stroke="#d8fff8" stroke-opacity=".30"/>')],
    "".join(pearl(f"{way}-slider-handle", 500 + 120 * n) + pearl(f"{way}-slider-hover", 530 + 120 * n, f'<circle cx="11" cy="11" r="8.500" fill="none" stroke="{TEAL}" stroke-opacity=".7"/>')
            + f'<path id="{way}-slider-shadow" d="M{560 + 120 * n} 300h22v22h-22z" fill="none"/><path id="{way}-slider-focus" d="M{590 + 120 * n} 300h22v22h-22z" fill="none"/>' for n, way in enumerate(("horizontal", "vertical"))) + '<path id="hint-handle-size" d="M760 300h22v22h-22z" fill="none"/>')
def flat(edge, a, fill=0): return f'<rect {rounded(47, 47, 10, .5, .5)} fill="{INK}" fill-opacity="{fill}" stroke="{edge}" stroke-opacity="{a}"/>'
def tight(body): return f'<g transform="translate(-3.430 -3.430) scale(1.1429)">{body}</g>'   # without the air
write("widgets/button", [Picture("normal", 48, 48, 12, tight(key(*STONE, .85))), Picture("pressed", 48, 48, 12, tight(well())), Frame("shadow", 12), Picture("hover", 48, 48, 12, flat(INK, .22, .05)), Picture("focus", 48, 48, 12, flat(TEAL, .42)),
    Picture("toolbutton-hover", 48, 48, 12, flat(INK, .07, .07)), Picture("toolbutton-pressed", 48, 48, 12, flat(INK, .16, .14)), Picture("toolbutton-focus", 48, 48, 12, flat(TEAL, .30))],
    "".join(hints(p + "-", **all_sides(6)) for p in ("normal", "pressed", "toolbutton-hover", "toolbutton-pressed")) + "".join(hints(p + "-", **all_sides(0)) for p in ("hover", "focus", "toolbutton-focus")) + hints("shadow-", **all_sides(0)))
write("widgets/viewitem", [Frame("normal", 10), Frame("hover", 10, ((INK, .09), (INK, .05)), (INK, .08, .03)), Frame("selected", 10, ((TEAL, .34), ("#3a86a8", .30)), (INK, .34, .10)), Frame("selected+hover", 10, ((TEAL, .42), ("#3a86a8", .36)), (INK, .42, .14))])
write("widgets/listitem", [Frame("normal", 10), Frame("hover", 10, ((INK, .09), (INK, .05)), (INK, .08, .03)), Frame("pressed", 10, ((TEAL, .34), ("#3a86a8", .30)), (INK, .34, .10)), Frame("section", 10)],
      "".join(hints(p + "-", **all_sides(6)) for p in ("normal", "pressed", "section")) + '<path id="separator" d="M700 0h20v1h-20z" fill="#bfeee6" fill-opacity=".10"/>')
# Headers and footers of popups: no bands and no lines.
write("widgets/plasmoidheading", [Frame("header", 14), Frame("footer", 14)], hints(**all_sides(6)))
well = (("#050d0e", .62), ("#0e2022", .46))
write("widgets/lineedit", [Frame("base", 11, well, (INK, .06, .20)), Frame("hover", 11, edge=(TEAL, .30, .40)), Frame("focus", 11, edge=(TEAL, .38, .48)), Frame("focusframe", 11)],
      "".join(hints(p + "-", **all_sides(6)) for p in ("base",)) + "".join(hints(p + "-", **all_sides(0)) for p in ("hover", "focus", "focusframe")) + '<path id="hint-focus-over-base" d="M700 0h1v1h-1z" fill="none"/>')
# Lines are barely there, bars are a thin pill, and the current tab is a pebble.
write("widgets/line", [], f'<path id="horizontal-line" d="M0 10h20v1h-20z" fill="{INK}" fill-opacity=".07"/><path id="vertical-line" d="M40 0h1v20h-1z" fill="{INK}" fill-opacity=".07"/>')
write("widgets/scrollbar", [Frame("slider", 3, ((INK, .30), (INK, .30))), Frame("mouseover-slider", 3, ((TEAL, .80), (TEAL, .80))), Frame("background-vertical", 3), Frame("background-horizontal", 3)],
      "".join(hints(p + "-", inset=True, **all_sides(1)) for p in ("slider", "mouseover-slider")) + '<path id="hint-scrollbar-size" d="M700 0h6v6h-6z" fill="none"/>')
write("widgets/tabbar", [Frame(side + "-active-tab", 9, ((INK, .20), (INK, .09)), (INK, .28, .10), None) for side in ("north", "south", "east", "west")],
      "".join(hints(side + "-active-tab-", **all_sides(4)) for side in ("north", "south", "east", "west")))
(OUT / "metadata.json").write_text(json.dumps({"KPlugin": {"Id": "sand-glass-night", "Name": "Sand Glass Night", "Description": "Smoked glass panel and popups", "License": "LGPL", "Version": "1.4", "EnabledByDefault": True}, "X-Plasma-API": "5.0"}, indent=1))
(OUT / "plasmarc").write_text("[AdaptiveTransparency]\nenabled=false\n")
