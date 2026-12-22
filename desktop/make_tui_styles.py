"""Terminal apps in the palette of make_editor_styles.py: btop, cava, fastfetch, nvim, yazi, lazygit -> desktop/tui/"""
import json, pathlib, sys
sys.dont_write_bytecode = True
from make_editor_styles import *
OUT = HERE / "tui"
def put(name, text): f = OUT / name; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text.strip("\n") + "\n")
WARM = (TEAL_DEEP, TEAL, GOLD) # cold to warm: more reads as warmer
grade = {"cpu": (BLUE, TEAL, GOLD), "temp": (TEAL, GOLD, BAD), "used": (TEAL_DEEP, TEAL, GOLD), "free": (DEEP_BLUE := "#3e7aa0", TEAL_DEEP, TEAL), "cached": (DEEP_BLUE, BLUE, NAME), "available": (TEAL_DEEP, TYPE, TYPE),
         "download": (DEEP_BLUE, TEAL_DEEP, TEAL), "upload": ("#a8743a", GOLD, TEXT), "process": (TEAL, GOLD, NUMBER)}
btop = dict(main_bg="", main_fg=INK, title=INK, hi_fg=GOLD, selected_bg=SELECT, selected_fg="#ecf6f3", inactive_fg="#4d6a67", graph_text=SOFT, meter_bg="#24403f", proc_misc=TEAL, cpu_box="#4d7a78", mem_box="#4d7a78", net_box="#4d7a78", proc_box="#4d7a78", div_line="#2b4a49")
btop |= {f"{k}_{part}": c for k, cs in grade.items() for part, c in zip(("start", "mid", "end"), cs)}
put("btop/themes/sand-glass-night.theme", "".join(f'theme[{k}]="{v}"\n' for k, v in btop.items()))
put("cava/config", f"""
[general]
framerate = 60
bar_width = 2
bar_spacing = 1
[output]
channels = mono
[color]
gradient = 1
""" + "".join(f"gradient_color_{i} = '{c}'\n" for i, c in enumerate((DEEP_BLUE, TEAL_DEEP, "#43aebb", TEAL, TYPE, GOLD), 1)) + """
[smoothing]
noise_reduction = 72
""")
put("fastfetch/duck.txt", r"""
$1        __
$2      <$1(o )___
$1       ( ._> /
$1        `---'
$3   ~^~~^~^~~~^~^~~
$4     ~~^~~~^~~~
""")
def row(kind, key, tone, **more): return {"type": kind, "key": key, "keyColor": f"38;2;{';'.join(str(int(tone[i:i + 2], 16)) for i in (1, 3, 5))}"} | more
put("fastfetch/config.jsonc", json.dumps({"$schema": "https://github.com/fastfetch-cli/fastfetch/raw/dev/doc/json_schema.json",
    "logo": {"source": "~/.config/fastfetch/duck.txt", "type": "file", "color": {"1": "38;2;232;200;122", "2": "38;2;236;159;127", "3": "38;2;127;214;211", "4": "38;2;62;122;160"}, "padding": {"top": 1, "left": 1, "right": 3}},
    "display": {"separator": "  ", "key": {"width": 10}},
    "modules": ["break", row("os", "os", TEAL, format="{3}"), row("kernel", "kernel", TEAL, format="{2}"), row("de", "desktop", TYPE, format="{2} {3}"), row("wm", "window", TYPE, format="{2}"), row("custom", "theme", GOLD, format="Sand Glass Night"), row("terminal", "terminal", GOLD, format="{5}"), row("shell", "shell", NUMBER, format="{3}"), row("memory", "memory", NUMBER, format="{1} of {2}"), "break", {"type": "colors", "symbol": "circle"}]}, indent=2))
groups = {
 "Normal": (INK, None), "NormalFloat": (INK, SHEET), "FloatBorder": ("#4d7a78", SHEET), "FloatTitle": (TEAL, SHEET), "CursorLine": (None, SHEET), "CursorLineNr": (INK, SHEET), "LineNr": (FAINT, None), "SignColumn": (None, None), "Visual": (None, SELECT), "Search": (INK, "#5a5230"), "IncSearch": (PAGE, GOLD), "CurSearch": (PAGE, GOLD), "MatchParen": (GOLD, "#2b5557"),
 "Pmenu": (INK, SHEET), "PmenuSel": ("#ecf6f3", SELECT), "PmenuSbar": (None, SHEET), "PmenuThumb": (None, "#4d7a78"), "StatusLine": (INK, "#17474b"), "StatusLineNC": (DIM, DEEP), "TabLine": (DIM, DEEP), "TabLineSel": (INK, PAGE), "TabLineFill": (None, DEEP), "WinSeparator": ("#2b4a49", None), "Folded": (SOFT, SHEET), "EndOfBuffer": ("#2b4a49", None), "NonText": ("#2b4a49", None), "Directory": (NAME, None), "Title": (TEAL, None), "ErrorMsg": (BAD, None), "WarningMsg": (GOLD, None), "ModeMsg": (TEAL, None), "Question": (TEAL, None),
 "Comment": (NOTE, None), "Keyword": (KEY, None), "Statement": (KEY, None), "Conditional": (GOLD, None), "Repeat": (GOLD, None), "Exception": (GOLD, None), "Function": (NAME, None), "Identifier": (INK, None), "Type": (TYPE, None), "String": (TEXT, None), "Number": (NUMBER, None), "Constant": (NUMBER, None), "Boolean": (NUMBER, None), "Special": (NUMBER, None), "Operator": (SIGN, None), "Delimiter": (SIGN, None), "PreProc": (META, None), "Include": (META, None), "Error": (BAD, None), "Todo": (GOLD, None),
 "@variable": (INK, None), "@property": (INK, None), "@module": (TYPE, None), "@string.documentation": (NOTE, None), "@keyword.import": (META, None), "@keyword.conditional": (GOLD, None), "@keyword.repeat": (GOLD, None), "@keyword.return": (GOLD, None), "@tag": (TEAL, None), "@tag.attribute": (TYPE, None),
 "DiagnosticError": (BAD, None), "DiagnosticWarn": (GOLD, None), "DiagnosticInfo": (BLUE, None), "DiagnosticHint": (TYPE, None), "DiffAdd": (None, "#1d4a3a"), "DiffDelete": (None, "#4d2c2a"), "DiffChange": (None, "#23403f"), "DiffText": (None, "#2b5557"), "Added": (GREEN, None), "Removed": (BAD, None), "Changed": (GOLD, None)}
lua = "-- Sand Glass Night. No background of its own: the terminal's glass stays. Made by make_tui_styles.py\nvim.cmd('highlight clear')\nvim.o.background = 'dark'\nvim.o.termguicolors = true\nvim.g.colors_name = 'sand-glass-night'\nfor group, look in pairs({\n"
for g, (fg, bg) in groups.items(): lua += f"  ['{g}'] = {{ " + ", ".join(f"{k} = '{v}'" for k, v in (("fg", fg), ("bg", bg)) if v) + " },\n"
lua += "}) do vim.api.nvim_set_hl(0, group, look) end\n" + "".join(f"vim.g.terminal_color_{i} = '{c}'\n" for i, c in enumerate((SHEET, BAD, GREEN, GOLD, BLUE, META, TEAL, INK)))
put("nvim/colors/sand-glass-night.lua", lua)
put("nvim/init.lua", """
vim.cmd.colorscheme('sand-glass-night')
vim.o.number = true
vim.o.cursorline = true
vim.o.signcolumn = 'yes'
vim.o.showmode = false
vim.o.statusline = '  %t %m%=%{&filetype}   %l:%c   %p%%  '
vim.o.clipboard = 'unnamedplus'
pcall(vim.treesitter.start)
""".replace("pcall(vim.treesitter.start)", "vim.api.nvim_create_autocmd('FileType', { callback = function() pcall(vim.treesitter.start) end })"))
def style(fg=None, bg=None, **k): return "{ " + ", ".join([f'fg = "{fg}"'] * bool(fg) + [f'bg = "{bg}"'] * bool(bg) + [f"{n} = {str(v).lower()}" for n, v in k.items()]) + " }"
put("yazi/theme.toml", f"""
[mgr]
cwd = {style(TEAL)}
find_keyword = {style(GOLD, bold=True)}
marker_selected = {style(GOLD, GOLD)}
marker_copied = {style(TYPE, TYPE)}
marker_cut = {style(BAD, BAD)}
count_selected = {style(PAGE, GOLD)}
border_symbol = " "

[indicator]
current = {style("#ecf6f3", SELECT)}
parent = {style("#ecf6f3", "#23403f")}
preview = {style(INK, "#23403f")}
padding = {{ open = "", close = "" }}

[mode]
normal_main = {style(PAGE, TEAL)}
normal_alt = {style(INK, "#23403f")}
select_main = {style(PAGE, GOLD)}
select_alt = {style(INK, "#23403f")}

[status]
sep_left = {{ open = "", close = "" }}
sep_right = {{ open = "", close = "" }}

[filetype]
rules = [
  {{ mime = "image/*", fg = "{TEAL}" }},
  {{ mime = "{{audio,video}}/*", fg = "{META}" }},
  {{ mime = "application/{{zip,rar,7z*,tar,gzip,xz,zstd,bzip*}}", fg = "{GOLD}" }},
  {{ mime = "text/x-*", fg = "{TYPE}" }},
  {{ url = "*/", fg = "{NAME}" }},
  {{ url = "*", fg = "{INK}" }},
]
""")
put("lazygit/config.yml", f"""
gui:
  border: rounded
  nerdFontsVersion: "3"
  showRandomTip: false
  theme:
    activeBorderColor: ["{TEAL}", bold]
    inactiveBorderColor: ["#4d7a78"]
    searchingActiveBorderColor: ["{GOLD}", bold]
    optionsTextColor: ["{NAME}"]
    selectedLineBgColor: ["{SELECT}"]
    inactiveViewSelectedLineBgColor: ["#23403f"]
    cherryPickedCommitFgColor: ["{PAGE}"]
    cherryPickedCommitBgColor: ["{GOLD}"]
    unstagedChangesColor: ["{BAD}"]
    defaultFgColor: ["{INK}"]
""")
