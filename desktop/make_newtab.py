"""Build firefox/userContent.css: python3 desktop/make_newtab.py [WALLPAPER]
Web content cannot see through the window, so the new tab carries a small blurred still of the wallpaper as its glass."""
import base64, importlib.machinery, importlib.util, json, os, pathlib, re, subprocess, sys, urllib.parse
import image
HERE = pathlib.Path(__file__).parent; IMAGES = HERE.parent / "style-night/contents/images"
wallpaper = sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path.home() / ".wallpapers/greenlive.png")
def picture(source, *how):
    kind, held = image.read(source); data = subprocess.run(["magick", kind + "[0]", *how, "webp:-"], input=held, capture_output=True, check=True).stdout
    return "data:image/webp;base64," + base64.b64encode(data).decode()
glass = picture(wallpaper, "-resize", "480x270^", "-gravity", "center", "-extent", "480x270", "-blur", "0x24", "-attenuate", "0.12", "+noise", "Gaussian", "-quality", "80")
if held := os.environ.get("SG_GLASS"):  # ./tint in a colour that was not taken from the picture: the still turns with the rest
    path, colour, accent = json.loads(held); loader = importlib.machinery.SourceFileLoader("tint", path)
    tint = importlib.util.module_from_spec(importlib.util.spec_from_loader("tint", loader)); loader.exec_module(tint)
    glass = tint.text(glass, tint.Rule(tuple(colour), tuple(accent) if accent else None).paint)
flecks = picture(str(IMAGES / "flecks.png"), "-crop", "256x256+0+0", "+repage", "-quality", "60")
ripples = picture(str(IMAGES / "ripples.png"), "-quality", "35")

# The shortcuts: white silhouettes on glass, all alike.
def silhouette(look):
    name = look.split()[0]; brand, filled = name[0] == "@", name[0] == "+"
    drawing = (HERE.parent / "glyphs" / ("brands" if brand else "lines") / (name.lstrip("@+") + ".svg")).read_text()
    shape = re.sub(r"\s+", " ", re.sub(r"<title>.*?</title>|<!--.*?-->", "", re.search(r"<svg[^>]*>(.*)</svg>", drawing, re.S)[1], flags=re.S)).strip()
    how = "fill='#f4fbf9'" if brand else f"fill='{'#f4fbf9' if filled else 'none'}' stroke='#f4fbf9' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'"
    return "data:image/svg+xml," + urllib.parse.quote(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><g {how}>{shape}</g></svg>".replace('"', "'"), safe=" =:/'(),;")
rules = ""
for f in (HERE / "newtab_sites.txt", pathlib.Path.home() / ".config/sand-glass/sites.txt"):
    for row in f.read_text().splitlines() if f.exists() else []:
        if " = " not in row or row.startswith("#"): continue
        site, look = row.split(" = ", 1); site = re.sub(r"[^\w.:/-]", "", site); at = f'.top-site-outer:has(a[href*="{site}"]) .tile'
        rules += f'  {at} {{ --glyph: url("{silhouette(look)}"); }}\n  {at} > * {{ opacity: 0 !important; }}\n'
(HERE / "firefox/userContent.css").write_text((HERE / "newtab.css").read_text().replace("@GLASS@", glass).replace("@FLECKS@", flecks).replace("@RIPPLES@", ripples).replace("/* @SITES@ */", rules).replace("@FIREFOX@", silhouette("@firefoxbrowser")))
