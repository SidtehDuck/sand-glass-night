#!/usr/bin/python3 -I
"""Part of ./uninstall : take back the files that `keep.put` installed, if they are still as we left them, and what we told the apps."""
import hashlib, json, pathlib, re, shutil, subprocess, sys
sys.dont_write_bytecode = True; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from keep import OURS, attempt, read, replace
HOME = pathlib.Path.home()

def files():
    for name, checksum in (json.loads(OURS.read_text()) if OURS.exists() else {}).items():
        path = pathlib.Path(name); before = path.with_name(path.name + ".before-sand-glass")
        for there in (path, path.with_name(path.name + ".sand-glass")):  # kde-look puts terminal configs aside under the second name
            if there.is_file() and hashlib.sha256(there.read_bytes()).hexdigest() == checksum: there.unlink()
        if before.is_file() and path.is_file() and before.read_bytes() == path.read_bytes(): before.unlink()  # kde-look brought the same one back
        if not path.exists() and (before.exists() or before.is_symlink()): before.rename(path)

def editors():
    for command in ("code", "codium"):
        if shutil.which(command): subprocess.run([command, "--uninstall-extension", "sandglass.sand-glass-night"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for folder in (".vscode", ".vscode-oss"):  # they only remove it when they start next
        for left in (HOME / folder / "extensions").glob("sandglass.sand-glass-night-*"): shutil.rmtree(left)

def btop():
    left = HOME / ".config/btop/btop.conf.sand-glass"
    if read(left) == 'color_theme = "sand-glass-night"\ntheme_background = false\n': left.unlink()  # nothing in it but our two lines

def obsidian():
    known = HOME / ".config/obsidian/obsidian.json"
    for v in (json.loads(known.read_text()).get("vaults", {}).values() if known.exists() else []):
        shutil.rmtree(pathlib.Path(v["path"], ".obsidian/themes/Sand Glass Night"), ignore_errors=True)

def firefox():
    """Firefox copies user.js into prefs.js, where it would stay for ever."""
    profile = read(HOME / ".local/lib/sand-glass/firefox-profile").strip()
    prefs = pathlib.Path(profile, "prefs.js")
    if not profile or not prefs.exists(): return
    ours = dict(re.findall(r'(?m)^user_pref\("([^"]+)", (.+?)\);', read(pathlib.Path(__file__).parent / "firefox/user.js")))
    text = read(prefs)
    new = re.sub(r'(?m)^user_pref\("([^"]+)", (.+)\);\n', lambda m: "" if ours.get(m[1]) == m[2] else m[0], text)
    if new == text: return
    if pathlib.Path(profile, "lock").is_symlink():
        print("Firefox is open, so it keeps the settings of our user.js: " + ", ".join(ours) + ". Reset them in about:config.")
        return
    replace(prefs, new)

for what, step in (("Firefox's settings", firefox), ("VS Code", editors), ("Obsidian", obsidian), ("btop", btop), ("our files", files)): attempt(what, step)
