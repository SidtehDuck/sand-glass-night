"""Derive the Vesktop and Konsole styles from the user's Tide versions: python3 make_app_styles.py TIDE_LOOK_HOME"""
import base64, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).parent; TIDE = pathlib.Path(sys.argv[1])
s = (TIDE / ".config/vesktop/settings/quickCss.css").read_text()
s = re.sub(r"/\*.*?\*/", "/* Sand Glass Night: chat is the stone sheet, everything around it is glass. */", s, count=1, flags=re.S)
for name, value in (("--tide-0", "#172322"), ("--tide-1", "rgba(12, 39, 43, 0.34)"), ("--tide-2", "rgba(10, 18, 18, 0.72)")):
    s = re.sub(rf"({name}:\s*)[^;]+;", rf"\g<1>{value};", s)
for old, new in (("#1d7c81", "#349ca8"), ("#1a6f73", "#2d8894"), ("#239097", "#43aebb")):
    s = s.replace(old, new)
s += """
/* Shape */
html, body { font-family: Instrument Sans, "gg sans", sans-serif; }
#app-mount { background: linear-gradient(rgba(18, 56, 59, .55), rgba(10, 31, 34, .66)) !important; }
/* The page (chat, friends, shop) is one sheet with round corners; servers and channels lie on the glass, without lines. */
:root, .theme-dark, .theme-darker, .theme-midnight { --app-frame-border: transparent !important; --sg-gap: 8px;
  /* Stone with grain and two quiet lights, as in Dolphin. Fixed to the window, so the page and its tab show one continuous picture. */
  --sg-stone: url("@FLECKS@") fixed, radial-gradient(75vw 85vh at 300px 0, rgba(47, 180, 189, .22), transparent) fixed, radial-gradient(60vw 75vh at 100% 100%, rgba(232, 200, 122, .10), transparent) fixed, linear-gradient(#1c2b2a, #131f1f) fixed; }
[class*="base_"] > [class*="content_"] > [class*="page_"] { height: calc(100% - var(--sg-gap)) !important; width: calc(100% - var(--sg-gap) + 2px) !important; margin-left: -2px !important; border: none !important; border-radius: 14px !important; overflow: hidden !important; background: var(--sg-stone) !important; box-shadow: inset 0 1px rgba(168, 220, 212, .20), 3px 4px 12px rgba(0, 0, 0, .22) !important; }
[class*="chat_"], [class*="chatContent_"], [class*="page_"] [class*="container_"] > [class*="tabBody_"], [class*="page_"] section[class*="title_"] { background: transparent !important; border: none !important; }
[class*="page_"] section[class*="title_"] { box-shadow: none !important; }
/* No plates of their own under the lists or the chat: those had the square corners */
[class*="sidebarList_"], [class*="guilds_"], [class*="page_"] { --background-base-lower: transparent !important; --background-base-lowest: transparent !important; --background-secondary: transparent !important; --background-tertiary: transparent !important; --background-gradient-chat: transparent !important; --background-gradient-lower: transparent !important; --background-gradient-lowest: transparent !important; --bg-base-secondary: transparent !important; --bg-base-tertiary: transparent !important; }
[class*="sidebarList_"] :is(nav, header, ul, [class*="container_"], [class*="scroller_"], [class*="animatedContainer_"], [class*="headerContent_"]) { background-color: transparent !important; border-color: transparent !important; box-shadow: none !important; }
[class*="sidebarList_"] { background: transparent !important; border: none !important; }
[class*="sidebarList_"] header, [class*="sidebarList_"] [class*="header_"] { background: transparent !important; box-shadow: none !important; border: none !important; }
[class*="sidebar_"]::after { display: none !important; }

/* The open channel or conversation is a tab of that sheet. It reaches to the edge, with a curve above and below. */
[class*="sidebarList_"] [class*="scroller_"] { scrollbar-width: none !important; padding-right: 0 !important; }
[class*="sidebarList_"] li { margin-right: var(--sg-gap) !important; }
[class*="sidebarList_"] li :is([class*="modeSelected_"], [class*="interactiveSelected_"]) { position: relative !important; overflow: visible !important; background: none !important; }
[class*="sidebarList_"] li [class*="modeSelected_"] [class*="link_"] { background: none !important; }
[class*="sidebarList_"] li :is([class*="modeSelected_"], [class*="interactiveSelected_"])::after { /* the whole tab in one piece: a round left end, and the two curves at the page */
  content: ""; position: absolute; pointer-events: none; z-index: 0; inset: -14px calc(-1 * var(--sg-gap) - 2px) -14px 0; background: var(--sg-stone);
  --tab: linear-gradient(#000, #000); --bend: 16px;
  mask: radial-gradient(circle at 0 0, transparent 13.5px, #000 14px) right 0 top 0 / var(--bend) 14.5px no-repeat, radial-gradient(circle at 0 100%, transparent 13.5px, #000 14px) right 0 bottom 0 / var(--bend) 14.5px no-repeat,
    radial-gradient(circle at 11px 11px, #000 10.5px, transparent 11px) 0 14px / 11px 11px no-repeat, radial-gradient(circle at 11px 0, #000 10.5px, transparent 11px) 0 calc(100% - 14px) / 11px 11px no-repeat,
    var(--tab) 0 50% / 11.5px calc(100% - 49px) no-repeat, var(--tab) 100% 50% / calc(100% - 11px) calc(100% - 28px) no-repeat;
}
[class*="sidebarList_"] li :is([class*="modeSelected_"], [class*="interactiveSelected_"]) > :not([class*="unread"]) { position: relative; z-index: 1; } /* the unread dot keeps its own place */

/* The user's corner: one pebble with quiet buttons */
[class*="panels_"] { background: linear-gradient(rgba(58, 82, 79, .62), rgba(30, 47, 46, .72)) !important; border: 1px solid rgba(191, 238, 230, .14) !important; border-radius: 14px !important; box-shadow: 0 4px 10px rgba(0, 0, 0, .28) !important; overflow: hidden; }
[class*="panels_"] :is(button, [role="button"], [class*="button_"]) { background: transparent !important; box-shadow: none !important; border-radius: 9px !important; color: #a9c2bd; }
[class*="panels_"] :is(button, [role="button"], [class*="button_"]):hover { background: rgba(191, 238, 230, .10) !important; }
/* The settings window: solid deep glass, so that the chat does not shine through (a real blur is slow in Discord). */
[class*="modal_"]:has([class*="modalContentInner_"]) { background: radial-gradient(700px 420px at 8% 0, rgba(160, 235, 228, .12), transparent), linear-gradient(#17474b, #0b2528) !important; border: 1px solid rgba(191, 238, 230, .22) !important; border-radius: 18px !important; box-shadow: 0 24px 70px rgba(0, 0, 0, .5) !important; }
[class*="modalContent_"], [class*="modalContentInner_"] { background: transparent !important; border: none !important; }
:root, .theme-dark, .theme-darker, .theme-midnight { --text-brand: #7fd6d3 !important; --background-brand: #349ca8 !important; --badge-background-brand: #349ca8 !important; --control-brand-foreground: #7fd6d3 !important; }

/* Inside it: the list of pages lies on that glass, the page is a stone sheet, and the current entry is a tab of it.
 * The sheet has one even colour on the left, where the tab joins: this window is animated, so nothing can be fixed to the screen. */
[class*="modalContentInner_"] { --sg-page: #1c2b2a; --sg-reach: 15px; }
[class*="modalContentInner_"] aside[class*="sidebar_"] { background: transparent !important; border: none !important; }
[class*="modalContentInner_"] aside[class*="sidebar_"] ~ div { margin: 10px 10px 10px -2px !important; height: auto !important; border: none !important; border-radius: 16px !important; overflow: hidden !important;
  --background-base-low: transparent !important; --background-base-lower: transparent !important; --background-base-lowest: transparent !important; --background-primary: transparent !important; --border-subtle: rgba(168, 220, 212, .10) !important;
  background: url("@FLECKS@"), radial-gradient(70% 80% at 60% 0, rgba(47, 180, 189, .15), transparent), radial-gradient(60% 75% at 100% 100%, rgba(232, 200, 122, .09), transparent), var(--sg-page) !important; box-shadow: inset 0 1px rgba(168, 220, 212, .20), 3px 4px 12px rgba(0, 0, 0, .20) !important; }
[class*="modalContentInner_"] nav[class*="nav_"] { width: auto !important; margin-right: 0 !important; }
[class*="modalContentInner_"] [class*="navScroller_"] { width: 100% !important; box-sizing: border-box !important; scrollbar-width: none !important; scrollbar-gutter: auto !important; padding-right: 0 !important; mask: none !important; }
[class*="modalContentInner_"] ul[class*="sublist_"] { width: calc(100% - var(--sg-reach) - 4px) !important; margin-right: var(--sg-reach) !important; box-sizing: border-box !important; }
[class*="modalContentInner_"] li > [class*="item_"] { position: relative !important; border-radius: 11px !important; }
[class*="modalContentInner_"] li > [class*="item_"]:hover:not([class*="active_"]) { background: rgba(191, 238, 230, .06) !important; }
[class*="modalContentInner_"] li > [class*="item_"][class*="active_"] { background: none !important; overflow: visible !important; }
[class*="modalContentInner_"] li > [class*="item_"][class*="active_"]::after {
  content: ""; position: absolute; pointer-events: none; z-index: 0; inset: -14px calc(-1 * var(--sg-reach) - 4px) -14px 0; background: url("@FLECKS@"), var(--sg-page);
  mask: radial-gradient(circle at 0 0, transparent 13.5px, #000 14px) right 0 top 0 / 16px 14.5px no-repeat, radial-gradient(circle at 0 100%, transparent 13.5px, #000 14px) right 0 bottom 0 / 16px 14.5px no-repeat,
    radial-gradient(circle at 11px 11px, #000 10.5px, transparent 11px) 0 14px / 11px 11px no-repeat, radial-gradient(circle at 11px 0, #000 10.5px, transparent 11px) 0 calc(100% - 14px) / 11px 11px no-repeat,
    linear-gradient(#000, #000) 0 50% / 11.5px calc(100% - 49px) no-repeat, linear-gradient(#000, #000) 100% 50% / calc(100% - 11px) calc(100% - 28px) no-repeat;
}
[class*="modalContentInner_"] li > [class*="item_"] > * { position: relative; z-index: 1; }
[class*="modalContentInner_"] [class*="track_"] { background: rgba(191, 238, 230, .14) !important; border-radius: 1px !important; }
[class*="modalContentInner_"] [class*="thumb_"] { background: #5fd0d6 !important; border-radius: 1px !important; box-shadow: 0 0 6px rgba(95, 208, 214, .6) !important; }

/* Window buttons are pearls */
[class*="winButton_"] { width: 13px !important; height: 13px !important; margin: auto 4px !important; border-radius: 50% !important; background: radial-gradient(circle at 38% 30%, #e2f3ef, #7da7a2) !important; box-shadow: 0 1px 1px rgba(0, 0, 0, .3) !important; }
[class*="winButtons_"] { width: auto !important; gap: 0 !important; margin: 0 8px 0 6px !important; }
[class*="winButtons_"]::before { display: none !important; }
[class*="winButton_"] > svg { opacity: 0 !important; }
[class*="winButton_"]:hover { background: radial-gradient(circle at 38% 30%, #e2f3ef, #56c8cd) !important; }
[class*="winButtonClose_"]:hover { background: radial-gradient(circle at 38% 30%, #fbe5dc, #ec967a) !important; }
/* Messages: a soft round breath of light instead of full-width bars */
[class*="page_"] li > [class*="message_"] { border-radius: 12px !important; margin-inline: 8px !important; }
[class*="page_"] li > [class*="message_"]:hover { background: rgba(191, 238, 230, .035) !important; }
[class*="page_"] li > [class*="mentioned_"] { background: linear-gradient(90deg, rgba(232, 200, 122, .13), rgba(232, 200, 122, .03)) !important; }
[class*="page_"] [class*="mentioned_"]::before { background: linear-gradient(#f0d48c, #d9a95a) !important; width: 3px !important; border-radius: 2px !important; top: 8px !important; bottom: 8px !important; left: 3px !important; }
/* Reactions and the strip that appears over a message */
[class*="reactionMe_"] { background: rgba(67, 174, 187, .20) !important; border-color: rgba(67, 174, 187, .55) !important; }
[class*="reaction_"] { border-radius: 9px !important; }
/* The message box is a groove in the sheet, clear of its corners */
[class*="form_"] { padding-inline: 14px !important; }
[class*="form_"]::before { background: none !important; }
[class*="channelTextArea_"] [class*="scrollableContainer_"] { border-radius: 12px !important; background: linear-gradient(rgba(4, 14, 15, .62), rgba(10, 26, 27, .50)) !important; border: 1px solid rgba(191, 238, 230, .08) !important; box-shadow: inset 0 2px 6px rgba(0, 0, 0, .34); }
[class*="link_"], [class*="interactive_"] { border-radius: 11px !important; }
/* Login and loading: just the glass. Without a colour here a page that fails to start looks like an empty window. */
[class*="characterBackground"] > :is(svg, img, canvas, div[class*="artwork"]), [class*="authBox"] ~ canvas { display: none !important; }
[class*="authBox"] { background: linear-gradient(#1c2b2a, #131f1f) !important; border: 1px solid rgba(168, 220, 212, .20) !important; border-radius: 20px !important; box-shadow: 0 18px 50px rgba(0, 0, 0, .4) !important; }
button[class*="primary_"][class*="hasText_"], button[class*="colorBrand_"][class*="lookFilled_"] { background: linear-gradient(160deg, #5fbdb0, #43aebb 45%, #3e7aa0) !important; border-radius: 11px !important; }
/* voice panel: camera, screen, activities and soundboard are quiet pebbles, not teal pills */
[class*="panels_"] button[class][class*="lookFilled_"], [class*="panels_"] button[class][class*="primary_"], [class*="panels_"] [class*="actionButtons_"] button[class] { background: rgba(191, 238, 230, .08) !important; box-shadow: inset 0 1px 0 rgba(191, 238, 230, .10) !important; border-radius: 10px !important; color: #c3dad5 !important; }
[class*="panels_"] button[class][class*="lookFilled_"]:hover, [class*="panels_"] button[class][class*="primary_"]:hover, [class*="panels_"] [class*="actionButtons_"] button[class]:hover { background: rgba(191, 238, 230, .15) !important; }
::-webkit-scrollbar { width: 6px !important; background: transparent !important; }
::-webkit-scrollbar-track { background: transparent !important; border: none !important; }
::-webkit-scrollbar-thumb { background: rgba(150, 205, 198, .30) !important; border: none !important; border-radius: 3px !important; }
::-webkit-scrollbar-thumb:hover { background: rgba(67, 174, 187, .8) !important; }
"""
grain = subprocess.run(["magick", str(HERE.parent / "style-night/contents/images/flecks.png"), "-crop", "256x256+0+0", "+repage", "-quality", "60", "webp:-"], capture_output=True, check=True).stdout
s = s.replace("@FLECKS@", "data:image/webp;base64," + base64.b64encode(grain).decode())
(HERE / "vesktop/quickCss.css").write_text(s)
c = (TIDE / ".local/share/konsole/Tide.colorscheme").read_text()
# Background and opacity are the "terminal" colour of glass.ini, so the terminal and the glass around it are one.
c = c.replace("Description=Tide", "Description=Sand Glass Night").replace("Color=11,22,21", "Color=10,24,27").replace("Color=16,31,30", "Color=27,41,40")
c = c.replace("Color=70,190,190", "Color=127,214,211")
c = re.sub(r"Blur=.*", "Blur=false", re.sub(r"Opacity=.*", "Opacity=0.659", c))
for dim, clear in (("Color=70,150,190", "Color=126,192,236"), ("Color=110,180,215", "Color=160,212,246"), ("Color=127,153,149", "Color=156,182,178")):  # readable on glass
    c = c.replace(dim, clear)
(HERE / "konsole/SandGlassNight.colorscheme").write_text(c)
