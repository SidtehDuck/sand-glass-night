"""One palette for everything that shows text: writes the Kate, VS Code/VSCodium and Obsidian themes. No arguments."""
import base64, json, pathlib, subprocess, zipfile
HERE = pathlib.Path(__file__).parent
KATE = HERE.parent / "data/org.kde.syntax-highlighting/themes/sand-glass-night.theme"
INK, SOFT, DIM, FAINT = "#d6e5e1", "#a9c2bd", "#7f9995", "#5f7d79"
PAGE, SHEET, LIFT, DEEP, WELL = "#131f1f", "#1c2b2a", "#1c2b2a", "#0f2b2e", "#0e1717"
TEAL, TEAL_DEEP, SELECT, GOLD = "#7fd6d3", "#349ca8", "#1f5d63", "#e8c87a"
# Cold to warm, all from the wallpaper: structure is water, values are sand, only errors are loud.
KEY, NAME, TYPE, TEXT, NUMBER, NOTE, SIGN, META, BAD = "#7fd6d3", "#9fcbe6", "#93d1ab", "#e6c79c", "#ec9f7f", "#7b9792", "#9cb6b2", "#c3b4dc", "#e07a6e"
GREEN, BLUE = "#7fd1a0", "#7fb6dc"

# --- Kate
theme = json.loads(KATE.read_text())
colours = dict(Normal=INK, Keyword=KEY, ControlFlow=GOLD, Function=NAME, Variable=INK, Operator=SIGN, BuiltIn=NAME, Extension=TEAL, Preprocessor=META,
               Attribute=TYPE, Char=TEXT, SpecialChar=NUMBER, String=TEXT, VerbatimString=TEXT, SpecialString=NUMBER, Import=META, DataType=TYPE, DecVal=NUMBER,
               BaseN=NUMBER, Float=NUMBER, Constant=NUMBER, Comment=NOTE, Documentation=NOTE, Annotation=META, CommentVar=SOFT, RegionMarker=SOFT,
               Information=GOLD, Warning=GOLD, Alert=GOLD, Error=BAD, Others=TYPE)
for name, colour in colours.items():
    style = theme["text-styles"][name]
    style["text-color"] = style["selected-text-color"] = colour
    style.pop("background-color", None)
    if name in ("Keyword", "Extension", "Constant"): style["bold"] = False
theme.pop("custom-styles", None)
theme["metadata"]["revision"] = 13
theme["editor-colors"].update(BackgroundColor=PAGE, IconBorder=PAGE, CurrentLine=LIFT, Separator=PAGE, LineNumbers=FAINT, CurrentLineNumber=INK, TextSelection=SELECT, SearchHighlight="#5a5230",
    ReplaceHighlight="#2f5a48", BracketMatching="#2b5557", CodeFolding="#1f3b3c", IndentationLine="#243534", TabMarker="#334947", WordWrapMarker="#243534", ModifiedLines=GOLD, SavedLines=TYPE,
    MarkBookmark=TEAL_DEEP, MarkWarning=GOLD, MarkError=BAD, SpellChecking=BAD, TemplateBackground=SHEET, TemplatePlaceholder="#23403f", TemplateFocusedPlaceholder="#2b5557", TemplateReadOnlyPlaceholder="#3a2827")
KATE.write_text(json.dumps(theme, indent=2) + "\n")

# The day version: the same colours, dark enough for paper.
DAY = KATE.with_name("sand-glass.theme"); light = json.loads(DAY.read_text())
ON_PAPER = {INK: "#3e362c", SOFT: "#6b5f4e", TEAL: "#1f7a86", GOLD: "#8a5f10", NAME: "#2b6390", TYPE: "#2f7048", TEXT: "#8c4f24", NUMBER: "#a8452a", NOTE: "#7a6d5a", SIGN: "#6b5f4e", META: "#6a4f94", BAD: "#b03a2e"}
for name, colour in colours.items():
    style = light["text-styles"][name]; style["text-color"] = style["selected-text-color"] = ON_PAPER[colour]; style.pop("background-color", None)
light.pop("custom-styles", None); DAY.write_text(json.dumps(light, indent=2) + "\n")

# --- VS Code and VSCodium. Side bars are the deep glass, the editor is the page; no borders, only a teal lamp for what is active.
NONE = "#00000000"
ui = {
 "foreground": INK, "descriptionForeground": SOFT, "disabledForeground": FAINT, "errorForeground": BAD, "focusBorder": "#349ca880", "icon.foreground": SOFT, "selection.background": SELECT,
 "widget.shadow": "#00000055", "widget.border": "#a8dcd422", "contrastBorder": None, "sash.hoverBorder": "#349ca8aa",
 "titleBar.activeBackground": "#12383b", "titleBar.inactiveBackground": "#0f2f32", "titleBar.activeForeground": INK, "titleBar.inactiveForeground": DIM, "titleBar.border": NONE,
 "activityBar.background": DEEP, "activityBar.foreground": INK, "activityBar.inactiveForeground": DIM, "activityBar.border": NONE, "activityBar.activeBorder": TEAL, "activityBar.activeBackground": "#bfeee614",
 "activityBarTop.foreground": INK, "activityBarTop.inactiveForeground": DIM, "activityBarTop.activeBorder": TEAL, "activityBarBadge.background": TEAL_DEEP, "activityBarBadge.foreground": "#ffffff",
 "sideBar.background": DEEP, "sideBar.foreground": SOFT, "sideBar.border": NONE, "sideBarTitle.foreground": INK, "sideBarSectionHeader.background": NONE, "sideBarSectionHeader.foreground": SOFT, "sideBarSectionHeader.border": NONE,
 "sideBarStickyScroll.background": DEEP, "sideBarStickyScroll.shadow": NONE,
 "list.activeSelectionBackground": "#bfeee626", "list.activeSelectionForeground": INK, "list.activeSelectionIconForeground": INK, "list.inactiveSelectionBackground": "#bfeee61a", "list.inactiveSelectionForeground": INK, "list.hoverBackground": "#bfeee60d", "list.focusOutline": NONE,
 "list.focusAndSelectionOutline": NONE, "list.highlightForeground": TEAL, "list.dropBackground": "#349ca833", "list.errorForeground": BAD, "list.warningForeground": GOLD, "tree.indentGuidesStroke": "#2b4a49",
 "editorGroupHeader.tabsBackground": DEEP, "editorGroupHeader.noTabsBackground": PAGE, "editorGroupHeader.tabsBorder": NONE, "editorGroupHeader.border": NONE, "editorGroup.border": "#0b2528", "editorGroup.dropBackground": "#349ca826",
 "tab.activeBackground": PAGE, "tab.unfocusedActiveBackground": PAGE, "tab.selectedBackground": PAGE, "tab.selectedForeground": INK, "tab.activeForeground": INK, "tab.inactiveBackground": DEEP, "tab.inactiveForeground": DIM, "tab.hoverBackground": "#12383b", "tab.border": NONE, "tab.activeBorder": NONE, "tab.activeBorderTop": NONE, "tab.selectedBorderTop": NONE, "tab.lastPinnedBorder": "#1d4043",
 "breadcrumb.background": PAGE, "breadcrumb.foreground": DIM, "breadcrumb.focusForeground": INK, "breadcrumb.activeSelectionForeground": TEAL, "breadcrumbPicker.background": SHEET,
 "editor.background": PAGE, "editor.foreground": INK, "editorCursor.foreground": TEAL, "editorLineNumber.foreground": FAINT, "editorLineNumber.activeForeground": INK, "editor.lineHighlightBackground": LIFT, "editor.lineHighlightBorder": NONE,
 "editor.selectionBackground": SELECT, "editor.inactiveSelectionBackground": "#1f5d6377", "editor.selectionHighlightBackground": "#1f5d6355", "editor.wordHighlightBackground": "#bfeee61a", "editor.wordHighlightStrongBackground": "#bfeee62b", "editor.findMatchBackground": "#8a7433", "editor.findMatchHighlightBackground": "#5a523088", "editor.rangeHighlightBackground": "#bfeee60d",
 "editorIndentGuide.background1": "#243534", "editorIndentGuide.activeBackground1": "#3d5a58", "editorWhitespace.foreground": "#2f4644", "editorRuler.foreground": "#243534", "editorBracketMatch.background": "#2b555788", "editorBracketMatch.border": NONE, "editorStickyScroll.background": PAGE, "editorStickyScrollHover.background": LIFT,
 "editorBracketHighlight.foreground1": SIGN, "editorBracketHighlight.foreground2": GOLD, "editorBracketHighlight.foreground3": NAME, "editorBracketHighlight.foreground4": SIGN, "editorBracketHighlight.foreground5": GOLD, "editorBracketHighlight.foreground6": NAME, "editorBracketHighlight.unexpectedBracket.foreground": BAD,
 "editorError.foreground": BAD, "editorWarning.foreground": GOLD, "editorInfo.foreground": BLUE, "editorHint.foreground": TYPE, "editorCodeLens.foreground": FAINT, "editorInlayHint.foreground": DIM, "editorInlayHint.background": "#bfeee60d", "editorGhostText.foreground": FAINT, "editorLink.activeForeground": TEAL,
 "editorGutter.modifiedBackground": GOLD, "editorGutter.addedBackground": TYPE, "editorGutter.deletedBackground": BAD, "editorOverviewRuler.border": NONE, "minimap.background": PAGE,
 "editorWidget.background": SHEET, "editorWidget.border": "#a8dcd42b", "editorHoverWidget.background": SHEET, "editorHoverWidget.border": "#a8dcd42b", "editorSuggestWidget.background": SHEET, "editorSuggestWidget.border": "#a8dcd42b", "editorSuggestWidget.selectedBackground": "#bfeee626", "editorSuggestWidget.highlightForeground": TEAL,
 "peekViewEditor.background": PAGE, "peekViewResult.background": SHEET, "peekViewTitle.background": SHEET, "peekView.border": TEAL_DEEP,
 "diffEditor.insertedTextBackground": "#7fd1a022", "diffEditor.removedTextBackground": "#e07a6e22", "diffEditor.insertedLineBackground": "#7fd1a012", "diffEditor.removedLineBackground": "#e07a6e12",
 "input.background": WELL, "input.foreground": INK, "input.border": "#bfeee614", "input.placeholderForeground": DIM, "inputOption.activeBackground": "#349ca855", "inputOption.activeBorder": NONE, "inputOption.activeForeground": INK, "dropdown.background": SHEET, "dropdown.border": "#bfeee61f", "dropdown.foreground": INK,
 "button.background": "#2a7f8a", "button.foreground": "#ffffff", "button.hoverBackground": "#2f8e9a", "button.secondaryBackground": "#2a4140", "button.secondaryForeground": INK, "button.secondaryHoverBackground": "#334e4c", "button.border": NONE, "checkbox.background": WELL, "checkbox.border": "#bfeee633", "badge.background": TEAL_DEEP, "badge.foreground": "#ffffff", "progressBar.background": TEAL,
 "scrollbar.shadow": NONE, "scrollbarSlider.background": "#96cdc633", "scrollbarSlider.hoverBackground": "#43aebb88", "scrollbarSlider.activeBackground": "#43aebbcc",
 "panel.background": PAGE, "panel.border": "#24393888", "panelTitle.activeForeground": INK, "panelTitle.inactiveForeground": DIM, "panelTitle.activeBorder": TEAL, "panelSectionHeader.background": NONE,
 "statusBar.background": DEEP, "statusBar.foreground": SOFT, "statusBar.border": NONE, "statusBar.noFolderBackground": DEEP, "statusBar.debuggingBackground": "#6b5a2c", "statusBar.debuggingForeground": INK, "statusBarItem.remoteBackground": NONE, "statusBarItem.remoteForeground": SOFT, "statusBarItem.hoverBackground": "#bfeee61a", "statusBarItem.errorBackground": NONE, "statusBarItem.errorForeground": BAD, "statusBarItem.warningBackground": NONE, "statusBarItem.warningForeground": GOLD,
 "menu.background": SHEET, "menu.foreground": INK, "menu.selectionBackground": "#bfeee626", "menu.selectionForeground": INK, "menu.border": "#a8dcd42b", "menu.separatorBackground": "#a8dcd41f", "menubar.selectionBackground": "#bfeee61a", "quickInput.background": SHEET, "quickInput.foreground": INK, "quickInputList.focusBackground": "#bfeee626", "quickInputList.focusForeground": INK, "pickerGroup.foreground": TEAL, "pickerGroup.border": "#a8dcd41f",
 "commandCenter.background": "#bfeee60d", "commandCenter.border": "#bfeee61f", "commandCenter.activeBackground": "#bfeee61a", "commandCenter.foreground": SOFT, "notifications.background": SHEET, "notifications.border": "#a8dcd41f", "notificationCenterHeader.background": SHEET, "notificationLink.foreground": TEAL,
 "textLink.foreground": TEAL, "textLink.activeForeground": "#a5e6e2", "textBlockQuote.background": SHEET, "textBlockQuote.border": TEAL_DEEP, "textCodeBlock.background": WELL, "textPreformat.foreground": TEXT, "textPreformat.background": "#0e1717", "keybindingLabel.background": "#bfeee614", "keybindingLabel.foreground": SOFT, "keybindingLabel.border": NONE, "keybindingLabel.bottomBorder": NONE,
 "welcomePage.tileBackground": SHEET, "welcomePage.tileHoverBackground": "#23403f", "settings.headerForeground": INK, "settings.modifiedItemIndicator": GOLD, "settings.focusedRowBackground": NONE, "chat.requestBackground": SHEET, "chat.requestBorder": "#a8dcd41f",
 "gitDecoration.modifiedResourceForeground": GOLD, "gitDecoration.untrackedResourceForeground": TYPE, "gitDecoration.addedResourceForeground": TYPE, "gitDecoration.deletedResourceForeground": BAD, "gitDecoration.ignoredResourceForeground": FAINT, "gitDecoration.conflictingResourceForeground": META,
 "terminal.background": PAGE, "terminal.foreground": INK, "terminalCursor.foreground": TEAL, "terminal.selectionBackground": SELECT,
 "terminal.ansiBlack": "#1c2b2a", "terminal.ansiRed": BAD, "terminal.ansiGreen": GREEN, "terminal.ansiYellow": GOLD, "terminal.ansiBlue": BLUE, "terminal.ansiMagenta": META, "terminal.ansiCyan": TEAL, "terminal.ansiWhite": INK,
 "terminal.ansiBrightBlack": "#6d8984", "terminal.ansiBrightRed": "#f0958a", "terminal.ansiBrightGreen": "#a2e3bb", "terminal.ansiBrightYellow": "#f3dba0", "terminal.ansiBrightBlue": "#a5d0ee", "terminal.ansiBrightMagenta": "#d8ccea", "terminal.ansiBrightCyan": "#a5e6e2", "terminal.ansiBrightWhite": "#f2faf8",
}
def rule(colour, scopes, style=None):
    return {"scope": scopes.split(", "), "settings": {"foreground": colour} | ({"fontStyle": style} if style is not None else {})}
tokens = [
 rule(NOTE, "comment, punctuation.definition.comment, string.quoted.docstring", ""), rule(KEY, "keyword, storage, storage.type, storage.modifier, variable.language, constant.language.undefined"), rule(GOLD, "keyword.control"), rule(META, "keyword.control.import, keyword.control.from, keyword.control.export, meta.preprocessor, keyword.control.directive, entity.name.function.decorator, meta.decorator, punctuation.definition.decorator"),
 rule(SIGN, "keyword.operator, punctuation, meta.brace, punctuation.separator, punctuation.terminator"), rule(KEY, "keyword.operator.new, keyword.operator.expression, keyword.operator.logical.python, keyword.operator.word"), rule(NAME, "entity.name.function, support.function, meta.function-call entity.name.function, variable.function"),
 rule(TYPE, "entity.name.type, entity.name.class, support.type, support.class, entity.other.inherited-class, entity.name.namespace"), rule(INK, "variable, variable.other, variable.parameter, meta.definition.variable"), rule(TEXT, "string, punctuation.definition.string, markup.inline.raw, markup.fenced_code"),
 rule(NUMBER, "constant, constant.numeric, constant.language, constant.character, constant.character.escape, string.regexp, constant.other"), rule(TEAL, "entity.name.tag, punctuation.definition.tag"), rule(TYPE, "entity.other.attribute-name, support.type.property-name, meta.object-literal.key, entity.name.tag.yaml"), rule(TEXT, "support.constant.property-value, support.constant.font-name"),
 rule(TEAL, "markup.heading, entity.name.section", "bold"), rule(INK, "markup.bold", "bold"), rule(INK, "markup.italic", "italic"), rule(TEAL, "markup.underline.link, string.other.link"), rule(SOFT, "markup.quote"), rule(GREEN, "markup.inserted"), rule(BAD, "markup.deleted, invalid"), rule(GOLD, "markup.changed")]
code = {"$schema": "vscode://schemas/color-theme", "name": "Sand Glass Night", "type": "dark", "semanticHighlighting": True, "colors": {k: v for k, v in ui.items() if v},
        "semanticTokenColors": {"parameter": INK, "variable": INK, "property": INK, "function": NAME, "method": NAME, "class": TYPE, "type": TYPE, "interface": TYPE, "enumMember": NUMBER, "decorator": META, "namespace": TYPE}, "tokenColors": tokens}
package = {"name": "sand-glass-night", "displayName": "Sand Glass Night", "description": "Stone page, deep glass around it. Matches the Sand Glass desktop.", "version": "1.0.0", "publisher": "sandglass", "license": "GPL-3.0-or-later", "engines": {"vscode": "^1.70.0"}, "categories": ["Themes"],
           "contributes": {"themes": [{"label": "Sand Glass Night", "uiTheme": "vs-dark", "path": "./theme.json"}]}}
manifest = '''<?xml version="1.0" encoding="utf-8"?><PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011"><Metadata><Identity Language="en-US" Id="sand-glass-night" Version="1.0.0" Publisher="sandglass"/><DisplayName>Sand Glass Night</DisplayName><Description>Matches the Sand Glass desktop.</Description><Categories>Themes</Categories><Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.70.0"/></Properties></Metadata><Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation><Dependencies/><Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/></Assets></PackageManifest>'''
types = '<?xml version="1.0" encoding="utf-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension=".json" ContentType="application/json"/><Default Extension=".vsixmanifest" ContentType="text/xml"/></Types>'
(HERE / "vscode").mkdir(exist_ok=True)
with zipfile.ZipFile(HERE / "vscode/sand-glass-night.vsix", "w", zipfile.ZIP_DEFLATED) as z:
    for name, text in (("[Content_Types].xml", types), ("extension.vsixmanifest", manifest), ("extension/package.json", json.dumps(package, indent=1)), ("extension/theme.json", json.dumps(code, indent=1))):
        z.writestr(name, text)

# --- Obsidian. Its window cannot be see-through on Linux, so the frame is solid deep glass, as in Discord's settings window.
css = """/* Sand Glass Night for Obsidian: a stone page on deep glass, the open tab is part of the page. Made by make_editor_styles.py */
.theme-dark {
  --sg-glass: radial-gradient(760px 420px at 10% 0, rgba(160, 235, 228, .13), transparent), linear-gradient(#17474b, #0b2528);
  /* The same stone as in Dolphin and Discord: grain, a cold light from above, a warm one from the far corner. Fixed to the window, so page and tab are one picture. */
  --sg-stone: url("%FLECKS%") fixed, radial-gradient(75vw 85vh at 300px 0, rgba(47, 180, 189, .13), transparent) fixed, radial-gradient(60vw 75vh at 100% 100%, rgba(232, 200, 122, .10), transparent) fixed, linear-gradient(#1c2b2a, #131f1f) fixed;
  --font-interface-theme: Instrument Sans, sans-serif; --font-text-theme: Instrument Sans, sans-serif;
  --accent-h: 186; --accent-s: 47%; --accent-l: 50%;
  --background-primary: @PAGE@; --background-primary-alt: @LIFT@; --background-secondary: transparent; --background-secondary-alt: transparent;
  --background-modifier-border: rgba(168, 220, 212, .12); --background-modifier-border-hover: rgba(168, 220, 212, .22); --background-modifier-border-focus: rgba(67, 174, 187, .6);
  --background-modifier-hover: rgba(191, 238, 230, .06); --background-modifier-active-hover: rgba(191, 238, 230, .13); --background-modifier-form-field: @WELL@; --background-modifier-cover: rgba(4, 14, 15, .55);
  --text-normal: @INK@; --text-muted: @SOFT@; --text-faint: @DIM@; --text-accent: @TEAL@; --text-accent-hover: #a5e6e2; --text-on-accent: #fff; --text-selection: rgba(47, 140, 150, .45); --text-highlight-bg: rgba(232, 200, 122, .26); --text-error: @BAD@; --text-warning: @GOLD@; --text-success: @GREEN@;
  --interactive-normal: #2a4140; --interactive-hover: #334e4c; --interactive-accent: #2a7f8a; --interactive-accent-hover: #2f8e9a;
  --titlebar-background: transparent; --titlebar-background-focused: transparent; --titlebar-text-color: @SOFT@; --titlebar-text-color-focused: @INK@;
  --tab-container-background: transparent; --tab-background-active: @PAGE@; --tab-outline-width: 0px; --tab-outline-color: transparent; --tab-text-color: @DIM@; --tab-text-color-focused: @SOFT@; --tab-text-color-focused-active: @INK@; --tab-text-color-focused-active-current: @INK@; --tab-radius-active: 12px 12px 0 0; --tab-curve: 12px;
  --ribbon-background: transparent; --ribbon-background-collapsed: transparent; --divider-color: transparent; --divider-color-hover: rgba(67, 174, 187, .6); --status-bar-background: transparent; --status-bar-border-color: transparent; --status-bar-radius: 12px 0 0 0;
  --nav-item-background-active: rgba(191, 238, 230, .14); --nav-item-background-hover: rgba(191, 238, 230, .06); --nav-item-color: @SOFT@; --nav-item-color-active: #eef7f5; --nav-indentation-guide-color: rgba(168, 220, 212, .10);
  --modal-background: @SHEET@; --modal-border-color: rgba(191, 238, 230, .20); --modal-radius: 18px; --menu-background: @SHEET@; --menu-border-color: rgba(191, 238, 230, .18); --menu-radius: 14px; --prompt-background: @SHEET@; --prompt-border-color: rgba(191, 238, 230, .20);
  --radius-s: 7px; --radius-m: 10px; --radius-l: 14px; --radius-xl: 18px; --scrollbar-bg: transparent; --scrollbar-thumb-bg: rgba(150, 205, 198, .24); --scrollbar-active-thumb-bg: rgba(67, 174, 187, .8);
  --h1-color: #eef7f5; --h2-color: #dff0ec; --h3-color: @TEAL@; --h4-color: @SOFT@; --bold-color: #eef7f5; --blockquote-border-color: @TEAL_DEEP@; --hr-color: rgba(168, 220, 212, .14); --link-color: @TEAL@; --link-unresolved-color: @DIM@; --tag-color: @TEAL@; --tag-background: rgba(67, 174, 187, .15); --tag-border-color: transparent;
  --checkbox-color: @TEAL_DEEP@; --checkbox-color-hover: #43aebb; --checkbox-border-color: @FAINT@; --table-border-color: rgba(168, 220, 212, .13); --table-header-background: rgba(191, 238, 230, .05);
  --code-background: rgba(4, 14, 15, .48); --code-normal: @INK@; --code-comment: @NOTE@; --code-keyword: @KEY@; --code-function: @NAME@; --code-string: @TEXT@; --code-value: @NUMBER@; --code-property: @TYPE@; --code-tag: @TEAL@; --code-operator: @SIGN@; --code-punctuation: @SIGN@; --code-important: @GOLD@;
  --file-header-background: transparent; --file-header-background-focused: transparent; --canvas-background: transparent; --canvas-dot-pattern: rgba(168, 220, 212, .12); --graph-node: #8fb8b2; --graph-node-focused: @TEAL@; --graph-node-unresolved: #4d6a66; --graph-node-tag: @GOLD@; --graph-line: rgba(168, 220, 212, .20); --graph-text: @SOFT@;
  --color-red: @BAD@; --color-orange: @NUMBER@; --color-yellow: @GOLD@; --color-green: @GREEN@; --color-cyan: @TEAL@; --color-blue: @BLUE@; --color-purple: @META@; --color-pink: #e3a5b5;
  --color-red-rgb: 224, 122, 110; --color-orange-rgb: 236, 159, 127; --color-yellow-rgb: 232, 200, 122; --color-green-rgb: 127, 209, 160; --color-cyan-rgb: 127, 214, 211; --color-blue-rgb: 127, 182, 220; --color-purple-rgb: 195, 180, 220; --color-pink-rgb: 227, 165, 181;
}
.theme-dark .app-container { background: var(--sg-glass); }
.theme-dark :is(.workspace, .workspace-split, .workspace-ribbon, .workspace-ribbon::before, .workspace-tab-header-container, .workspace-sidedock-vault-profile, .titlebar) { background: transparent; border-color: transparent; }
/* The page: one sheet with round shoulders, the side bars have none */
.theme-dark .mod-root .workspace-tab-container { background: var(--sg-stone); border-radius: 14px 14px 0 0; overflow: hidden; box-shadow: 0 -2px 12px rgba(0, 0, 0, .18); }
.theme-dark .mod-root :is(.workspace-leaf, .workspace-leaf-content, .view-header, .view-content, .view-header-title-container) { background: transparent !important; }
.theme-dark :is(.mod-left-split, .mod-right-split) :is(.workspace-leaf, .workspace-leaf-content, .workspace-tab-container, .view-content, .nav-header) { background: transparent; box-shadow: none; }
.theme-dark .mod-root .workspace-tab-header.is-active { background: var(--sg-stone); box-shadow: none; z-index: 1; }
.theme-dark .mod-root .workspace-tab-header.is-active::before, .theme-dark .mod-root .workspace-tab-header.is-active::after { width: 12px; height: 12px; bottom: 0; border-radius: 0; box-shadow: none; clip-path: none; background: var(--sg-stone); }
.theme-dark .mod-root .workspace-tab-header.is-active::before { inset-inline-start: -12px; mask: radial-gradient(circle at 0 0, transparent 11.5px, #000 12px); }
.theme-dark .mod-root .workspace-tab-header.is-active::after { inset-inline-end: -12px; mask: radial-gradient(circle at 100% 0, transparent 11.5px, #000 12px); }
.theme-dark .mod-root .workspace-tab-header-container { padding-left: 14px; }
.theme-dark :is(.menu, .modal, .prompt, .suggestion-container) { box-shadow: 0 14px 40px rgba(0, 0, 0, .40); }
.theme-dark .markdown-rendered pre { border-radius: 10px; }
.theme-dark .markdown-source-view.mod-cm6 .cm-line.HyperMD-codeblock-begin { border-radius: 10px 10px 0 0; }
.theme-dark .markdown-source-view.mod-cm6 .cm-line.HyperMD-codeblock-end { border-radius: 0 0 10px 10px; }
/* Window buttons are pearls */
.theme-dark .titlebar-button-container.mod-right { gap: 8px; padding-right: 14px; align-items: center; background: transparent; }
.theme-dark .titlebar-button-container.mod-right .titlebar-button { width: 13px; height: 13px; padding: 0; border-radius: 50%; background: radial-gradient(circle at 38% 30%, #e2f3ef, #7da7a2); box-shadow: 0 1px 1px rgba(0, 0, 0, .3); }
.theme-dark .titlebar-button-container.mod-right .titlebar-button svg { opacity: 0; }
.theme-dark .titlebar-button-container.mod-right .titlebar-button:hover { background: radial-gradient(circle at 38% 30%, #e2f3ef, #56c8cd); }
.theme-dark .titlebar-button-container.mod-right .titlebar-button.mod-close:hover { background: radial-gradient(circle at 38% 30%, #fbe5dc, #ec967a); }
"""
for name in "PAGE SHEET LIFT DEEP WELL INK SOFT DIM FAINT TEAL_DEEP TEAL GOLD GREEN BLUE KEY NAME TYPE TEXT NUMBER NOTE SIGN META BAD".split():
    css = css.replace(f"@{name}@", globals()[name])
assert "@" not in css, "a colour is missing"
grain = subprocess.run(["magick", str(HERE.parent / "style-night/contents/images/flecks.png"), "-crop", "256x256+0+0", "+repage", "-quality", "60", "webp:-"], capture_output=True, check=True).stdout
css = css.replace("%FLECKS%", "data:image/webp;base64," + base64.b64encode(grain).decode())
to = HERE / "obsidian/Sand Glass Night"; to.mkdir(parents=True, exist_ok=True)
(to / "theme.css").write_text(css)
(to / "manifest.json").write_text(json.dumps({"name": "Sand Glass Night", "version": "1.0.0", "minAppVersion": "1.0.0", "author": "Sand Glass"}, indent=1) + "\n")
