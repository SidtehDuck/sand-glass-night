"""Icons for apps, settings and file types: python3 make_app_icons.py [LUCIDE_ICONS SIMPLE_ICONS]
Apps and settings are cream glyphs on a pebble of coloured glass, files are a sheet of paper with a coloured foot.
One SVG each, without filters (Qt's SVG ignores them). With the two folders given, the glyphs used are copied to glyphs/ first."""
import pathlib, re, shutil, sys
HERE = pathlib.Path(__file__).parent; GLYPHS = HERE / "glyphs"; BREEZE = pathlib.Path("/usr/share/icons/breeze-dark")
SOURCES = {"": pathlib.Path(sys.argv[1]), "@": pathlib.Path(sys.argv[2])} if len(sys.argv) > 2 else {}
# light, middle, deep. People find an app by its colour first, so every app has its own: the brand's where there is one.
# The gloss, the glyphs and the shape hold the set together, not the hue.
TINT = dict(teal=("#8fdcd0", "#43a9b6", "#2a6a8e"), sea=("#8cc6e6", "#4a8fc0", "#2c5486"), sand=("#f6dfa6", "#dcab5c", "#a8743a"), coral=("#f8bd9d", "#e07f5e", "#a84c42"),
            moss=("#b4dfa6", "#5fa980", "#2f6e62"), stone=("#8fa9a8", "#4f6d6e", "#263f43"), dusk=("#cbbce6", "#8a7dbd", "#4e4a86"),
            red=("#ff9d8c", "#e5403c", "#9c1f33"), flame=("#ffd970", "#ff7b33", "#c22e5e"), orange=("#ffc98a", "#f58a2a", "#c25312"), yellow=("#fff0a0", "#f5c62f", "#c98a16"), lime=("#dff29a", "#9ccc3c", "#5a8f26"),
            green=("#a8ecb0", "#35b565", "#14724f"), cyan=("#a9f2f2", "#22b8cf", "#127a9c"), azure=("#a3d2ff", "#2f86ea", "#1c4fae"), indigo=("#b7bdff", "#5d66ea", "#3a39a8"), violet=("#dcb8ff", "#9450e0", "#5a2a9e"), pink=("#ffc0dc", "#e8579a", "#a62a70"),
            ink=("#5b6b74", "#222d35", "#0b1218"), paper=("#ffffff", "#f2ede2", "#d3cab8"))
# name(s) = glyph tint. "@x" is a brand glyph from Simple Icons, "x" a Lucide one.
APPS = """
firefox org.mozilla.firefox = @firefoxbrowser flame
brave-desktop brave brave-browser = @brave paper/orange
zen-browser zen = @zenbrowser paper/ink
helium-browser helium = @helium cyan
discord com.discordapp.Discord = @discord indigo
signal-desktop signal = @signal azure
steam = @steam ink
com.heroicgameslauncher.hgl heroic = @heroicgameslauncher paper/violet
net.runelite.RuneLite runelite = swords yellow
com.obsproject.Studio obs = @obsstudio ink
vlc = @vlcmediaplayer orange
mpv = @mpv ink/violet
mpc-qt = clapperboard cyan
obsidian = @obsidian violet
logseq = @logseq ink/green
gimp org.gimp.GIMP = @gimp paper/coral
davinci-resolve DV_Resolve = @davinciresolve ink/coral
davinci-resolve-panels-setup = sliders-vertical stone
blackmagicraw-player = film stone
blackmagicraw-speedtest = gauge stone
fr.handbrake.ghb handbrake = clapperboard lime
visual-studio-code code vscode com.visualstudio.code = code azure
vscodium codium = @vscodium cyan
gvim vim = @vim green
nvim neovim = @neovim ink/lime
claude-desktop com.anthropic.Claude = @claude coral
unsloth-studio = brain lime
jan = bot yellow
localsend = send teal
anydesk = @anydesk red
qbittorrent = @qbittorrent paper/azure
nvidia-settings = @nvidia green
endeavouros-icon endeavouros = @endeavouros violet
java27-openjdk = @openjdk paper/red
CMakeSetup = @cmake paper/azure
assistant qdbusviewer qv4l2 qvidcap designer linguist = @qt green
libreoffice-startcenter = @libreoffice paper/ink
libreoffice-writer = @libreofficewriter azure
libreoffice-calc = @libreofficecalc green
libreoffice-impress = @libreofficeimpress orange
libreoffice-draw = @libreofficedraw yellow
libreoffice-base = @libreofficebase violet
libreoffice-math = @libreofficemath red
org.kde.dolphin system-file-manager org.gnome.Nautilus = folder-open teal
utilities-terminal konsole org.kde.konsole = square-terminal ink/lime
xterm-color_48x48 xterm = square-terminal ink
kate org.kde.kate = feather pink
kwrite org.kde.kwrite accessories-text-editor = pencil-line yellow
okular org.kde.okular = book-open red
gwenview org.kde.gwenview org.gnome.Loupe viewnior = image cyan
digikam = camera pink
showfoto = aperture violet
spectacle org.kde.spectacle accessories-screenshot-tool = scan paper/azure
ark org.kde.ark org.gnome.FileRoller utilities-file-archiver = archive sand
accessories-calculator kcalc org.kde.kcalc = calculator paper/orange
accessories-character-map = type stone
kcolorchooser color-picker-app = pipette dusk
utilities-system-monitor org.kde.plasma-systemmonitor = activity green
yazi = folder-tree yellow
btop htop = chart-column-big ink/cyan
hwinfo hwloc yast-hwinfo = cpu stone
utilities-log-viewer = scroll-text stone
utilities-energy-monitor = battery-charging lime
partitionmanager = hard-drive stone
kdeconnect = smartphone lime
smartphone = smartphone sea
kvantum = palette pink
org.pulseaudio.pavucontrol = volume-2 orange
de.haeckerfelix.Shortwave = radio red
org.gnome.Meld = git-compare paper/green
firewall-config = brick-wall-shield red
stoken-gui kwalletmanager kwalletmanager5 = key-round yellow
blueman = bluetooth azure
blueman-device = bluetooth azure
system-software-install system-software-update = package-plus green
kmenuedit = list teal
systemsettings org.kde.systemsettings preferences-system preferences-desktop preferences = settings paper/stone
help-browser system-help khelpcenter = circle-help azure
system-run krunner plasma-search = search indigo
klipper = clipboard-list sand
org.kde.kontact = mail azure
applications-all = layout-grid teal
applications-games = gamepad-2 red
applications-graphics = brush pink
applications-internet = globe sea
applications-multimedia = play violet
applications-office = briefcase sand
applications-development = code green
applications-system = settings-2 stone
applications-utilities applications-accessories = wrench stone
applications-education = graduation-cap sand
applications-science = flask-conical lime
applications-other applications-toys = puzzle indigo
applications-engineering = drafting-compass stone
"""
# Settings by the end of their name; the first that fits.
SETTINGS = """
bluetooth = bluetooth azure
accessibility = accessibility indigo
activities = orbit violet
animations|launch-feedback|effects = sparkles yellow
baloo|search = search paper/azure
theme-global|theme$|kde-connect-x = palette pink
plasma-theme|plasma$ = @kdeplasma azure
theme-applications|gtk-config = app-window teal
theme-windowdecorations = app-window-mac cyan
display-color|desktop-color = swatch-book red
cursors = mouse-pointer-2 ink
default-applications = badge-check green
display-randr|desktop-display|virtual$ = monitor cyan
emoticons = smile yellow
feedback = message-square-heart pink
filetype-association = file-cog sand
font = type paper/ink
gaming = gamepad-2 red
screenedges = square-dashed teal
gestures-touch = hand coral
desktop-icons = shapes orange
keyboard-shortcut|web-browser-shortcuts = command ink
keyboard = keyboard stone
locale = languages green
menu-edit = list teal
mouse = mouse stone
multimedia = play violet
notification = bell orange
peripherals|devices-tree = plug stone
screensaver|splash = image dusk
sound|text-to-speech = volume-2 pink
tablet = pen-tool stone
touchpad = touchpad stone
touchscreen = pointer coral
thunderbolt = zap sand
user-password|cryptography = key-round yellow
desktop-user|system-users|user-sudo = users indigo
wallpaper = wallpaper teal
devices-cpu|performance = cpu stone
devices-printer = printer paper/stone
scanner = scan-line stone
online-accounts = at-sign azure
security-firewall = brick-wall-shield red
security = shield green
smart-status = heart-pulse moss
backup = history moss
disks|removable-media|drive-optical-check = hard-drive sand
system-linux = @linux stone
system-login|startup = log-in moss
lock-screen = lock sand
network-proxy = waypoints sea
network-vpn = shield-check sea
ethernet|dsl = ethernet-port sea
network-server|iscsi|ldap|nis|ntp|remote = server stone
network-share|network-sharing = share-2 sea
network = wifi cyan
power-management = battery-charging lime
services = cog stone
system-time = clock paper/red
windows = app-window teal
tabs|tabbox = gallery-horizontal-end teal
virtualization = box stone
web-browser = globe azure
kde-connect = smartphone sea
document = file-text sand
git = @git coral
log|releasenotes = scroll-text stone
plugin = puzzle dusk
filter = funnel stone
navigation|scroll = move stone
other = ellipsis stone
"""
EXTRA_SETTINGS = "drive-removable-media-x preferences-removable-media"
# File types: first rule that fits the name.
FILES = """
python = @python azure
rust = @rust orange
x-go$ = @go sea
kotlin = @kotlin dusk
lua = @lua sea
ruby = @ruby coral
php = @php dusk
haskell|scala|nim|pascal|adasrc|tcl|gdscript|troff|lilypond = code stone
c.*src|c.*hdr|csharp|objc = braces sea
java-|x-java$|java-source|x-java-|x-jar = coffee coral
javascript = @javascript yellow
json|toml|yaml = braces sand
css|scss|sass = @css azure
xhtml|html = @html5 orange
qml|designer = @qt moss
markdown|readme|wiki = @markdown stone
cmake|makefile|install|build = hammer stone
patch|diff = git-compare moss
dockerfile|docker = @docker sea
sql|database|kexi|^application-x-sqlite = database dusk
shellscript|x-script|executable-script|perl|awk|m4 = square-terminal ink
ms-dos-executable|msdownload|x-executable|sharedlib|x-object|x-core|x-ms- = cog stone
appimage|x-deb|rpm|xpinstall|xz-pkg|android-package|package-x|extension = package sand
desktop$ = rocket indigo
xml|xsl|dtd|rdf|sgml|rss|opml|atom = code moss
pdf|postscript|dvi|djvu = file-text red
epub|fictionbook|chm|mobi|comic = book sand
bittorrent|partial-download|kgetlist|nzb = download sea
iso|cd-image|cda|k3b|cue|diskimage|disk|x-toast|it87 = disc-3 stone
zip|tar|rar|7z|archive|compress|gzip|bzip|lzma|lzop|lha|arj|x-ar|x-ace|x-arc|cpio|zoo|binhex|macbinary|x-pak = archive sand
rom$|blender = box coral
font = type dusk
spreadsheet|excel|csv|gnumeric|quattro|x-siag|sheet = sheet green
presentation|powerpoint|x-kpresenter = presentation orange
formula|mathml|math = sigma stone
subrip|subviewer|srt|ssa|vtt|microdvd|mpsub|sami = captions stone
drawing|illustrator|svg|visio|xfig|emf|wmf|sif|kontour = pen-tool dusk
^image|photoshop|krita|xcf|dicom = image cyan
^video|^application-x-kdenlive|flash|mplayer|ogg$ = film violet
^audio|podcast|audacity|midi = music pink
certificate|cert|pkcs|pkix|pem-key|pgp|signature|encrypted = shield-check moss
calendar = calendar-days coral
vcard = contact sea
message|rfc822|outlook = mail sea
uri|url|smb = link sea
log|changelog = scroll-text stone
trash = trash-2 stone
word|writer|text-template|libreoffice-(oasis-)?(text|master)|rtf|abiword|msonenote|lyx|x-tex|bibtex|texinfo|web-template = file-text azure
theme|plasma = palette dusk
openvpn|vpn = shield-check sea
zerosize|none = file stone
^text = text-align-start stone
"""
def rules(text):
    for row in text.strip().splitlines():
        names, right = row.split(" = "); glyph, tint = right.split(); yield names, glyph, tint

used = {}
def glyph(name, colour, x, y, size, thin):
    """The drawing of a glyph, centred in a box. Lines are thicker than Lucide's, to read at 22 px."""
    brand = name.startswith("@"); file = GLYPHS / ("brands" if brand else "lines") / (name.lstrip("@") + ".svg")
    if SOURCES and name not in used:
        file.parent.mkdir(parents=True, exist_ok=True); shutil.copy(SOURCES["@" if brand else ""] / file.name, file)
    if name not in used:
        used[name] = re.sub(r"\s+", " ", re.sub(r"<title>.*?</title>|<!--.*?-->", "", re.search(r"<svg[^>]*>(.*)</svg>", file.read_text(), re.S)[1], flags=re.S)).strip()
    how = f'fill="{colour}"' if brand else f'fill="none" stroke="{colour}" stroke-width="{thin}" stroke-linecap="round" stroke-linejoin="round"'
    return f'<g transform="translate({x} {y}) scale({size / 24:.4f})" {how}>{used[name]}</g>'
def both(name, shade, x, y, size, thin, paint="url(#g)", drop=1.3):
    return f'<g opacity=".34">{glyph(name, shade, x, y + drop, size, thin)}</g>' + glyph(name, paint, x, y, size, thin)

def pebble(name, tint):
    tile, _, ink = tint.partition("/"); light, middle, deep = TINT[tile]; brand = name.startswith("@"); size = 32 if brand else 34
    top, low = (TINT[ink][1], TINT[ink][2]) if ink and tile == "paper" else TINT[ink][:2] if ink else ("#fffdf8", "#eee3d0")
    gloss, rim, shade = (.9, "#7c6a4c", ("#7c6a4c", ".20")) if tile == "paper" else (.26 if tile == "ink" else .46, "#fff", ("#0b2528", ".34"))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64"><defs><linearGradient id="v" x1=".1" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="{light}"/><stop offset=".45" stop-color="{middle}"/><stop offset="1" stop-color="{deep}"/></linearGradient><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{gloss}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="24"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{low}"/></linearGradient></defs><rect x="4" y="6" width="56" height="56" rx="17" opacity=".10"/><rect x="4" y="4.500" width="56" height="56" rx="17" opacity=".16"/><rect x="4" y="3" width="56" height="56" rx="17" fill="url(#v)"/><path d="M5 24V20Q5 4 21 4h22q16 0 16 16v1Q46 14 32 17T5 24z" fill="url(#s)"/><rect x="4.700" y="3.700" width="54.600" height="54.600" rx="16.300" fill="none" stroke="{rim}" stroke-opacity=".34" stroke-width="1.300"/>{both(name, shade[0], 32 - size / 2, 31 - size / 2, size, 2.5).replace('opacity=".34"', f'opacity="{shade[1]}"', 1)}</svg>'''

def paper(name, tint):
    light, middle, deep = TINT[tint]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64"><defs><linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf8"/><stop offset="1" stop-color="#e6d9c3"/></linearGradient><linearGradient id="v" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="{middle}"/><stop offset="1" stop-color="{deep}"/></linearGradient><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="8" y2="24"><stop offset="0" stop-color="{middle}"/><stop offset="1" stop-color="{deep}"/></linearGradient></defs><path d="M11 12q0-7 7-7h20l15 15v36q0 7-7 7H18q-7 0-7-7z" opacity=".10"/><path d="M11 10.500q0-7 7-7h20l15 15v36q0 7-7 7H18q-7 0-7-7z" opacity=".16"/><path d="M11 9q0-7 7-7h20l15 15v36q0 7-7 7H18q-7 0-7-7z" fill="url(#c)"/><path d="M11 53h42q0 7-7 7H18q-7 0-7-7z" fill="url(#v)"/><path d="M38 2l15 15H43q-5 0-5-5z" fill="#cdbc9f"/><path d="M38 2l15 15H43q-5 0-5-5z" fill="{light}" opacity=".45"/>{both(name, "#7c6a4c", 19, 22, 26, 2.5, drop=.8).replace('opacity=".34"', 'opacity=".16"', 1)}</svg>'''

def names_in(folder):
    return sorted({re.sub(r"\.(svg|svgz|png)$", "", f.name) for f in (BREEZE / folder).glob("*/*") if f.suffix in (".svg", ".png", ".svgz")} | {re.sub(r"\.(svg|png)$", "", f.name) for f in (BREEZE / folder).glob("*.svg")})

def main(theme):
    for sub in ("apps", "mimetypes"): shutil.rmtree(theme / sub, ignore_errors=True)
    apps, mimes = theme / "apps/scalable", theme / "mimetypes/scalable"; apps.mkdir(parents=True); mimes.mkdir(parents=True)
    done = set()
    def put(folder, name, first, text):
        if name in done: return
        done.add(name); to = folder / f"{name}.svg"
        if first and first != name: to.symlink_to(f"{first}.svg")
        else: to.write_text(text)
    for names, g, tint in rules(APPS):
        names = names.split()
        for n in names: put(apps, n, names[0], pebble(g, tint))
    missing = []
    table = [(re.compile(p), g, t) for p, g, t in rules(SETTINGS)]; made = {}
    for n in [x for x in names_in("preferences") + names_in("apps") if re.match(r"preferences-|system-lock-screen$", x) and not x.endswith("-symbolic")] + EXTRA_SETTINGS.split():
        hit = next(((g, t) for p, g, t in table if p.search(n.removeprefix("preferences-"))), None)
        if not hit: missing.append(n); continue
        put(apps, n, made.setdefault(hit, n), pebble(*hit))
    table = [(re.compile(p), g, t) for p, g, t in rules(FILES)]; made = {}
    for n in names_in("mimetypes"):
        if n == "inode-directory" or n.endswith("-symbolic"): continue
        hit = next(((g, t) for p, g, t in table if p.search(n)), None) or ("file", "stone")
        put(mimes, n, made.setdefault(hit, n), paper(*hit))
    # The tray asks for NAME-symbolic. Qt would rather take our coloured NAME than Breeze's line drawing, so those come along.
    lines = theme / "actions/22"; lines.mkdir(parents=True, exist_ok=True); ours = done | {f.stem for f in theme.glob("places/*/*.png")}
    for size in ("22", "24", "16", "symbolic"):
        for f in sorted(BREEZE.glob(f"*/{size}/*-symbolic.svg")):
            if f.stem.removesuffix("-symbolic") in ours and not (lines / f.name).exists(): shutil.copy(f, lines / f.name)
    # KDE takes any unknown audio-*, video-* ... for a file type (audio-volume-high became a sheet of music), so Breeze's own come along too.
    for part in ("actions", "status", "devices", "applets"):
        for size in ("22", "24", "16"):
            for f in sorted((BREEZE / part / size).glob("*.svg")):
                if re.match(r"(audio|video|image|text|font|package|application)-", f.name) and f.stem not in ours and not (lines / f.name).exists(): shutil.copy(f, lines / f.name)
    print(len(done), "names,", len(used), "glyphs; still Breeze:", " ".join(missing) or "none")
if __name__ == "__main__":
    for t in ("SandGlass", "SandGlassNight"): main(HERE / "data/icons" / t)
