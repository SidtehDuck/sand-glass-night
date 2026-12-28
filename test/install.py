"""python3 test/install.py : install, tint, reset, uninstall, all in a throwaway home. Needs Plasma, Union and a finished ./build.sh; about three minutes.
It also looks whether anything in the real home changed."""
import configparser, hashlib, json, os, pathlib, re, shutil, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent; REAL = pathlib.Path.home()
BOX = pathlib.Path(tempfile.mkdtemp(prefix="sg-install-")); HOME = BOX / "home"
WATCHED = [REAL / p for p in (".config/kdeglobals", ".config/kwinrc", ".config/plasmarc", ".config/sand-glass/tint.json", ".local/lib/sand-glass/SandGlassNight.colors", ".local/share/union/styles/sand-glass-night/contents/images/glass.ini", ".local/share/color-schemes/SandGlassNight.colors")]

def run(*command, **more):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("XDG_CONFIG", "XDG_DATA_HOME", "XDG_STATE", "XDG_CACHE", "SG_"))} | {"SG_HOME": str(HOME)} | more
    done = subprocess.run([str(c) for c in command], env=env, cwd=ROOT, capture_output=True, text=True, timeout=120)
    if done.returncode: raise AssertionError(f"{command} ended with {done.returncode}\n{done.stdout[-1500:]}\n{done.stderr[-1500:]}")
    return done.stdout + done.stderr

def switch(what): return run(HOME / ".local/lib/sand-glass/switch", what, HOME=str(HOME))
def sums(*folders): return {str(p.relative_to(HOME)): hashlib.sha256(p.read_bytes()).hexdigest() for d in folders for p in sorted((HOME / d).rglob("*")) if p.is_file()}
def key(file, group, name): c = configparser.RawConfigParser(strict=False); c.optionxform = str; c.read(HOME / ".config" / file); return c.get(group, name, fallback=None)
def real(): return {str(p): p.read_bytes() if p.exists() else None for p in WATCHED}
NOISE = "userContent.css"  # its blurred wallpaper gets fresh grain every time


@unittest.skipUnless(shutil.which("kwin_wayland") and (ROOT / "plugins/built-for").exists(), "needs Plasma and ./build.sh")
class Install(unittest.TestCase):
    """The steps build on each other, in the order of their numbers."""
    @classmethod
    def setUpClass(cls): cls.real = real(); HOME.mkdir(); run("./install", "--apps", ROOT / "wallpaper/greenlive.png"); switch("on"); cls.fresh = cls.look()
    @classmethod
    def tearDownClass(cls): shutil.rmtree(BOX, True)
    @staticmethod
    def look(): return {n: s for n, s in sums(".local/share", ".local/lib").items() if NOISE not in n}

    def test_1_installed(self):
        self.assertEqual(key("kdeglobals", "KDE", "widgetStyle"), "Union"); self.assertEqual(key("kdeglobals", "General", "AccentColor"), "52,156,168"); self.assertEqual(key("kwinrc", "Plugins", "sandglassEnabled"), "true")
        for p in (".local/lib/sand-glass/plugins/styles/UnionWidgetsStyle.so", ".local/share/icons/SandGlassNight/index.theme", ".local/share/plasma/plasmoids/org.sandglass.menu/metadata.json"): self.assertTrue((HOME / p).exists(), p)

    def test_2_tint(self):
        out = run("./tint", "#b0563c"); self.assertNotIn("was changed since", out, "our own files were taken for the user's")
        now = self.look(); self.assertNotIn("[tones]", (ROOT / "style-night/contents/images/glass.ini").read_text()); self.assertIn("[tones]", (HOME / ".local/share/union/styles/sand-glass-night/contents/images/glass.ini").read_text())
        self.assertEqual({n for n in now if n.endswith(".so")} , {n for n in self.fresh if n.endswith(".so")}); self.assertNotEqual(key("kdeglobals", "General", "AccentColor"), "52,156,168"); self.assertEqual(now.keys() - {".local/lib/sand-glass/accent"}, self.fresh.keys())

    def test_3_what_the_user_set_since_stays(self):
        config = HOME / ".config/kdeglobals"; before = config.read_text(); config.write_text(before.replace("ColorScheme=SandGlassNight", "ColorScheme=Mine").replace("Theme=SandGlassNight", "Theme=mine")); chosen = config.read_text()
        run("./tint", "neutral"); self.assertEqual(config.read_text(), chosen); config.write_text(before); run("./tint", "neutral")
        self.assertEqual(key("kdeglobals", "General", "ColorScheme"), "SandGlassNight"); red, green, blue = map(int, key("kdeglobals", "Colors:Window", "BackgroundNormal").split(",")); self.assertLessEqual(max(red, green, blue) - min(red, green, blue), 2)

    def test_4_follows_the_wallpaper(self):
        picture = BOX / "wall.png"; config = HOME / ".config/plasma-org.kde.plasma.desktop-appletsrc"
        def hang(colour): subprocess.run(["magick", "-size", "64x64", f"xc:{colour}", picture], check=True); config.write_text(f"[Containments][1]\nformfactor=0\nlastScreen=0\nwallpaperplugin=org.kde.image\n\n[Containments][1][Wallpaper][org.kde.image][General]\nImage=file://{picture}\n")
        choice = lambda: json.loads((HOME / ".config/sand-glass/tint.json").read_text())["colour"]
        hang("#3050c0"); run("./tint", "wallpaper"); blue = choice(); self.assertEqual(run("./tint", "refresh"), "", "nothing changed, so nothing is to be done")
        hang("#c03030"); self.assertIn("Done", run("./tint", "refresh")); self.assertGreater(blue[2], blue[0]); self.assertGreater(choice()[0], choice()[2])

    def test_5_install_remembers(self): run("./tint", "#b0563c"); tinted = self.look(); run("./install", "--apps"); self.assertEqual({n for n, s in self.look().items() if tinted.get(n) != s and not n.endswith("/wallpaper")}, set())

    def test_6_reset_is_exact(self):
        run("./tint", "reset"); now = self.look(); self.assertEqual({n for n in now.keys() | self.fresh.keys() if now.get(n) != self.fresh.get(n) and not n.endswith("sand-glass/wallpaper")}, set()); switch("on"); self.assertEqual(key("kdeglobals", "General", "AccentColor"), "52,156,168")

    def test_7_uninstall_leaves_nothing(self):
        run("./tint", "neutral"); run("./uninstall"); left = [str(p.relative_to(HOME)) for p in HOME.rglob("*") if re.search(r"sand.?glass", p.name, re.I) and "backups" not in p.parts]; self.assertEqual(left, [])

    def test_8_a_single_piece(self):
        run("./tint", "#b0563c"); run("./install", "--only", "konsole"); scheme = HOME / ".local/share/konsole/SandGlassNight.colorscheme"; self.assertNotEqual(scheme.read_bytes(), (ROOT / "desktop/konsole/SandGlassNight.colorscheme").read_bytes())
        run("./tint", "reset"); self.assertEqual(scheme.read_bytes(), (ROOT / "desktop/konsole/SandGlassNight.colorscheme").read_bytes()); run("./uninstall", "--only", "konsole"); self.assertFalse(scheme.exists())

    def test_8b_a_widget_added_later_has_the_colour(self):
        run("./install", "--apps"); run("./tint", "#b0563c"); fake = BOX / "bin"; fake.mkdir(); (fake / "qdbus6").write_text("#!/bin/sh\n"); (fake / "qdbus6").chmod(0o755)
        run("desktop/board", HOME=str(HOME), PATH=f"{fake}:{os.environ['PATH']}"); board = "contents/ui/Board.qml"; self.assertNotEqual((HOME / ".local/share/plasma/plasmoids/org.sandglass.board" / board).read_bytes(), (ROOT / "board" / board).read_bytes()); run("./tint", "reset")
        self.assertEqual((HOME / ".local/share/plasma/plasmoids/org.sandglass.board" / board).read_bytes(), (ROOT / "board" / board).read_bytes())

    def test_8c_the_bar(self):
        def seen(*command):
            done = subprocess.run(["script", "-qec", " ".join(command), "/dev/null"], env=os.environ | {"SG_HOME": str(HOME), "TERM": "xterm-256color"}, cwd=ROOT, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=120); return done.returncode, done.stdout
        for command in (("./install", "--apps"), ("./tint", "neutral"), ("./tint", "reset")):
            code, out = seen(*command); shares = [int(n) for n in re.findall(r"(\d+)%", out)]; self.assertEqual(code, 0, out[-500:]); self.assertEqual(shares, sorted(shares), command); self.assertEqual(shares[-1], 100)
            self.assertNotIn("\x1e", out); self.assertGreater(out.rfind("\033[?25h"), out.rfind("\033[?25l"), "the cursor is back"); self.assertNotIn("KWIN", out)
        code, out = seen("./install", "/gone.png"); self.assertNotEqual(code, 0); self.assertIn("There is no picture", out); self.assertNotIn("\x1e", run("./install", "--apps"))

    def test_9_the_real_home_is_untouched(self): self.assertEqual([p for p, held in real().items() if held != self.real[p]], [])


if __name__ == "__main__": unittest.main(verbosity=1, failfast=False)
