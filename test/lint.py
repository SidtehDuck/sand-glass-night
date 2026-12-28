"""python3 test/lint.py : does the whole theme agree with itself? Prints what does not. Exit 1 on errors, notes are for the eye."""
import configparser, gzip, importlib.machinery, importlib.util, json, math, os, pathlib, re, subprocess, sys, zipfile, glob
import xml.etree.ElementTree as ET
ROOT = pathlib.Path(__file__).resolve().parent.parent; os.chdir(ROOT); errors, notes = [], []
def err(*a): errors.append(" ".join(map(str, a)))
def note(*a): notes.append(" ".join(map(str, a)))
def read(p): return pathlib.Path(p).read_text(errors="replace")
def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def lum(c): return sum(w * ((v / 255 / 12.92) if v / 255 <= .04045 else ((v / 255 + .055) / 1.055) ** 2.4) for w, v in zip((.2126, .7152, .0722), c))
def contrast(a, b): x, y = sorted((lum(a), lum(b)), reverse=True); return (x + .05) / (y + .05)
SKIP = {"lint.py", ".git", "build", "out", "deps", "__pycache__", "config", "preview-data", "glyphs"}
def files(*ends):
    for d, dirs, names in os.walk("."):
        dirs[:] = [x for x in dirs if x not in SKIP]
        for n in names:
            if n.endswith(ends): yield pathlib.Path(d, n)

# 1 scripts and data parse
for f in files(".py"):
    try: compile(read(f), str(f), "exec")
    except SyntaxError as e: err(f, e)
for f in [p for p in map(pathlib.Path, glob.glob("*") + glob.glob("desktop/*") + glob.glob("bench/*")) if p.is_file() and re.match(r"#!.*(ba)?sh\b", read(p)[:40])] + [pathlib.Path("desktop/login.sh")]:
    r = subprocess.run(["bash", "-n", f], capture_output=True, text=True)
    if r.returncode: err(f, r.stderr.strip())
for f in files(".json"):
    try: json.loads(read(f))
    except ValueError as e: err(f, e)
for f in files(".svg"):
    if not f.is_symlink():
        try: ET.parse(f)
        except ET.ParseError as e: err(f, e)
for f in files(""):
    if f.is_symlink() and not f.exists(): err("broken link", f)
for f in [p for p in files(".css") if p.name == "sand.css" or "desktop" in p.parts]:
    t = re.sub(r"/\*.*?\*/|url\([^)]*\)", "", read(f), flags=re.S)
    if t.count("{") != t.count("}"): err(f, "unbalanced braces")
    for v in set(re.findall(r"var\((--sg-[\w-]+|--(?:corner-radius|edge|edge-low|lit|teal-edge|lift|glow|ink|clear))\s*\)", t)) - set(re.findall(r"(--[\w-]+)\s*:", t)): err(f, "uses", v, "but never sets it")
for skin in ("style", "style-night"):
    for name in set(re.findall(r'url\("\.\./images/([^"]+)"', read(f"{skin}/contents/css/sand.css"))):
        if not pathlib.Path(skin, "contents/images", name).exists(): err(skin, "misses the picture", name)

# 2 things that must be equal
ini = dict(re.findall(r"(?m)^(\w+)=#(\w+)", read("style-night/contents/images/glass.ini")))
scheme = configparser.ConfigParser(); scheme.read("desktop/konsole/SandGlassNight.colorscheme")
back = tuple(map(int, scheme["Background"]["Color"].split(","))); alpha = float(scheme["General"]["Opacity"])
if back != rgb(ini["terminal"][2:]) or abs(alpha - int(ini["terminal"][:2], 16) / 255) > .004: err("Konsole's background", back, alpha, "is not the terminal colour of glass.ini", ini["terminal"])
kde = configparser.ConfigParser(strict=False); kde.optionxform = str; kde.read("SandGlassNight.colors")
def k(g, n): return tuple(map(int, kde["Colors:" + g][n].split(",")))
day, night = read("style/contents/css/sand.css"), read("style-night/contents/css/sand.css")
if day.count("{") + 1 != night.count("{"): err("style-night is older than style: run make_night.py")
vsix = zipfile.ZipFile("desktop/vscode/sand-glass-night.vsix"); code = json.loads(vsix.read("extension/theme.json")); kate = json.loads(read("data/org.kde.syntax-highlighting/themes/sand-glass-night.theme")); cc = json.loads(read("desktop/claude-code/sand-glass-night.json"))["overrides"]
if code["colors"]["editor.background"] != kate["editor-colors"]["BackgroundColor"]: err("VS Code and Kate have different pages")
ansi = dict(zip("Black Red Green Yellow Blue Magenta Cyan White".split(), range(8)))
for name, i in ansi.items():
    a, b = rgb(code["colors"]["terminal.ansi" + name]), tuple(map(int, scheme[f"Color{i}"]["Color"].split(",")))
    if name not in ("Black", "White") and max(abs(x - y) for x, y in zip(a, b)) > 48: note(f"terminal {name}: VS Code {a}, Konsole {b}")

# 3 readable
page = rgb(code["colors"]["editor.background"])
pairs = [("KDE text", k("Window", "ForegroundNormal"), k("Window", "BackgroundNormal"), 7), ("KDE quiet text", k("Window", "ForegroundInactive"), k("Window", "BackgroundNormal"), 4.5), ("KDE selected text", k("Selection", "ForegroundNormal"), k("Selection", "BackgroundNormal"), 3),
        ("KDE link on selection", k("Selection", "ForegroundLink"), k("Selection", "BackgroundNormal"), 2), ("Claude Code prompt", rgb(cc["text"]), rgb(cc["userMessageBackground"]), 7), ("Claude Code quiet text", rgb(cc["inactive"]), back, 4.5)] + \
        [("Kate " + n, rgb(s["text-color"]), rgb(kate["editor-colors"]["BackgroundColor"]), 4.5) for n, s in kate["text-styles"].items()] + [("VS Code " + str(t["scope"][0]), rgb(t["settings"]["foreground"]), page, 4.5) for t in code["tokenColors"]] + \
        [(f"Konsole {n}", tuple(map(int, scheme[n]["Color"].split(","))), back, 4) for n in scheme.sections() if re.fullmatch(r"Color[1-7]|Foreground", n)]
glass = lambda n: rgb(ini[n][-6:])
pairs += [("text on stone", glass("sheetInk"), glass("sheetTop"), 7), ("headings", glass("heading"), glass("sheetTop"), 7), ("text on glass", glass("ink"), glass("glassMiddle"), 7)]
# as it comes, then as ./tint paints it: all around the colour wheel, strong and weak, and grey
loader = importlib.machinery.SourceFileLoader("tint", "tint"); tint = importlib.util.module_from_spec(importlib.util.spec_from_loader("tint", loader)); sys.dont_write_bytecode = True; loader.exec_module(tint)
at = lambda hue, strength: tint.to_rgb(.64, strength * math.cos(math.radians(hue)), strength * math.sin(math.radians(hue)))
looks = [("", lambda *c: c)] + [(f" in #{bytes(t).hex()}", tint.Rule(t).careful) for t in [(128, 128, 128)] + [at(h, w) for h in range(0, 360, 30) for w in (.05, .13)]]
looks += [(f" with #{bytes(b).hex()} on #{bytes(a).hex()}", tint.Rule(a, b).scheme) for a, b in [((64, 155, 164), (170, 134, 58)), ((128, 128, 128), at(25, .13)), (at(300, .1), at(110, .13)), (at(25, .13), at(200, .1))]]
for look, turn in looks:
    for label, c, bg, least in pairs:
        if not re.match(r"Konsole Color[1-6]", label): c = turn(*c)
        if contrast(c, turn(*bg)) < least * (.95 if look else 1): err(f"{label}{look} is hard to read: {contrast(c, turn(*bg)):.1f}, should be {least}")
# grey has to be grey: whatever still has a colour of water in a neutral tree was missed by ./tint
def wet(*c): l, strength, hue = tint.to_lch(*c); return strength > .02 and 165 < hue < 235
neutral = tint.Rule((128, 128, 128))
for c in [(67, 174, 187), (52, 156, 168), (18, 56, 59), (28, 43, 42), (127, 214, 211)]:
    if wet(*neutral.paint(*c)) or wet(*neutral.careful(*c)): err("neutral is not neutral for", c)
if "--trees" in sys.argv: # paints everything once, some 10 s
    tint.tree(neutral)
    for f in sorted(tint.TREE.rglob("*")):
        inside = str(f.relative_to(tint.TREE))
        if f.is_symlink() or not f.is_file() or re.search(r"/apps/|/mimetypes/|make_|glyphs|sand-glass\.theme|preview", inside) or f.suffix not in (".css", ".qml", ".ini", ".colors", ".conf", ".svg", ".svgz", ".theme", ".toml", ".lua", ".jsonc", ".yml", ".json"): continue
        t = gzip.decompress(f.read_bytes()).decode() if f.suffix == ".svgz" else read(f)
        left = {h for h in re.findall(r"#[0-9a-fA-F]{6}\b", t) if wet(*rgb(h))} | {m for m in re.findall(r"rgba?\((\d+, ?\d+, ?\d+)", t) if wet(*map(int, m.split(",")))}
        if left: note(inside, "keeps", *sorted(left)[:8])

# 4 colours that are almost another one
seen = {}
for f in ("desktop/make_editor_styles.py", "desktop/make_app_styles.py", "desktop/firefox/userChrome.css", "desktop/newtab.css", "desktop/mpv/modernz.conf", "desktop/claude-code/sand-glass-night.json", "make_plasma.py", "make_night.py"):
    for h in re.findall(r"#[0-9a-fA-F]{6}\b", read(f)): seen.setdefault(h.lower(), set()).add(pathlib.Path(f).name)
stock = {"#ffffff", "#000000"}; hues = sorted(set(seen) - stock)
near = [(a, b) for i, a in enumerate(hues) for b in hues[i + 1:] if 0 < max(abs(x - y) for x, y in zip(rgb(a), rgb(b))) <= 3 and seen[a] - seen[b] and seen[b] - seen[a] and not {"make_plasma.py"} & (seen[a] | seen[b])]
for a, b in near: note("almost the same:", a, *seen[a], "/", b, *seen[b])
for f in files(".css", ".conf", ".colors", ".colorscheme", ".theme"):
    for h in re.findall(r"(?i)#(?:3daee9|1d99f3|30d158|5865f2|1d7c81|239097)\b|\b61,174,233\b", read(f)): err(f, "still has a stock or Tide colour", h)

# 5 every app in the menu has an icon of ours
have = {p.stem if p.suffix in (".svg", ".png") else p.name for p in pathlib.Path("data/icons/SandGlassNight").rglob("*") if p.suffix in (".svg", ".png")}
lack = set()
for d in ("/usr/share/applications", os.path.expanduser("~/.local/share/applications"), "/var/lib/flatpak/exports/share/applications"):
    for f in glob.glob(d + "/*.desktop"):
        t = read(f).split("\n[Desktop Action")[0]; i = re.search(r"(?m)^Icon=(.+)$", t)
        if i and not re.search(r"(?m)^(NoDisplay|Hidden)=true", t) and not i[1].startswith("/") and i[1] not in have: lack.add(i[1])
if lack: note("apps with someone else's icon:", *sorted(lack))

# 6 works elsewhere
me = pathlib.Path.home().name
for f in files(".py", ".sh", ".css", ".h", ".cpp", ".qml", ".json", ".conf", "install", "try", "run", "switch", "apps", "login-ok", "sg-rescue", "login-screen", ".md"):
    for i, line in enumerate(read(f).splitlines(), 1):
        if re.search(rf"/home/{me}\b|/mnt/\w+/|\.default-release", line): note(f"{f}:{i} only fits this computer: {line.strip()[:110]}")
print(*("ERROR " + e for e in errors), *("note  " + n for n in notes), sep="\n"); print(f"{len(errors)} errors, {len(notes)} notes"); sys.exit(bool(errors))
