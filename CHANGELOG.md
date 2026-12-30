# Changelog

Sand Glass Night, versioned by the major requests that shaped it.

## 1.2.3 - 2026-12-31: end-to-end pass
- Open and Save dialogs have their frame and title bar again.
- KCalc and the menu editor show their name in the title bar; the colour picker button in System Settings sits in its circle.
- Unfocused frames, checked header buttons, disabled menu items and switches, and drop-down lists no longer show Breeze's look through.
- Uninstall brings back the look from just before the install, and Obsidian's theme. A mistyped file no longer removes a widget.
- **Needs `./build.sh` and `./install` again.**

## 1.2.2 - 2026-12-31
- An unfocused window keeps its glass: System Settings' side bar no longer turns into a dark block (#3).

## 1.2.1 - 2026-12-29
- The blurred wallpaper on Firefox's new tab takes the colour of `./tint` too; it stayed teal. A tint taken from a picture shows that picture as it is. Restart Firefox to see it.

## 1.2.0 - 2026-12-29: any colour
- `./tint` paints the whole theme in the colour of the wallpaper, Plasma's accent or any other, and `./tint neutral` in grey that goes with every wallpaper. `./tint reset` brings the teal back. `./install` remembers the choice.
- A second colour is the accent: `./tint wallpaper 1 2` makes the glass from the first colour of the wallpaper and switches, sliders, selections and folders from the second.
- `./tint auto on` follows the wallpaper or the accent by itself. Nothing runs in between: systemd starts it when the settings change.
- The colours fixed in the widget style and the title bar can be replaced under `[tones]` in `glass.ini`. **Needs `./build.sh` again.** Without a tint nothing looks different.
- Moving a window no longer blurs the glass below it again, only its own and what lies above: a third of the work with three windows on top of each other. **Needs `./build.sh` again.**
- The clock, to-do list and board have the colour of `./tint` also when they are added after it.
- `./install` and `./tint` show a progress bar in the colour that is being put on. Installing takes about half as long when the fonts are there already.
- `./tint` paints on all processor cores, in a bit over half the time.
- Wallpapers are read as the kind of picture their first bytes say, so an SVG or ImageMagick script under a picture's name is refused. `./build.sh` checks that Union 6.8.4 is the exact source the patch was made for.
- `test/all` runs every test: the theme's files, `./tint`, install to uninstall in a throwaway home, and clicks in real apps. GitHub runs the part that needs no Plasma on every pull request.
- `test/lint.py` checks contrast for 24 tints, grey and four pairs; `--trees` also looks for colours that were missed.

## 1.1.0 - 2026-12-27: the board
- The headings at the top right are filters, with one for finished tasks. Only the title opens the file.
- Folders along the bottom of its tasks open with one click; one on a drive that is not mounted is dimmed.
- `desktop/board FILE.md` fills a whole screen of the wallpaper: a large clock with date and weather, the tasks of a Markdown file grouped by project, and graphs of processor, graphics card (with VRAM), memory and network with temperatures. It is an extra, like the to-do list.
- `./install --only clock`, `todo` or `board` adds one widget without the rest of the theme; `./uninstall --only` takes it away.
- Tasks can carry a detail: an indented line below them. The to-do list and the board read the file with the same code.

## 1.0.9 - 2026-12-27: leaner
- Gone: the day icon set (a copy of the night one), the day preview, the old flat panel, four fonts that were not used, `desktop/font`, helpers from development. `./install` also removes them where an earlier version put them.
- `./try` opens the night theme without `--dark`. Busy cursors are a quarter smaller. The clock and the to-do list share one script.

## 1.0.8 - 2026-12-27: single pieces
- `./install --only icons,cursors,colours,konsole` installs just these, at once: nothing to compile, no login, any Plasma 6. `./uninstall --only` brings back what was set before.
- The to-do list is an extra now: `./install` leaves it out, `desktop/todo FILE.md` adds it.
- New pictures: Dolphin in a folder of its sidebar.

## 1.0.7 - 2026-12-27: a to-do list for the wallpaper
- `desktop/todo FILE.md` puts the open tasks of a Markdown file on the clock's glass. A click ticks a task in the file. It is optional, like the clock, and takes the same `--screen` and `--remove`.

## 1.0.6 - 2026-12-24: a clock for the wallpaper
- `desktop/clock [PLACE]` puts a widget of clear frosted glass on the wallpaper: 24 hour time, date, weather, processor and memory load. It is optional: `./install` only makes it available.
- Its settings: which screen, 12 or 24 hours, date, place and unit of the weather, load, tint and text colour; its size follows its frame. `--screen laptop` keeps it on the built-in screen, with or without a monitor connected.
- `bench/scene` ends what its hidden desktop left running.

## 1.0.5 - 2026-12-24: easier to try
- `./install --no-apps` styles only the desktop and leaves the settings of all applications alone. The choice is remembered; `--apps` adds the styles.
- `./uninstall` and `kde-look restore` leave terminal configurations and Vesktop tray icons alone that did not come from here.
- README: the whole installation as one block, with the way back next to it.

## 1.0.4 - 2026-12-23: fixes after a full review
- Login: if the theme cannot be switched on completely, the session starts in plain Breeze instead of half a theme that crashes applications.
- Firefox: profiles in `~/.config/mozilla` are found.
- Login: it counts as successful only once the desktop and KWin respond. One unfinished login no longer disables the NVIDIA card or the start menu; the card is left out after two in a row.
- Install: files edited since the last install are kept next to the new ones, an interrupted first backup is made again, and one application that cannot be styled no longer stops the others.
- `build.sh` fetches Union again after a Plasma or patch update.
- Full screen: no title bar or margins around the content; Firefox and Vesktop keep their blur afterwards.
- Dialogs of a fixed size or without a layout show all of their contents. Window buttons on the left are drawn.
- Readability over white windows: darker title strip, start menu and teal buttons.
- Konsole uses the colours on new accounts too.
- `./uninstall` removes everything again. Colours, font and icons chosen after the install stay.
- VLC: the volume control is level with the buttons.
- Start menu: marks the category and moves the portrait when the side bar is on the right; the icon setting works.
- Combo boxes show keyboard focus; slow network disks no longer hold up Dolphin; embedded dialogs, OpenGL windows, dialog shadows and parentless text fields behave.
- `bench/nest` photographs what the screen really showed.

## 1.0.3 - 2026-12-23: fixes
- Task bar: icons keep their size while applications are opened, also when the bar is hidden. They shrink only once the bar is as long as the screen.
- VLC: chapters are shown on the seek bar again, and the box behind the times is gone.
- Title bar test: starts from a known folder and asks KWin about minimised windows.

## 1.0.2 - 2026-12-22
- Error and warning banners are rounded, tinted panels.

## 1.0.1 - 2026-12-22
- Discord (Vesktop): the voice panel buttons are now subtle, matching the panel.

## 1.0.0 - 2026-12-22: public release
- Repository published, with licences and before-and-after pictures.
- Install verified from a fresh copy.

## 0.9.0 - 2026-12-22: visual identity
- A distinct colour for each app icon; calmer stone texture.
- Instrument Sans, a white duck start button and uniform tiles on Firefox's new tab.

## 0.8.0 - 2026-12-22: portability
- Own icons and cursors, login screen, terminal apps and Claude Code theme.
- Build and install scripts, design lint, screenshot scenes.
- Fixed: System Settings toggles shifting on hover.

## 0.7.0 - 2026-12-22: more applications
- VLC, Kate, VS Code and VSCodium, Obsidian, mpv and Claude Desktop.

## 0.6.0 - 2026-12-22: task bar and start menu
- Auto-hiding island task bar with a compact tray and two-line clock.
- Start menu restyled to match.

## 0.5.0 - 2026-12-22: performance
- Blur is cached, and the NVIDIA card draws the desktop when a monitor is connected to it.
- Frosted notifications; `sg-rescue` for recovery from a failed login.

## 0.4.0 - 2026-12-22: first login feedback
- Polished Dolphin, glass Konsole, Firefox and Discord overhaul, first own start menu.
- Fixed: blank Vesktop, one-pixel gaps, square corners.

## 0.3.0 - 2026-12-22: desktop-wide
- Dark skin applied to the desktop and main applications, with a guarded switch at login.
- Fixed: a Union crash on plain background images.

## 0.2.0 - 2026-12-22: refinement
- Flowing sidebar tab, refraction, System Settings and dialogs, dark mode.

## 0.1.0 - 2026-12-22: first theme
- Union theme after the Oxygen Labs "Digital Clock Settings" mockup.
- One-click return to the previous look.
