# Menus

The whole client UI of Clean a Cat, its pictures and its mockups.

| Folder | What | Tag |
|---|---|---|
| [luau-ui-kit/](luau-ui-kit/) | 203 Luau modules. Every screen is built in code, no Studio UI files | kit Generic, screens Reskin |
| [icons/](icons/) | 982 pictures, all drawn from the game's own models | Reskin |
| [mockups/](mockups/) | 80 files: HTML drafts of the screens with their kit and a check script | Generic kit, Reference screens |

## luau-ui-kit: start with these
| File | What it gives |
|---|---|
| `Kit.luau` | The palette, the one display font, rarity colours, the screen scale (design pixels on 1280 x 720), the 44 px tap floor, the 14 px text floor, outlines |
| `Window.luau`, `MenuFrame.luau`, `WindowTabs.luau`, `WindowDim.luau` | The window: body, title band, red X, picture tabs that join a few windows, the dark sheet behind |
| `ToastCard.luau` | Short notices as small cards at the top right, not bars across the screen |
| `Comfort.luau` | The player's own Roblox settings (less motion, less see-through) read in one place |
| `GamepadNav.luau`, `PadMenu.luau`, `PadKey.luau` | Every window and the HUD with a controller alone, with button hints |
| `DeviceWords.luau` | Guide lines that say Tap, Click or Press for the player's device |
| `SmallFit.luau`, `HudSize.luau`, `ShortText.luau` | Small phone fit, a HUD size the player picks, fewer words |
| `TextInk.luau`, `ButtonInk.luau`, `Contrast.luau` | One outline for every word, readable button words, stronger menu contrast |
| `Dropdown.luau`, `ScrollTrack.luau`, `MoreBelow.luau`, `SureButton.luau`, `BuyGuard.luau`, `OddsBadge.luau` | Shared parts: pick one menu, themed scroll bar, "more below" mark, the second tap button, double buy guard, the odds badge |
| `Motion.luau`, `Spotlight.luau`, `GuideArrow.luau`, `Preload.luau`, `LoadingScreen.luau` | Window pop and button press, the tutorial dim and arrow, picture preload, the loading screen |
| `HUD/` | 32 modules of the heads-up display: coin tile, quest tracker, tool row, wash meter, step list, side buttons |

The other modules are the game's screens (shop, crates, pets, cat index, quests, Cat Pass, hotel, helpers, build, recap, settings). Each names its switch and its issue in the comment at its top.

How they fit the rest of the code:
- UI never fires a remote. A controller in [../code/client/Controllers/](../code/client/Controllers/README.md) does, and calls the UI to show things.
- The numbers and rules of a screen are pure modules named `<Thing>Rules` in [../code/shared/](../code/shared/README.md), each with a spec in [../code/tests/](../code/tests/README.md).
- Almost every module is behind a live switch read from `Shared/LiveFlags`. In a new game, keep the switch or delete the check.
- The UI gate checks every screen at desktop, laptop, phone and tablet sizes without Studio: [../code/tools/cloudcheck/](../code/tools/cloudcheck/README.md).

The lessons behind them: [the UI area guide](../guides/library/areas/ui/CONTEXT.md), its traps ([gate](../guides/library/areas/ui/traps/gate.md), [HUD, join and flow](../guides/library/areas/ui/traps/hud-join-and-flow.md), [layout and text](../guides/library/areas/ui/traps/layout-and-text.md)) and Derek's UI preferences in the vault: [look](../../vault/preferences/ui-and-look.md), [menus and windows](../../vault/preferences/menus-and-windows.md), [menu screens](../../vault/preferences/menu-screens.md), [window parts](../../vault/preferences/window-parts.md).

## icons
| Folder | Files | What |
|---|---|---|
| [portraits/](icons/portraits/README.md) | 656 | Cat, pet and helper portraits, see-through |
| [shop/](icons/shop/README.md) | 173 | Tools, builds, themes, crates, outfits |
| [hud/](icons/hud/README.md) | 88 | HUD and menu pictures |
| `pass/`, `badges/`, `packs/`, `town/`, `expedition/` | 65 | Cat Pass rewards, badges, pack pictures, town stands, expedition |

The uploaded ids of these pictures are in `luau-ui-kit/PortraitIds.luau` and `MenuIcons.luau`. They belong to the old group, so upload the pictures again for a new game.

## mockups
- [screens/](mockups/screens/README.md): one HTML page per screen on `kit.css` and `kit.js`, which scale the page like the game and draw Roblox's own buttons on top. `check.mjs` checks them.
- `hud.html`, `decals/`, `spring-trial/`: the first HUD draft, sign pictures and the window motion trial.
