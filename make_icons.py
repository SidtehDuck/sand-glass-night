"""Draw the Sand Glass icons: soft cream shapes with one teal or coral accent, like the mockup.
Small sizes get an object that reads at 22 px, big sizes get a teal folder with the object pressed into it."""
import pathlib, re, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).parent / "data/icons"
DEFS = '''<defs>
<linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf8"/><stop offset="1" stop-color="#e6d9c3"/></linearGradient>
<linearGradient id="t" x1="0" y1="0" x2=".45" y2="1"><stop offset="0" stop-color="#8fd0a6"/><stop offset=".4" stop-color="#49b3ba"/><stop offset="1" stop-color="#3a7fa8"/></linearGradient>
<linearGradient id="r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3ab84"/><stop offset="1" stop-color="#d97955"/></linearGradient>
<linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5c7a7c"/><stop offset="1" stop-color="#2f484c"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b9ea4"/><stop offset="1" stop-color="#2f6d86"/></linearGradient>
<filter id="s" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="1.6" stdDeviation="1.5" flood-color="#1e3c3c" flood-opacity=".38"/></filter></defs>'''
E = 'stroke="#7c6a4c" stroke-opacity=".30" stroke-width="1"'
OBJ = {
 "home":  f'<path d="M14 32v18q0 4 4 4h28q4 0 4-4V32L32 17z" fill="url(#c)" {E}/><path d="M27 54V41q0-3 3-3h4q3 0 3 3v13z" fill="url(#t)"/><path d="M8.500 32.500 29.500 12q2.500-2.300 5 0L55.500 32.500q1.500 2.500-1.200 4-2 .8-3.800-.8L32 18.500 13.500 35.700q-1.800 1.600-3.800.8-2.700-1.500-1.200-4z" fill="url(#r)"/>',
 "desktop": f'<rect x="7" y="11" width="50" height="35" rx="6" fill="url(#c)" {E}/><rect x="11.500" y="15.500" width="41" height="26" rx="3" fill="url(#t)"/><path d="M11.500 33q12-9 22-3t19-2v10.500a3 3 0 0 1-3 3h-35a3 3 0 0 1-3-3z" fill="#fff" opacity=".28"/><path d="M26 46h12l2 7H24z" fill="url(#c)"/><rect x="19" y="52" width="26" height="4" rx="2" fill="url(#c)" {E}/>',
 "documents": f'<path d="M15 12q0-4 4-4h19l12 12v32q0 4-4 4H19q-4 0-4-4z" fill="url(#c)" {E}/><path d="M38 8l12 12H41q-3 0-3-3z" fill="#d8c8ad"/><rect x="22" y="27" width="21" height="4" rx="2" fill="url(#t)"/><rect x="22" y="35" width="21" height="4" rx="2" fill="#b9a88b"/><rect x="22" y="43" width="13" height="4" rx="2" fill="#b9a88b"/>',
 "downloads": f'<path d="M9 38h11l4 6h16l4-6h11v12q0 5-5 5H14q-5 0-5-5z" fill="url(#c)" {E}/><path d="M27 10h10q1.500 0 1.500 1.500V25h7q3 .5 1.200 3L33.500 41q-1.500 1.500-3 0L17.300 28q-1.800-2.500 1.200-3h7V11.500q0-1.500 1.500-1.500z" fill="url(#t)"/>',
 "music": f'<path d="M23 15q0-3 3-3.600l22-4.200q3-.5 3 2.500V44h-6V20.500L29 23.600V50h-6z" fill="url(#c)" {E}/><ellipse cx="20.500" cy="49.500" rx="9" ry="7.200" fill="url(#r)"/><ellipse cx="42.500" cy="43.500" rx="9" ry="7.200" fill="url(#t)"/>',
 "pictures": f'<rect x="7" y="11" width="50" height="42" rx="7" fill="url(#c)" {E}/><rect x="12" y="16" width="40" height="32" rx="3.500" fill="#a9dcd8"/><circle cx="41" cy="25" r="5" fill="url(#r)"/><path d="M12 40l11-12q2-2 4 0l9 9 4-4q2-2 4 0l8 8v3.500a3.500 3.500 0 0 1-3.500 3.500h-33A3.500 3.500 0 0 1 12 44.500z" fill="url(#t)"/>',
 "videos": f'<rect x="6" y="13" width="52" height="38" rx="9" fill="url(#c)" {E}/><rect x="11" y="18" width="42" height="28" rx="5" fill="url(#t)"/><path d="M27 25.500q0-3 2.700-1.600l12 6.500q2 1.500 0 3l-12 6.500q-2.700 1.400-2.700-1.600z" fill="#fffaf0"/>',
 "trash": f'<path d="M15 20h34l-3 32q-.5 5-5.500 5h-17q-5 0-5.500-5z" fill="url(#c)" {E}/><path d="M25 27l1 23M32 27v23M39 27l-1 23" stroke="#b9a88b" stroke-width="3" stroke-linecap="round"/><path d="M26 12q0-4 4-4h4q4 0 4 4" fill="none" stroke="#a89675" stroke-width="3"/><rect x="11" y="12.500" width="42" height="8" rx="4" fill="url(#t)"/>',
 "network": f'<circle cx="32" cy="32" r="23" fill="url(#t)"/><path d="M18 20q7-7 13-4 3 5-3 8-7 2-6 8-6 3-10-1 1-6 6-11zM36 30q8-4 14 2 2 7-5 13-6 4-8-2 1-5-3-8 0-3 2-5zM24 44q6 0 6 8-5-1-6-8z" fill="#fff6e3" opacity=".88"/><ellipse cx="25" cy="17" rx="10" ry="5" fill="#fff" opacity=".28"/>',
 "clock": f'<circle cx="32" cy="32" r="24" fill="url(#t)"/><circle cx="32" cy="32" r="19.500" fill="url(#c)"/><path d="M32 19.500V32l8 5" fill="none" stroke="#3e4a48" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="32" cy="32" r="3" fill="url(#r)"/>',
 "disk": f'<rect x="9" y="12" width="46" height="40" rx="8" fill="url(#c)" {E}/><path d="M9 39h46v5q0 8-8 8H17q-8 0-8-8z" fill="#d9caaf"/><circle cx="46" cy="45.500" r="3.200" fill="url(#t)"/><rect x="16" y="43.500" width="18" height="4" rx="2" fill="#a89675" opacity=".7"/>',
 "usb": f'<rect x="23" y="6" width="18" height="15" rx="3" fill="url(#k)"/><rect x="27" y="11" width="3.500" height="5" fill="#dfeeea"/><rect x="33.500" y="11" width="3.500" height="5" fill="#dfeeea"/><rect x="17" y="19" width="30" height="39" rx="8" fill="url(#c)" {E}/><circle cx="32" cy="46" r="5" fill="url(#t)"/>',
 "phone": f'<rect x="17" y="5" width="30" height="54" rx="8" fill="url(#k)"/><rect x="20.500" y="10" width="23" height="44" rx="4.500" fill="url(#t)"/><path d="M20.500 30q12-10 23-4v-11.500a4.500 4.500 0 0 0-4.500-4.500H25a4.500 4.500 0 0 0-4.500 4.500z" fill="#fff" opacity=".3"/>',
}
def folder(emblem=""):
    mark = f'<g transform="translate(19.500 25.500) scale(.40)" filter="url(#s)">{OBJ[emblem]}</g>' if emblem else ""
    return ('<g filter="url(#s)"><path d="M6 17q0-5 5-5h12q3 0 5 2.200l2.500 2.800H53q5 0 5 5v24q0 5-5 5H11q-5 0-5-5z" fill="url(#b)"/>'
            '<rect x="10" y="20" width="44" height="22" rx="3" fill="#fbf4e6"/>'
            '<path d="M6 28q0-4 4-4h44q4 0 4 4v19q0 6-6 6H12q-6 0-6-6z" fill="url(#t)"/>'
            '<path d="M7 28.500q0-3.500 3.500-3.500h43q3.500 0 3.500 3.500" fill="none" stroke="#fff" stroke-opacity=".65" stroke-width="1.200"/></g>') + mark
def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{DEFS}{body}</svg>'
NAMES = {  # icon names -> (object, has a folder form)
 "user-home folder-home go-home": ("home", 1), "user-desktop folder-desktop": ("desktop", 1), "folder-documents folder-text": ("documents", 1),
 "folder-download folder-downloads": ("downloads", 1), "folder-music folder-sound": ("music", 1), "folder-pictures folder-image folder-images": ("pictures", 1),
 "folder-video folder-videos": ("videos", 1), "folder-network folder-remote folder-html": ("network", 1), "folder-recent folder-open-recent": ("clock", 1),
 "user-trash user-trash-full trash-empty": ("trash", 0), "network-workgroup network-server": ("network", 0), "document-open-recent view-history": ("clock", 0),
 "drive-harddisk drive-harddisk-root drive-harddisk-ieee1394 drive-harddisk-encrypted": ("disk", 0),
 "drive-removable-media drive-removable-media-usb drive-removable-media-usb-pendrive": ("usb", 0), "smartphone phone multimedia-player": ("phone", 0) }
# Folder colours, for KDE's "folder colour" row: (light, middle, dark) of the front, then the back.
TINTS = { "red": ("#f0a08e", "#d9685c", "#a94450", "#93404a"), "orange": ("#f7c08a", "#e58f52", "#b9623e", "#a0573b"), "yellow": ("#f6e2a0", "#e3bb5a", "#b88a3c", "#a07a3a"),
 "green": ("#b5dc9a", "#6cb57d", "#3f8468", "#3b7560"), "cyan": ("#a6ece0", "#52c8cc", "#3594ab", "#33829a"), "blue": ("#9cc6ea", "#5490cc", "#3b62a0", "#39588a"),
 "violet": ("#c9b8ee", "#9280d0", "#65559f", "#5a4d8a"), "magenta": ("#f0b0d0", "#d070a4", "#96487c", "#83426d"), "brown": ("#d8bd9c", "#a88460", "#75583f", "#665040"),
 "grey": ("#c8d2d0", "#8fa09e", "#61706f", "#566463"), "black": ("#5f7274", "#3b4a4c", "#222e30", "#1c2628") }
def tinted(name):
    light, middle, dark, back = TINTS[name]
    return (svg(folder()).replace("#8fd0a6", light).replace("#49b3ba", middle).replace("#3a7fa8", dark).replace("#4b9ea4", middle).replace("#2f6d86", back))
# Tool bar symbols: round, even strokes on a 22 px grid. Plain SVG, so KDE gives them the text colour.
LINE = {
 "go-previous go-previous-view": "M13.200 5.300 7.500 11l5.700 5.700", "go-next go-next-view": "M8.800 5.300 14.500 11l-5.700 5.700", "go-up": "M5.300 13.200 11 7.500l5.700 5.700", "go-down": "M5.300 8.800 11 14.500l5.700-5.700",
 "edit-find search system-search": "M9.700 15.200a5.500 5.500 0 1 0 0-11 5.500 5.500 0 0 0 0 11zM13.800 13.800 18 18", "application-menu open-menu-symbolic": "M4 6.200h14M4 11h14M4 15.800h14",
 "view-refresh": "M17.200 11a6.200 6.200 0 1 1-2-4.500M17.400 3.800v3.500h-3.500", "dialog-ok-apply dialog-ok checkmark": "M4.500 11.500 9 16l8.500-9.500",
 "view-list-icons view-grid": "M4.500 6q0-1.500 1.500-1.500h1.700q1.500 0 1.500 1.500v1.700q0 1.500-1.500 1.500H6q-1.500 0-1.500-1.500zM12.800 6q0-1.500 1.500-1.500H16q1.500 0 1.500 1.500v1.700q0 1.500-1.500 1.500h-1.700q-1.500 0-1.500-1.500zM4.500 14.300q0-1.500 1.500-1.500h1.700q1.500 0 1.500 1.500V16q0 1.500-1.500 1.500H6q-1.500 0-1.500-1.500zM12.800 14.300q0-1.500 1.500-1.500H16q1.500 0 1.500 1.500V16q0 1.500-1.500 1.500h-1.700q-1.500 0-1.500-1.500z",
 "view-list-details view-list-text": "M4.500 6h.01M8.500 6h9M4.500 11h.01M8.500 11h9M4.500 16h.01M8.500 16h9", "view-list-tree": "M4.500 5.500h7M8 11h9.500M8 16.500h9.500M5 5.500V15q0 1.500 1.500 1.500H8M5 11h3",
 "view-split-left-right view-split-left-right-symbolic view-left-new view-right-new": "M4 6.500Q4 4.500 6 4.500h10q2 0 2 2v9q0 2-2 2H6q-2 0-2-2zM11 4.500v13" }
def line(path): return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 22 22" width="22" height="22"><defs><style id="current-color-scheme" type="text/css">.ColorScheme-Text{{color:#d6e5e1;}}</style></defs>'
    f'<path class="ColorScheme-Text" d="{path}" fill="none" stroke="currentColor" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round"/></svg>')
DUCK = '''<g><path d="M20 44c-7-1-10.500-7-8.500-14.500.3-1.300 1.700-1.400 2.500-.4 3 3.600 7 4.600 11.500 3.400 2.300-.6 3-1.900 2.300-3.700C24.500 21 28.500 11 38 11c8 0 13 6 13 12.500 0 4-1.800 6.800-3.700 9 3 2.600 3.700 6 2.200 9.500-2.500 5.600-9 7-16 7-5.500 0-9.500-.8-13.500-5z" fill="url(#d1)"/>
<path d="M20 44c-7-1-10.500-7-8.500-14.500 2 6.500 8.500 10 17 9.500 8-.5 16-3 21 3-2.500 5.600-9 7-16 7-5.500 0-9.500-.8-13.500-5z" fill="#c9772f" opacity=".30"/>
<path d="M24 38.500c4-3.200 11-3.600 15-.6-1.500 4.600-10.500 6.400-15 .6z" fill="#fff3c0" opacity=".75"/>
<path d="M49.500 21c3.500-.8 8 .2 9.300 2.300.6 1-.2 2-1.400 2.300-3 .9-6.400 2-9.400.3-1.800-1.200-1-4.300 1.500-4.900z" fill="url(#d2)"/><path d="M48.500 24.600c3 .7 6.500.2 9.900-1" stroke="#9c3f22" stroke-opacity=".55" stroke-width=".9" fill="none"/>
<ellipse cx="42.500" cy="20.500" rx="2.300" ry="2.900" fill="#1c2b2e"/><circle cx="43.300" cy="19.300" r=".95" fill="#fff"/><ellipse cx="35" cy="15.500" rx="5" ry="2.800" fill="#fff" opacity=".55" transform="rotate(-24 35 15.500)"/></g>'''
DUCK_DEFS = '''<linearGradient id="d1" x1=".2" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#fff2a8"/><stop offset=".45" stop-color="#fbd04f"/><stop offset="1" stop-color="#eba23a"/></linearGradient><linearGradient id="d2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9d62"/><stop offset="1" stop-color="#dd5f33"/></linearGradient>'''
# The start button: just a white duck, no tile around it.
ORB = '''<defs><linearGradient id="o3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dcefeb"/></linearGradient></defs>''' + "".join(f'<g transform="translate(4.500 {y}) scale(2.300)" fill="{c}" opacity="{o}">' + re.search(r"<path.*?/>", (ROOT.parent.parent / "glyphs/lines/duck.svg").read_text())[0] + "</g>" for y, c, o in ((5.200, "#0b2528", .28), (3.600, "url(#o3)", 1)))
# Vesktop's tray icon, in the white of the line icons next to it. It takes pictures from ~/.config/vesktop/userAssets.
def tray(unread):
    mark = re.search(r"<path.*?/>", (ROOT.parent.parent / "glyphs/brands/discord.svg").read_text())[0]
    hole = '<mask id="m"><rect width="64" height="64" fill="#fff"/><circle cx="51" cy="14" r="14.500" fill="#000"/></mask>' if unread else ""
    dot = '<circle cx="51" cy="14" r="10.500" fill="#ec967a"/>' if unread else ""
    text = f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">{hole}<g {"mask='url(#m)'" if unread else ""}><g transform="translate(1 1) scale(2.583)" fill="#dcebe8">{mark}</g></g>{dot}</svg>'
    to = ROOT.parent.parent / "desktop/vesktop" / ("trayUnread" if unread else "tray")
    to.write_bytes(subprocess.run(["rsvg-convert"], input=text.encode(), capture_output=True, check=True).stdout)
tray(False); tray(True)
FACE = '''<defs>''' + DUCK_DEFS + '''<linearGradient id="f1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd9d3"/><stop offset="1" stop-color="#2c7f92"/></linearGradient></defs><rect width="64" height="64" fill="url(#f1)"/><g transform="translate(1 6)">''' + DUCK + '''</g><path d="M0 51q8-4 16-1t16 0 16 0 16-1v15H0z" fill="#1d6277" opacity=".85"/>'''
# Vesktop: a cream speech bubble with a friendly face, on a pebble in Discord's colour.
CHAT = DEFS.replace("</defs>", '''<linearGradient id="v1" x1=".1" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#b7bdff"/><stop offset=".45" stop-color="#5d66ea"/><stop offset="1" stop-color="#3a39a8"/></linearGradient><linearGradient id="v2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".50"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>''') + '''<g filter="url(#s)"><rect x="4" y="3" width="56" height="56" rx="17" fill="url(#v1)"/></g>
<path d="M5 24V20Q5 4 21 4h22q16 0 16 16v1Q46 14 32 17T5 24z" fill="url(#v2)"/><rect x="4.700" y="3.700" width="54.600" height="54.600" rx="16.300" fill="none" stroke="#e2fff7" stroke-opacity=".45" stroke-width="1.300"/>
<g filter="url(#s)"><path d="M23 16h18q10 0 10 10v7q0 10-10 10H31l-8.300 7.200q-1.700 1.300-1.700-.9V43Q13 42 13 33v-7q0-10 10-10z" fill="url(#c)"/></g>
<ellipse cx="25.500" cy="28.500" rx="3.200" ry="4" fill="#3a39a8"/><ellipse cx="38.500" cy="28.500" rx="3.200" ry="4" fill="#3a39a8"/><path d="M27 36q5 3.200 10 0" fill="none" stroke="url(#r)" stroke-width="2.600" stroke-linecap="round"/>'''
SMALL, BIG = (16, 22, 24), (32, 48, 64, 96, 128, 256)
jobs = {}   # (size, picture) -> names
for names, (obj, has_folder) in NAMES.items():
    for z in SMALL: jobs.setdefault((z, svg(f'<g filter="url(#s)">{OBJ[obj]}</g>')), []).extend(names.split())
    for z in BIG: jobs.setdefault((z, svg(folder(obj) if has_folder else f'<g filter="url(#s)">{OBJ[obj]}</g>')), []).extend(names.split())
for z in SMALL + BIG: jobs[(z, svg(folder()))] = "folder inode-directory folder-open folder-publicshare folder-templates folder-games folder-cloud folder-favorites".split()
for z in SMALL + BIG:
    for tint in TINTS: jobs[(z, tinted(tint))] = [f"folder-{tint}"]
    jobs[(z, svg("").replace(DEFS, ORB))] = ["sand-glass-start"]
    jobs[(z, svg("").replace(DEFS, FACE))] = ["sand-glass-duck"]
    jobs[(z, svg("").replace(DEFS, CHAT))] = ["vesktop", "dev.vencord.Vesktop"]
day = ROOT / "SandGlass"; shutil.rmtree(day, ignore_errors=True)
def draw(job):
    (z, picture), names = job
    data = subprocess.run(["rsvg-convert", "-w", str(z), "-h", str(z)], input=picture.encode(), capture_output=True, check=True).stdout
    d = day / f"places/{z}"; d.mkdir(parents=True, exist_ok=True)
    for n in names: (d / f"{n}.png").write_bytes(data)
with ThreadPoolExecutor(8) as pool: list(pool.map(draw, jobs.items()))
(day / "actions/22").mkdir(parents=True, exist_ok=True)
for names, path in LINE.items():
    for n in names.split(): (day / f"actions/22/{n}.svg").write_text(line(path))
import make_app_icons
make_app_icons.main(day)
night = ROOT / "SandGlassNight"; shutil.rmtree(night, ignore_errors=True); shutil.copytree(day, night, symlinks=True)
for folder_, parent, label in ((day, "breeze", "Sand Glass"), (night, "breeze-dark", "Sand Glass Night")):
    sizes = SMALL + BIG
    (folder_ / "index.theme").write_text(f"[Icon Theme]\nName={label}\nInherits={parent},hicolor\nDirectories=" + ",".join(f"places/{z}" for z in sizes) + ",actions/22,apps/scalable,mimetypes/scalable\nFollowsColorScheme=true\n\n"
        + "".join(f"[places/{z}]\nSize={z}\nType=" + ("Fixed" if z < 256 else "Scalable\nMinSize=140\nMaxSize=512") + "\nContext=Places\n\n" for z in sizes) + "[actions/22]\nSize=22\nType=Scalable\nMinSize=16\nMaxSize=48\nContext=Actions\n\n" + "\n".join(f"[{d}/scalable]\nSize=64\nType=Scalable\nMinSize=8\nMaxSize=512\nContext={c}\n" for d, c in (("apps", "Applications"), ("mimetypes", "MimeTypes"))))
