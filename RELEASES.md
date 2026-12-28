# Release notes

What each release brought, in short. Every detail is in the [changelog](CHANGELOG.md).

## 1.2 - Any colour
*29 December 2026*

![The board in green over a mountain road](docs/tints/road-board.jpg)

- **The whole theme in your colour.** `./tint wallpaper` takes it from your wallpaper, `./tint accent` from Plasma, `./tint "#b0563c"` is any colour you like.
- **Neutral glass.** `./tint neutral` is a plain grey that goes with every wallpaper.
- **Two colours.** `./tint wallpaper 1 2` makes the glass from one and the switches, sliders and folders from the other.
- **It can follow along.** After `./tint auto on` the theme changes when the wallpaper or accent does.
- **Smoother.** Dragging a window over others takes about a third of the blurring it took before.

Coming from an earlier version: `git pull && ./build.sh && ./install`, then log out and in.

## 1.1 - The board
*27 December 2026*

![The board: clock, tasks and graphs](docs/board.png)

- **A whole screen for your day.** A large clock with the weather, your tasks by project, and graphs of processor, graphics card, memory and network. The tasks come from a Markdown file: `desktop/board FILE.md`.
- **Filters and folders.** Show only today's tasks or the finished ones, and open your folders with one click.

## 1.0.7 to 1.0.9 - The to-do list, and single pieces
*27 December 2026*

- **A to-do list for the wallpaper.** It shows the open tasks of a Markdown file, and a click ticks them off: `desktop/todo FILE.md`.
- **Take only what you like.** `./install --only icons` works on any Plasma 6 and needs nothing compiled; also for cursors, colours and Konsole.

## 1.0.6 - The clock
*24 December 2026*

![The desktop with the clock](docs/clean.png)

- **A glass clock for the wallpaper,** with date, weather, processor and memory load: `desktop/clock "London"`.

## 1.0.1 to 1.0.5 - Safer and easier to try
*22 to 24 December 2026*

- **A safe login.** If something does not fit, you get plain Breeze and not half a theme.
- **Leave your apps alone.** `./install --no-apps` styles only the desktop.
- **A clean way back.** `./uninstall` removes everything and keeps what you changed yourself.

## 1.0 - The first release
*22 December 2026*

![Dolphin and System Settings](docs/apps.png)

- **Glass and wet stone for Plasma 6.8:** windows with refraction, tabs that flow into the page, pearls for buttons.
- **The desktop around them:** its own icons, cursors, start menu and task bar.
- **Matching apps:** Firefox, Discord (Vesktop), Konsole, Kate, VS Code, Obsidian, VLC, mpv and the usual terminal programs.
