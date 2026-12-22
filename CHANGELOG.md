# Changelog

One version per prompt, all on 2026-12-22 (IST). Prompts are paraphrased. Messages sent while work was running have their own version, though the work was often done together.

## The mockup

| Version | Time | Asked | Done |
|---|---|---|---|
| v1 | 16:51 | Asked when the Oxygen Labs glass look could be used | Research: a mockup, nothing to install yet |
| v2 | 17:07 | Shared the mockup: that exact look, not old Oxygen | Studied it; proposed building it as a Union theme |
| v3 | 17:11 | Asked about the Oxygen Labs repository | Explained what it holds and what it does not |
| v4 | 17:13 | Keep the current look one click away, then start | `kde-look` save/restore, "Restore Tide Look", first theme preview |
| v5 | 17:24 | Heavier texture; preview lacked transparency | Stronger grain, more glass |
| v6 | 17:34 | Crude, grain too heavy, sidebar tab must flow into the page | Toned down the grain; flowing tab; fixed grey "glass" |
| v7 | 17:35 | The mockup is so much cleaner | Measured the theme against the mockup |
| v8 | 17:40 | Learn from the KDAB talk and Fila's blog post | Reworked materials and light |
| v9 | 17:52 | Sidebar pills, spacing, icons; add refraction, settings, dialogs, dark mode | All added, first versions; KWin glass effect |
| v10 | 18:17 | Approval | No change |
| v11 | 18:20 | Dark is it; apply it everywhere | Dolphin, digiKam, Vesktop, Firefox, title bar; guarded switch at login; Union crash fixed |
| v12 | 18:27 | Changes not visible in Firefox | Explained they were staged until login |
| v13 | 18:31 | Which login? | Explained: the KDE session |
| v14 | 18:32 | Save progress | Status file and session log |

## First real login

| Version | Time | Asked | Done |
|---|---|---|---|
| v15 | 18:44 | Dolphin: address bar overlap, old search bar, back buttons, more | Fixed; glass Konsole, new Firefox tab, task bar, start menu |
| v16 | 19:26 | Disk bar spacing, softer hovers, try a skeuomorphic task bar | Spacing and hovers; keys-and-wells task bar; start menu fork with a duck |
| v17 | 19:43 | Discord: buttons, bland page, sharp corners, one-pixel gap | Stone page, pearls, rounded corners, gap closed; blank Vesktop fixed |
| v18 | 19:44 | A stray border | Removed |
| v19 | 19:46 | Same fix in another place | Applied |
| v20 | 19:48 | Desktop feels like 60 Hz | Traced to blur on every frame |
| v21 | 20:00 | Move it to the GPU, blur less often, drop costly hover light | Blur cache; NVIDIA draws when a monitor is on it; light removed |
| v22 | 20:15 | Unfocused Dolphin glitch, card-like notifications, redesign the task bar | Fixed; frosted notifications; hanging stone tab bar |
| v23 | 20:16 | Pasted Discord's settings page structure | Styled the settings window |
| v24 | 20:17 | Leftover glitches; what if the screen goes black? | Fixed; `sg-rescue` and automatic fallback |

## Task bar and start menu

| Version | Time | Asked | Done |
|---|---|---|---|
| v25 | 20:42 | The hanging tab is uncanny | Showed three rendered choices |
| v26 | 20:45 | Picked B | Island task bar |
| v27 | 20:51 | Hide it until hovered | Auto-hide |
| v28 | 20:53 | Tray takes too much room | Only sound and Wi-Fi outside |
| v29 | 20:54 | Date and time stacked | Two-line clock |
| v30 | 20:54 | App icons too wide | Tighter icons |
| v31 | 20:55 | Left and right sides cramped | Added a spacer |
| v32 | 21:02 | Start menu looks bad next to the task bar | Restyled to match |
| v33 | 21:04 | Bigger name; button should feel pressed | Done |
| v34 | 21:04 | Firefox too bright | Darkened a little |
| v35 | 21:06 | A Discord bug | Fixed |

## The other apps

| Version | Time | Asked | Done |
|---|---|---|---|
| v36 | 21:09 | Same look for Claude Desktop, VS Code, Kate, VLC, mpv, Obsidian | First versions of all six |
| v37 | 21:13 | Vesktop's icon is ugly | New icon |
| v38 | 21:19 | VLC: side bars and tiny icons | Edge-to-edge video, bigger controls |
| v39 | 21:24 | Obsidian's page lacks the dark glass | Same stone as Dolphin and Discord |
| v40 | 21:26 | Claude Desktop unchanged | Explained: needs a login |

## Publishing

| Version | Time | Asked | Done |
|---|---|---|---|
| v41 | 21:33 | Login screen, jumping toggle, icons, cursors, design lint, GitHub | All done; portable build and install; private repo |
| v42 | 21:38 | Own prompts in Claude Code are a grey block | Claude Code theme |
| v43 | 21:46 | Screenshots for r/unixporn, with terminal apps | Themed terminal apps; four scenes |
| v44 | 21:59 | Love the icons; stone slightly overdone; new tab icons | A colour per app, fewer specks, new tab tiles |
| v45 | 22:03 | Menu picture sits high; blue profile picture | Lowered; recoloured |
| v46 | 22:07 | Duck button isn't it; alignment; find the wallpaper's artist | Four button choices; artist not found |
| v47 | 22:10 | Firefox tiles look childish | White silhouettes on glass |
| v48 | 22:17 | Change the font; more icons; white duck as start button | Hanken Grotesk, ComfyUI and Unsloth icons, duck button |
| v49 | 22:24 | Border round the button; tray icon still bad | Bare duck; white Vesktop tray icon |
| v50 | 22:27 | Instrument Sans is better; busier CPU graph in screenshots | Font switched; screenshots retaken under load |
| v51 | 22:28 | Screenshots without logging in? | Already done in the hidden test desktop |
| v52 | 22:32 | Before/after against stock KDE | Pictures and a wipe video |
| v53 | 22:45 | Update GitHub and make it public | Clean single commit, tested from a fresh copy, published |

## After the release

| Version | Time | Asked | Done |
|---|---|---|---|
| v54 | 23:00 | Looking back at it | No change |
| v55 | 23:05 | List every feature and bug; drop the black-screen notes | Listed; notes cleared |
| v56 | 23:22 | Discord voice buttons were missed | Quiet pebbles instead of teal pills |
| v57 | 23:24 | Push it | Pushed |
| v58 | 23:31 | Fix the error banner | Rounded, tinted banners |
| v59 | 23:36 | Show it; always commit | Preview picture; committed |
| v60 | 23:38 | Push | Pushed |
| v61 | 23:55 | Keep a changelog, one version per prompt | This file |
