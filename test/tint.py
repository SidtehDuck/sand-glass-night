"""python3 test/tint.py [NAME...] : does ./tint do what it says? Needs python3 and ImageMagick, no Plasma. Everything happens in temporary folders."""
import base64, gzip, hashlib, importlib.machinery, importlib.util, json, math, os, pathlib, re, shutil, struct, subprocess, sys, tempfile, unittest, zipfile
from array import array

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parent.parent
GREY, RED, BLUE, AMBER = (128, 128, 128), (176, 86, 60), (64, 110, 190), (217, 164, 65)
FIXTURES = pathlib.Path(tempfile.mkdtemp(prefix="sg-tint-")); unittest.addModuleCleanup(shutil.rmtree, FIXTURES, True)

def load(home):
    """The tool as a module, with a home of its own."""
    os.environ["SG_HOME"] = str(home); loader = importlib.machinery.SourceFileLoader("tint", str(ROOT / "tint"))
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader("tint", loader)); sys.modules["tint"] = module; loader.exec_module(module); module.TREE = FIXTURES / "tinted"
    return module

tint = load(FIXTURES / "home")
def draw(name, *how): path = FIXTURES / name; subprocess.run(["magick", *how, str(path)], check=True); return path
def pixels(data, kind="png"): return array("I", tint.magick(f"{kind}:-", "-depth", "8", "rgba:-", data=data))
def split(p): return p & 255, p >> 8 & 255, p >> 16 & 255, p >> 24
def apart(a, b): return min(abs(a - b) % 360, 360 - abs(a - b) % 360)


class TheRule(unittest.TestCase):
    WHEEL = [tint.to_rgb(.64, s * math.cos(math.radians(h)), s * math.sin(math.radians(h))) for h in range(0, 360, 30) for s in (.05, .13)]
    THEME = [(18, 56, 59), (12, 39, 43), (28, 43, 42), (67, 174, 187), (52, 156, 168), (143, 208, 166), (58, 127, 168), (214, 229, 225), (127, 214, 211), (232, 200, 122)]

    def test_there_and_back(self):
        for c in [(0, 0, 0), (255, 255, 255), *self.THEME, *self.WHEEL]:
            light, strength, hue = tint.to_lch(*c)
            back = tint.to_rgb(light, strength * math.cos(math.radians(hue)), strength * math.sin(math.radians(hue)))
            self.assertLessEqual(max(abs(a - b) for a, b in zip(c, back)), 1, c)

    def test_lightness_never_changes(self):
        for target in [GREY, *self.WHEEL]:
            rule = tint.Rule(target, AMBER)
            for c in self.THEME:
                for paint in (rule.paint, rule.careful, rule.scheme): self.assertAlmostEqual(tint.to_lch(*c)[0], tint.to_lch(*paint(*c))[0], delta=.012, msg=f"{c} for {target}")

    def test_teal_takes_the_new_hue(self):
        for target in (RED, BLUE, AMBER):
            self.assertLess(apart(tint.to_lch(*tint.Rule(target).paint(*tint.TEAL))[2], tint.to_lch(*target)[2]), 6, target)

    def test_neutral_leaves_no_water(self):
        rule = tint.Rule(GREY)
        for c in self.THEME[:-1]: self.assertLess(tint.to_lch(*rule.paint(*c))[1], .02, c)

    def test_what_stays(self):
        rule = tint.Rule(BLUE)
        for c in [(0, 0, 0), (90, 90, 90), (255, 255, 255), (236, 150, 122), (224, 112, 110)]: self.assertLessEqual(max(abs(a - b) for a, b in zip(c, rule.paint(*c))), 1, c)
        for c in [(127, 209, 160), (127, 182, 220), (232, 200, 122)]: self.assertLessEqual(max(abs(a - b) for a, b in zip(c, rule.careful(*c))), 1, f"{c} means something in a terminal")

    def test_second_colour_is_for_strong_ones(self):
        rule = tint.Rule(BLUE, AMBER); hue = lambda c: tint.to_lch(*c)[2]
        self.assertLess(apart(hue(rule.paint(12, 39, 43)), hue(BLUE)), 15, "glass"); self.assertLess(apart(hue(rule.paint(*tint.TEAL)), hue(AMBER)), 8, "a switch")
        self.assertLess(apart(hue(rule.careful(127, 214, 211)), hue(BLUE)), 25, "terminals stay with the glass")


class Files(unittest.TestCase):
    @staticmethod
    def swap(r, g, b): return b, r, g  # easy to see, and wrong orders show

    def test_every_way_to_write_a_colour(self):
        for before, after, first in [("a: #102030;", "a: #301020;", True), ("glass=#8c102030", "glass=#8c301020", True), ("x: #1020308c;", "x: #3010208c;", False),
                ("rgba(16, 32, 48, .5)", "rgba(48, 16, 32, .5)", False), ("rgb(16,32,48)", "rgb(48,16,32)", False), ('"38;2;16;32;48"', '"38;2;48;16;32"', False),
                ("BackgroundNormal=16,32,48\n", "BackgroundNormal=48,16,32\n", True), ("Color=16,32,48,200\n", "Color=48,16,32,200\n", True),
                ("Qt.rgba(.2, .4, .6, .5 * tint)", "Qt.rgba(0.600, 0.200, 0.400, .5 * tint)", True)]:
            self.assertEqual(tint.text(before, self.swap, first), after)

    def test_what_is_no_colour_is_left_alone(self):
        for s in ["#include <a>", "id: #fff;", "size=1,2\n", "font=Sans,10,-1,5\n", "margin: 16, 32, 48", "Qt.rgba(ink.r, ink.g, ink.b, .5)", "#1020304050"]: self.assertEqual(tint.text(s, self.swap), s)

    def test_pictures(self):
        for kind in ("png", "webp"):
            data = tint.magick("-size", "5x3", "gradient:#12383bff-#43aebb00", "-define", "webp:lossless=true", f"{kind}:-"); out = tint.picture(data, kind, tint.Rule(GREY).paint)
            a, b = pixels(data, kind), pixels(out, kind); self.assertEqual(len(a), len(b))
            if kind == "png": self.assertEqual([split(p)[3] for p in a], [split(p)[3] for p in b])
            for p in b:
                r, g, bl, alpha = split(p)
                if alpha > 40: self.assertLess(max(r, g, bl) - min(r, g, bl), 14 if kind == "webp" else 5)

    def test_picture_inside_a_text(self):
        data = tint.magick("-size", "2x2", "xc:#43aebb", "png:-"); out = tint.text(f"url(data:image/png;base64,{base64.b64encode(data).decode()}) #43aebb", tint.Rule(RED).paint)
        r, g, b, _ = split(pixels(base64.b64decode(re.search(r"base64,([^)]+)", out)[1]))[0]); self.assertEqual("#%02x%02x%02x" % (r, g, b), out[-7:])

    def test_cursor(self):
        source = ROOT / "data/icons/SandGlass-cursors/cursors/default"; data = source.read_bytes(); out = tint.cursor(data, tint.Rule(RED).paint); self.assertEqual(len(data), len(out)); self.assertNotEqual(data, out)
        _, header, _, count = struct.unpack_from("<4sIII", data); self.assertEqual(data[:header + 12 * count], out[:header + 12 * count])
        for i in range(count):
            at = struct.unpack_from("<III", data, header + 12 * i)[2]; w, h = struct.unpack_from("<II", data, at + 16)
            for old, new in zip(array("I", data[at + 36:at + 36 + 4 * w * h]), array("I", out[at + 36:at + 36 + 4 * w * h])):
                self.assertEqual(old >> 24, new >> 24); self.assertLessEqual(max(split(new)[:3]), new >> 24, "colours stronger than their alpha draw a halo")


class TheColourOfAPicture(unittest.TestCase):
    def near(self, found, want): self.assertLess(apart(tint.to_lch(*found)[2], tint.to_lch(*want)[2]), 14, f"{found} is not like {want}")

    def test_greys(self):
        for name, how in (("black.png", ["-size", "64x64", "xc:black"]), ("photo.png", ["-size", "64x64", "gradient:#101010-#f0f0f0"]), ("warm.png", ["-size", "64x64", "gradient:#141312-#f0eeec"])): self.assertEqual(tint.colours(draw(name, *how)), [], name)

    def test_a_lamp_in_the_dark(self):
        found = tint.colours(draw("lamp.png", "-size", "200x100", "xc:#14505a", "-fill", "#e0b040", "-draw", "rectangle 170,20 195,60")); self.assertEqual(len(found), 2); self.near(found[0], (20, 80, 90)); self.near(found[1], (224, 176, 64))
        self.assertGreaterEqual(tint.to_lch(*tint.glowing(found[1]))[1], .1)

    def test_largest_first_and_all_formats(self):
        for end in ("png", "jpg", "webp"):
            found = tint.colours(draw(f"two words.{end}", "-size", "90x60", "xc:#3050c0", "-fill", "#c03030", "-draw", "rectangle 0,0 29,59")); self.near(found[0], (48, 80, 192)); self.near(found[1], (192, 48, 48))

    def test_not_a_picture(self):
        secret = draw("secret.png", "-size", "64x64", "xc:#3050c0"); bad = FIXTURES / "bad.png"
        for held in ("no", "", f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64"><image href="file://{secret}" width="64" height="64"/></svg>', f'<image><read filename="{secret}"/></image>', f"push graphic-context\nimage over 0,0 64,64 '{secret}'\npop graphic-context"):
            bad.write_text(held)
            with self.assertRaises(SystemExit, msg=held): tint.colours(bad)

    def test_odd_names(self): self.near(tint.colours(draw("plain.png", "-size", "64x64", "xc:#3050c0").rename(FIXTURES / "a%03d [1] it's.png"))[0], (48, 80, 192))


class PlasmasSettings(unittest.TestCase):
    def setUp(self): shutil.rmtree(FIXTURES / "home", True); tint.CONF.mkdir(parents=True)
    def desktops(self, *held):
        (tint.CONF / "plasma-org.kde.plasma.desktop-appletsrc").write_text("".join(f"[Containments][{i}]\nformfactor={form}\nlastScreen={screen}\nwallpaperplugin={plugin}\n\n[Containments][{i}][Wallpaper][{plugin}][General]\n{line}\n\n" for i, (screen, form, plugin, line) in enumerate(held, 1)))

    def test_main_screen_and_spaces(self):
        one, two = draw("my wall.png", "-size", "9x9", "xc:red"), draw("other.png", "-size", "9x9", "xc:blue"); image = "org.kde.image"
        self.desktops((1, 0, image, f"Image={two}"), (0, 2, image, f"Image={two}"), (0, 0, image, "Image=file://" + str(one).replace(" ", "%20"))); self.assertEqual(tint.wallpaper(), one)

    def test_wallpaper_package(self):
        inside = FIXTURES / "Pack/contents/images"; inside.mkdir(parents=True, exist_ok=True); shutil.copy(draw("small.png", "-size", "9x9", "xc:red"), inside / "9x9.png"); shutil.copy(draw("large.png", "-size", "99x99", "plasma:"), inside / "99x99.png")
        self.desktops((0, 0, "org.kde.image", f"Image={FIXTURES / 'Pack'}")); self.assertEqual(tint.wallpaper().name, "99x99.png")

    def test_nothing_to_read(self):
        for held in ([], [(0, 0, "a.video", "VideoUrls=x.mp4")], [(0, 0, "org.kde.image", "Image=/gone.png")]):
            self.desktops(*held)
            with self.assertRaises(SystemExit): tint.wallpaper()

    def test_accent(self):
        for text, want in (("[General]\nAccentColor=1,2,3\n", (1, 2, 3)), ("[Colors:Selection]\nBackgroundNormal=4,5,6\n", (4, 5, 6)), ("", tint.TEAL)):
            (tint.CONF / "kdeglobals").write_text(text); self.assertEqual(tint.accent(), want)


class TheCommand(unittest.TestCase):
    def setUp(self): self.home = pathlib.Path(tempfile.mkdtemp(dir=FIXTURES)); self.lamp = draw("lamp.png", "-size", "200x100", "xc:#14505a", "-fill", "#e0b040", "-draw", "rectangle 170,20 195,60")
    def tint(self, *args): return subprocess.run([str(ROOT / "tint"), *map(str, args)], env=os.environ | {"SG_HOME": str(self.home)}, capture_output=True, text=True, timeout=60)
    def saved(self): path = self.home / ".config/sand-glass/tint.json"; return json.loads(path.read_text()) if path.exists() else None

    def test_good(self):
        for args, want in [(["neutral"], {"from": "neutral", "colour": [128, 128, 128]}), (["#b0563c"], {"from": "colour", "colour": [176, 86, 60]}), (["B0563C"], {"colour": [176, 86, 60]}),
                (["#409ba4", "#d9a441"], {"colour": [64, 155, 164], "accent": [217, 164, 65]}), ([self.lamp, 2], {"from": "picture", "pick": 2}), ([self.lamp, 1, 2], {"pick": 1, "second": 2})]:
            done = self.tint(*args); self.assertEqual(done.returncode, 0, done.stderr); self.assertEqual({k: self.saved().get(k) for k in want}, want, args)
        self.assertIn("accent", self.saved()); self.assertEqual(self.tint("reset").returncode, 0); self.assertIsNone(self.saved())

    def test_bad_changes_nothing(self):
        self.tint("neutral"); before = self.saved()
        for args in (["blue"], ["#12345"], ["neutral", "2"], ["accent", "1"], ["#b0563c", "2"], ["#b0563c", "red"], [self.lamp, "x"], [self.lamp, 9], [self.lamp, 1, 9], [self.lamp, 1, 2, 3], ["auto"], ["auto", "maybe"], ["/gone.png"], ["wallpaper"]):
            done = self.tint(*args); self.assertNotEqual(done.returncode, 0, args); self.assertNotIn("Traceback", done.stderr, args); self.assertEqual(self.saved(), before, args)

    def test_follow_needs_something_to_follow(self):
        self.tint("neutral"); done = self.tint("auto", "on"); self.assertNotEqual(done.returncode, 0); self.assertFalse((self.home / ".config/systemd").exists())

    def test_forget_keeps_what_is_not_ours(self):
        self.tint("neutral"); mine = self.home / ".config/sand-glass/sites.txt"; mine.write_text("mine"); self.assertEqual(self.tint("forget").returncode, 0); self.assertTrue(mine.exists()); self.assertIsNone(self.saved())


class TheNewTabsStill(unittest.TestCase):
    def test_takes_the_tint(self):
        copy = FIXTURES / "newtab"
        for n in ("desktop", "glyphs", "style-night/contents/images"): shutil.copytree(ROOT / n, copy / n)
        teal = draw("teal.png", "-size", "64x36", "xc:#1c5a5e")
        for env, grey in (({}, False), ({"SG_GLASS": json.dumps([str(ROOT / "tint"), GREY, None])}, True)):
            subprocess.run(["python3", str(copy / "desktop/make_newtab.py"), str(teal)], env=os.environ | {"SG_HOME": str(FIXTURES / "home")} | env, check=True)
            held = re.search(r'url\("data:image/webp;base64,([^"]+)"\) center / cover', (copy / "desktop/firefox/userContent.css").read_text())[1]
            r, g, b = tint.magick("webp:-", "-resize", "1x1!", "-depth", "8", "rgb:-", data=base64.b64decode(held))
            self.assertEqual(max(r, g, b) - min(r, g, b) < 8, grey, (r, g, b))


class TheWholeTree(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.before = cls.sums(); tint.tree(tint.Rule(RED, BLUE))
    @staticmethod
    def sums(): return {n: hashlib.sha256((ROOT / n).read_bytes()).hexdigest() for d in ("style-night", "data", "menu", "clock", "todo", "board", "desktop") for n in (str(p.relative_to(ROOT)) for p in (ROOT / d).rglob("*") if p.is_file() and "__pycache__" not in str(p))}

    def test_originals_are_untouched(self): self.assertEqual(self.sums(), self.before)

    def test_nothing_is_missing(self):
        for n in self.before: self.assertTrue((tint.TREE / n).exists(), n)
        for n in ("install", "SandGlassNight.colors", "plugins", "kwin-glass", "fonts", "wallpaper"): self.assertTrue(os.path.lexists(tint.TREE / n), n)
        self.assertTrue(os.access(tint.TREE / "install", os.X_OK)); self.assertTrue(os.access(tint.TREE / "desktop/switch", os.X_OK))

    def test_it_still_parses(self):
        import xml.etree.ElementTree as ET
        for f in tint.TREE.rglob("*"):
            if f.is_symlink() or not f.is_file(): continue
            with self.subTest(str(f.relative_to(tint.TREE))):
                if f.suffix == ".svg": ET.parse(f)
                elif f.suffix == ".svgz": ET.fromstring(gzip.decompress(f.read_bytes()))
                elif f.suffix == ".json" or (f.suffix == ".theme" and "syntax" in str(f)): json.loads(f.read_text())
                elif f.suffix == ".vsix": self.assertIsNone(zipfile.ZipFile(f).testzip())
                elif f.suffix == ".png": self.assertEqual(f.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")

    def test_what_changed_and_what_did_not(self):
        same = lambda n: (ROOT / n).read_bytes() == (tint.TREE / n).read_bytes()
        for n in ("style-night/contents/images/glass.ini", "style-night/contents/css/sand.css", "style-night/contents/images/teal.png", "SandGlassNight.colors", "desktop/konsole/SandGlassNight.colorscheme", "desktop/firefox/userChrome.css", "desktop/vesktop/quickCss.css", "desktop/vscode/sand-glass-night.vsix", "data/plasma/sand-glass-night/widgets/slider.svgz"): self.assertFalse(same(n), n + " kept its teal")
        for n in self.before:
            if re.match(r"data/icons/SandGlassNight/(apps|mimetypes)/", n): self.assertTrue(same(n), n + " should keep its own colour")
        ansi = lambda root: re.findall(r"\[Color[1-6]\w*\]\nColor=.*", (root / "desktop/konsole/SandGlassNight.colorscheme").read_text()); self.assertEqual(ansi(ROOT), ansi(tint.TREE))

    def test_the_plugins_find_every_tone(self):
        ini = (tint.TREE / "style-night/contents/images/glass.ini").read_text(); held = set(re.findall(r"(?m)^([0-9a-f]{6})=#[0-9a-f]{6}$", ini.split("[tones]")[1])); self.assertGreater(len(held), 25)
        for f in ("patches/sand-glass-all.patch", "kwin-glass/decoration/decoration.cpp"):
            for c in re.findall(r"\btone\((0x\w+|\d+), (0x\w+|\d+), (0x\w+|\d+)", (ROOT / f).read_text()): self.assertIn("%02x%02x%02x" % tuple(int(v, 0) for v in c), held, f)


if __name__ == "__main__": unittest.main(verbosity=1)
