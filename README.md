# Sand Glass Night

A dark take on the [Oxygen Labs mockups](https://filipfila.wordpress.com/2026/12/20/oxygen-labs-new-experiments-with-styling/) for KDE Plasma 6. Theirs are beige sand and teal glass by day; this is the same beach at night, wet stone instead of dry sand, with every colour taken from the wallpaper.

**New in 1.2: [any colour](#any-colour).** What came when is in the [release notes](RELEASES.md).

Glass windows with refraction, tabs that flow into the page, pearls for knobs and window buttons, its own icons, cursors, start menu and task bar, and matching styles for the apps around it. Not affiliated with KDE or Oxygen Labs.

![Stock KDE Plasma on the left, Sand Glass Night on the right](docs/before-after.png)

Left: Plasma as it comes. Right: the same windows with this.

![Desktop, with the optional clock](docs/clean.png)
![Terminal apps](docs/terminals.png)
![Dolphin and System Settings](docs/apps.png)
![Start menu](docs/menu.png)

This is not a set of dotfiles. Two parts are compiled against the installed Plasma, because no theme format can do them:

| Part | What it does |
|---|---|
| `patches/`, `build/` | Union, Plasma's style engine, with a patched widget plugin: glass windows, the stone sheet, flowing tabs |
| `kwin-glass/` | a KWin effect (blur with a lens at the rim) and the title bar |
| `style-night/` | the Union theme, generated from `style/` |
| `data/` | icons, cursors, Plasma theme, editor colours. Generated |
| `menu/` | the start menu, a fork of Kickoff |
| `clock/` | the clock for the wallpaper, a Plasma widget |
| `todo/` | an extra: a to-do list for the wallpaper, not installed by default |
| `board/` | an extra: a whole screen with clock, tasks by project and system load, not installed by default |
| `desktop/` | Firefox, Vesktop, Konsole, Kate, VS Code, VSCodium, Obsidian, mpv, Claude Code, btop, cava, fastfetch, nvim, yazi, lazygit, and the scripts that switch it all on |

## What it needs
- **Plasma 6.8.4 on Wayland, with Union.** The patches are written for exactly this version. `build.sh` tries others and says so if a patch does not fit.
- To build: `git cmake extra-cmake-modules`, a C++23 compiler, and the development files of Qt 6, KWin, KDecoration, KWindowSystem, KConfig, Union and the Vulkan headers.
- To install: `python3`, ImageMagick (`magick`). To draw the artwork again also `python-numpy`, `librsvg` and Breeze's icons.

Only tested on Arch (EndeavourOS). Other distributions with the same Plasma should work, but nobody has tried.

## Install
On Arch, with Plasma 6.8.4:
```sh
sudo pacman -S --needed base-devel git cmake extra-cmake-modules vulkan-headers kwin kdecoration union imagemagick python
git clone https://github.com/SidtehDuck/sand-glass-night.git
cd sand-glass-night
./build.sh                      # compile, about a minute
./install                       # or: ./install --no-apps
```
Log out and in. Your look from before is saved first; `./uninstall` and another login bring it back.

`./install` also styles the applications listed above. `./install --no-apps` leaves the settings of all of them alone and does only the desktop: windows, icons, cursors, colours, font, start menu. The choice is remembered for the next `./install`; `--apps` adds the styles after all. To take away app styles that are already there, use `./uninstall`, then install again. `./install PICTURE` uses another wallpaper than the one in here for the lock screen and Firefox.

### Any colour
The theme comes in the teal of its wallpaper. `./tint` paints all of it in another colour: glass, stone, buttons, title bars, panel, start menu, folders, cursors, widgets, Plasma's accent and the app styles.

![The same window in teal, neutral, violet and red](docs/tints.png)
```sh
./tint neutral           # clear grey glass that goes with every wallpaper
./tint wallpaper         # the main colour of your wallpaper; it lists the others too: ./tint wallpaper 2
./tint "#8a63c9"         # any colour; or a picture file
./tint wallpaper 1 2     # glass in its first colour; switches, sliders and folders in its second
./tint "#409ba4" "#d9a441"   # the same with two colours of your own
./tint accent            # Plasma's accent colour
./tint auto on           # after `wallpaper` or `accent`: follow it by itself from now on
./tint reset             # back to teal
```
| | |
|---|---|
| ![Teal glass, amber accents](docs/tints/teal-amber.jpg) Two colours of the wallpaper. Art: [Simon Stålenhag](https://www.simonstalenhag.se), *The Electric State* | ![Navy glass, red accents](docs/tints/navy-red.jpg) Two colours, the other way round. Art: Evangelion Unit-01, artist unknown to us |
| ![Green glass over a mountain road, terminals and clock](docs/tints/road-terminals.jpg) `./tint "#7f9a5a"`. Photo: SidtehDuck, Anini | ![Grey glass over snow, terminals and clock](docs/tints/peak-terminals.jpg) `./tint neutral`. Photo: SidtehDuck, Friendship Peak |
| ![The start menu in green](docs/tints/road-menu.jpg) The start menu in the same green | ![The start menu in grey](docs/tints/peak-menu.jpg) and in neutral |
| ![Green](docs/tints/green.jpg) `./tint "#7f9a5a"`. Photo: SidtehDuck, Anini | ![Neutral on the same wallpaper](docs/tints/neutral-road.jpg) `./tint neutral` on the same photo |
| ![Blue](docs/tints/blue.jpg) The main colour of the wallpaper. Photo: Jason Weiss, Ama Dablam | ![Neutral](docs/tints/neutral.jpg) `./tint neutral`. Photo: SidtehDuck, Friendship Peak |

![The board in green: clock, tasks and graphs](docs/tints/road-board.jpg)
The board (`desktop/board FILE.md`) in the same green. Photo: SidtehDuck, Anini

The wallpapers belong to their makers and are not part of this repository. If one is yours and you want it credited differently or taken out, open an issue.

It takes some 10 seconds, works before or after `./install`, and is remembered. Apps show it when they are opened next; panel, start menu and widgets at the latest after the next login. Keep this folder: every tint is painted from the files in it.

Only the hue and its strength change, never how light or dark something is, so text stays readable. App and file icons keep their own colours, because those are how you find them, and red still means careful. The login screen follows when you run `desktop/login-screen` from `build/tinted/` instead.

### Just want one piece?
```sh
git clone https://github.com/SidtehDuck/sand-glass-night.git
cd sand-glass-night
./install --only icons          # or cursors, colours, konsole; several with commas: icons,cursors
./install --only clock "London"  # a widget for the wallpaper; or todo, board, with a Markdown file of your tasks
./uninstall --only icons        # and back to what you had
```
These need Plasma 6 but not this exact version, and no `./build.sh`, no Union, no login: they show at once. (The widgets are only tested on 6.8.4, and take on their font at the next login.) The glass windows, title bars and start menu only come together, with the full install above.

Then, if you like:
```sh
desktop/taskbar                      # the short centred task bar, as a new panel
desktop/clock "London"               # a glass clock on the wallpaper: time, date, weather, load
desktop/clock --screen laptop        # only on the laptop's own screen; or DP-1 and the like, or all
desktop/clock --remove               # and away again
desktop/login-screen                 # the login screen (SDDM with Breeze), asks for sudo
```
The clock is not there unless you add it. Right click on it for its settings: screen, 12 or 24 hours, date, weather, load, how clear the glass is, dark text. In Edit Mode it can be moved and resized. Plasma keeps a desktop per screen, so after connecting a new monitor run the `--screen` line once more.

It takes a city or `"latitude, longitude"` and asks [Open-Meteo](https://open-meteo.com) for the weather there (CC BY 4.0); without a place it shows none and sends nothing. The two lines at its lower edge are processor and memory, with numbers under the pointer.

The desktop wallpaper is set by hand: `wallpaper/greenlive.png`, or `greenlive.mp4` with a video wallpaper plugin such as Smart Video Wallpaper Reborn. The teal was taken from it.

Colours, font, icons and app styles are set once, at the first login after `./install`. What you change after that stays, until you install again.

The shortcuts on Firefox's new tab are white silhouettes on glass. Add your own sites in `~/.config/sand-glass/sites.txt` (format: `desktop/newtab_sites.txt`) and run `./install` again.

No root is needed except for the login screen: everything lives in `~/.local` and `~/.config`.

### Extras, if you keep your tasks in a Markdown file
![The board: clock, tasks by project and system load](docs/board.png)

`desktop/todo ~/notes/todo.md` puts them on the wallpaper, on the same glass. `./install` leaves this out; you need a file with `- [ ]` lines of your own. It shows those lines under their `## ` headings and looks at it every ten seconds. A click ticks a task in the file; it stays for eight seconds, so that a second click can take it back. A click on the title opens the file. `--screen` and `--remove` work as for the clock.

`desktop/board ~/notes/todo.md --screen laptop` fills a whole screen instead, for a second monitor or the laptop beside one: clock and weather, the same tasks grouped by project, and dotted graphs of processor, graphics card, memory and network. `- [ ] Task → [[Project]]` puts a task under that project, an indented line below it is shown as its detail. A click on a heading at the top right shows only its tasks, All shows every open one; Done shows the ticked ones, with the date if the line ends in one like `2026-12-27`. Right click on it to give projects shorter names, choose the place for the weather, list folders to open with one click or change the glass. Widgets cannot overlap, so take the clock and the list off that screen first.

## If something goes wrong
- A login that does not finish, or a Plasma update, makes the next login use plain Breeze by itself. `~/.local/state/sand-glass/status` says why. After an update: `./build.sh && ./install`; it fetches the new Union by itself.
- Everything back as it was: `~/.local/bin/kde-look restore before-sand-glass` (saved by the first install).
- Gone for good: `./uninstall`, then log out and in. It brings the saved look back and removes what `./install` added. That puts whole KDE and app settings files back, so what you changed in them since the install goes too; it is not deleted but moved to `~/backups/looks/_replaced-*`.
- Files of yours that `./install` replaced lie next to ours as `*.before-sand-glass`; the saved looks are in `~/backups/looks`.
- Black screen: Ctrl+Alt+F3, log in, `~/.local/bin/sg-rescue` (or `~/.local/bin/sg-rescue plain`), `reboot`.

## Change it
- The stone is too speckled or too plain? `SPECKS` in `make_assets.py`, then the scripts below.
- `./try dolphin` opens one app in the theme from this folder, the desktop stays as it is.
- `GLASS=1 bench/run OUT.png WALLPAPER -- ./try APP` photographs it in a hidden KWin with its own settings. Off-screen grabs hide compositor problems. `XWAYLAND=1` for X11 apps. Never run a nested `kwin_wayland` on the real `~/.config`.
- `bench/nest OUT.png WALLPAPER -- APP` does it with a KWin inside a KWin and shows what was really on the screen. For changes to the blur: KWin draws `bench/run`'s pictures afresh, so they never show glass that was not updated.
- `LOOK=stock bench/scene apps ...` photographs plain Plasma with the same windows, for a before and after.
- `bench/scene terminals OUT.png WALLPAPER DEMO_HOME` photographs a whole desktop with the task bar; the scenes are in `bench/scenes/`. The pictures above were made this way.
- `test/all` runs every test, in about five minutes: do it before a push and after a Plasma update. It works in throwaway folders and a hidden KWin, so your own desktop stays as it is. `test/all --quick` needs no Plasma and takes half a minute; GitHub runs it on every pull request.
- One at a time: `python3 test/lint.py` checks that everything agrees (colours, contrast, icons, links, paths), `python3 test/tint.py` that `./tint` does what it says, `python3 test/install.py` install, tint, reset and uninstall, `test/apps` clicks in Dolphin and hovers in System Settings.
- After a change to the plugin source in `build/union`: `git -C build/union diff HEAD > patches/sand-glass-all.patch`.

| Script | Draws |
|---|---|
| `make_assets.py`, then `make_night.py` | gradients and stone; never edit `style-night/` by hand |
| `make_icons.py` (runs `make_app_icons.py`) | folders and places; apps, settings and file types. One line per icon in the tables at the top |
| `make_cursors.py` | cursors, from an installed Bibata |
| `make_plasma.py` | panel, popups, start menu |
| `desktop/make_editor_styles.py` | one palette for Kate, VS Code and Obsidian |
| `desktop/make_tui_styles.py` | the same palette for the terminal apps |
| `desktop/make_app_styles.py LOOK` | Vesktop and Konsole, on top of an older theme that is not in here; the results are |

Things that took a while to find out:
- Stock Union 6.8.4 crashes on plain background images; our patch fixes that too.
- KWin does not draw what lies under opaque parts of a window, so glass next to a web page blurs black unless the effect marks the window as translucent.
- Breeze's list rows get their inset only while hovered; toggles that hang on it jump. `test/hover.cpp` watches for that.
- The bench uses the fastest graphics card. For the integrated one: `KWIN_RENDER_NODES=/dev/dri/renderD128`.
- `make_night.py` and `make_plasma.py` must not run at the same time.
- Claude Desktop cannot be themed. A window rule makes it slightly see-through over the glass instead.

## What the designers say (Filip Fila's post 2026-12-20, Nuno Pinheiro's KDAB video "How Much Freedom Should a UI Framework Give You?")
- The scene is a beach: raised = piles of sand, sunken = pressed into it, glass = the sea surface. Nature has no outlines and no single flat colours.
- Depth separates content, not borders. Wells: shade falls in from the top and left, light on the bottom and right lip.
- Transparency only on the less important parts of a window. The glass should read as a hole, shaded by the sheet.
- Active things glow. Pressing shrinks the shadow. (Light that follows the mouse was tried and dropped, for speed.)
- Accents are a gradient of neighbours, cold to warm, so more reads as warmer (sliders, progress).
- Vertical tabs merge with the page. Things may escape their box. Not done yet: wobbling buttons.


## Licences
Our own scripts, artwork and app styles: GPL-3.0-or-later (`LICENSE`). Everything made from someone else's work keeps their licence; the texts are in `LICENSES/`.
- `patches/`: LGPL-2.1-only or LGPL-3.0-only, like [Union](https://invent.kde.org/plasma/union). `style/` builds on its Breeze style (BSD-2-Clause).
- `kwin-glass/`: GPL-2.0-or-later, from [KWin](https://invent.kde.org/plasma/kwin)'s blur. `menu/`: GPL-2.0-or-later, from Kickoff in [plasma-desktop](https://invent.kde.org/plasma/plasma-desktop).
- `data/icons/SandGlass-cursors`: GPL-3.0-or-later, recoloured [Bibata](https://github.com/ful1e5/Bibata_Cursor) by Abdulkaiz Khatri.
- `data/icons/*/actions`: some line icons are from [Breeze](https://invent.kde.org/frameworks/breeze-icons), LGPL-3.0-or-later. The icons for apps, settings, files and folders are our own, with the glyphs below.
- `glyphs/lines`: ISC, [Lucide](https://lucide.dev). `glyphs/brands`: CC0, [Simple Icons](https://simpleicons.org), except `comfyui.svg` from ComfyUI; the logos remain trademarks of their owners.
- `wallpaper/`: not ours. Downloaded from [wallpapers-clan.com](https://wallpapers-clan.com/desktop-wallpapers/man-dark-city-in-the-rain-gif/); we could not find out who painted it. If it is yours, open an issue and it gets credit or goes.
- `clock/contents/fonts`: OFL-1.1, [Barlow](https://github.com/jpt/barlow) Condensed.
- `fonts/`: OFL-1.1: [Instrument Sans](https://github.com/Instrument/instrument-sans).
- `desktop/mpv/modernz.conf`: the settings file of [ModernZ](https://github.com/Samillion/ModernZ) by Samillion with other colours, LGPL-2.1.
