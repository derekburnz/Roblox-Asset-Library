# Roblox Asset Library

Reusable assets, code and lessons from Derek's Roblox games, kept for the next one. The agent setup and workflows starter is `derekburnz/Roblox-Game-Template`, so this library holds what that template does not.

## What is here

| Where | What |
|---|---|
| The top-level folders (table below) | Pack 1, **Catch a Cat Cafe**: packed Nov 22 2026, topped up Nov 30. Game repo `derekburnz/Cat-Cafe` |
| [clean-a-cat/](clean-a-cat/README.md) | Pack 2, **Clean a Cat**: packed Dec 31 2026. Game repo `derekburnz/Clean-a-Cat`. It uses the same folder names inside, and has a picture sheet and a Studio file of every model family |
| [vault/](vault/README.md) | Derek's preferences by area and the mistakes that kept coming back, each with its check. Plain linked Markdown that opens in Obsidian. To start a new game with it: [vault/carry-over.md](vault/carry-over.md) |

Which pack to take from:
- Pack 2 is the newer one and was built on pack 1. Where both have the same kind of thing (UI kit, saves, remotes, live switches, cloud checks, workflows, model generators, audio synth), start with pack 2's.
- Pack 1 alone has the big outdoor maps, the wall and floor styles, the filler props, the render tools and the cat animations with a preview video of each.
- Pack 2 alone has the wash and spa models, dirty cats, crate pets, the store page video with its tools and the vault.

Tags used below: **Generic** works in any game as is, **Reskin** needs new names or colours, **Cat Cafe** is kept as reference.

## Pack 1 folders (Catch a Cat Cafe)

| Folder | What is in it | Tag |
|---|---|---|
| `models/cats/` | 462 cat models (walk, `_Sit` and `_Work` poses, every joint its own pivoted part), 40 accessories, 5 dragons | rig Generic, cats Cat Cafe |
| `models/areas/<area>/` | Whole maps: sets, backdrops, gates, night fences, nooks and camp bases for alley, park, woods, sewer, neighbourhood, town, town square, desert, snowy mountain, castle, ruins, water park, harvest hollow, snowglobe village, cherry blossom grove, rift run, plus the sky | Reskin |
| `models/filler/` | Area filler split into `signs-and-boards`, `lights-and-posts`, `plants-and-trees`, `fences-and-paths`, `street-props` and `decorations` | Generic |
| `models/cafe/` | Shop buildings and plots in four sizes, furniture, doors and cat flaps | Reskin |
| `models/stations/` | Stalls, booths, carts, spin wheel, arcade cabinet, leaderboard row, and `cannons/` for travel | Reskin |
| `models/items/` | Nets, bowls, food and drinks, crates (with golden twins), gifts, treats, props | Reskin |
| `models/npcs/` | Customers (standing and seated), townsfolk, dealer, collector, mystery visitor | Reskin |
| `models/materials-wall-floor-styles/` | 72 wall and floor style models, palette and textures | Generic |
| `models/render-tools/` | Blender scripts that turn any `.model.json` here into cut-outs and lit scenes for thumbnails and posters, plus the rainbow coat painter and the carried "loaf" pose | Generic |
| `models/blender-generators/` | The Python that builds every model above (`common.py` Builder, `palette.py`, `rbx_export.py`, `build_all.py`, QA and contact sheets). Change a palette or bevel and rebuild everything | Generic |
| `menus/luau-ui-kit/` | The whole client UI: `Theme`, `Scale` (phone sizing), `Components/` (MenuFamily, Modal, Panel, Button, gamepad nav, dim plus arrow, toasts) and 105 `Screens/` including AskCard and TipCard | Generic kit, Reskin screens |
| `menus/icons/` | Every UI icon set, store cards, currency icons, area pictures | Reskin |
| `menus/posters-and-loading/` | Update posters (up to Christmas Nov 29), loading screen news, event launch art | Cat Cafe |
| `menus/mockups/` | Design mockups and before and after pictures for every menu (`design-agent/`) | reference |
| `menus/UI-best-practices.md` | The written UI guide | Generic |
| `thumbnails-and-icons/` | Game icon history, Home thumbnail sets (up to the Christmas set of Nov 29), all dated store art (cast sheets, held cat turnarounds), the build scripts, the Home results reads, and `RESULTS.md` with what worked | lessons Generic |
| `effects/` | `luau-effects/` (tween and particle presets, guide arrow, cutscene shell, rarity glow, sky, card flips, cat motion), headless animation preview, trailer camera rig | Generic |
| `effects/cat-animations/` | Every cat animation as code (walk, gallop, companion follow, cafe walk with tray, sleep, loaf, stretch, groom, held in arms, stuck in a trap, being petted), with a preview video of each and a README table of which file and which `Presets` numbers make it | Generic |
| `code/` | Saving (ProfileStore, DataService, schema), typed remotes with rate limiter and guard, telemetry funnels, products and passes, codes, leaderboards, daily and playtime gifts, bug reports, perf watch, live flags, test kit, cloud checks (UI gate), Open Cloud scripts and every GitHub workflow | Generic after renames |
| `video-kit/` | The short video kit: blocky character with face sets, world sets from our models, shot list to frames, cut and mix tools, the playbook, and the worked videos. Sound effects left out (license unknown) | Reskin |
| `audio/` | 82 original sounds and music made from code (`synth/`), the upload script, audio gate and the client audio module | Generic, all original |
| `guides/` | Style guide (104 swatch palette), walking NPCs that never come apart (`customers-in-one-piece.md`), bugs never to repeat, module map, save safety, comps, monetization, onboarding funnel, store page, analytics plan | reference |

## How to use a model
- `.model.json` files are part built Roblox models. Drop one into a Rojo project (for example under `ReplicatedStorage.Assets`) or open it with Rojo. No uploads needed, so they work in any game.
- `.fbx` files are the mesh version. Import in Studio with the 3D Importer, Scale Unit Studs, and save as `.rbxm`.
- To restyle, edit the generator in `models/blender-generators/` and rerun `build_all.py` (needs Blender or the `bpy` pip module).
- GLB copies were left out; `build_all.py` rebuilds them.

## Ids and secrets
No secrets are in this repo. The universe, place and group ids were taken out: workflows read `vars.ROBLOX_UNIVERSE_ID`, `vars.ROBLOX_PLACE_ID` and `vars.ROBLOX_GROUP_ID`, shell scripts stop unless the id is set, and docs say `<UNIVERSE_ID>`, `<PLACE_ID>` or `<GROUP_ID>`. Uploaded Roblox asset ids (icons, sounds) belong to the old group and will not load in a new game until re uploaded. Pack 2 follows the same rule with its own placeholders, listed in [clean-a-cat/README.md](clean-a-cat/README.md#ids-and-secrets).

## To start a new game from this
1. Set up the game repo from `Roblox-Game-Template`.
2. Copy `code/` modules you need into `src/`, rename `CatCafe` prefixes, and move workflows from `code/workflows/` to `.github/workflows/`.
3. Copy `menus/luau-ui-kit/Theme.luau`, `Scale.luau` and `Components/` first; build screens on `MenuFamily`.
4. Pull models by folder and rebuild with new colours from `palette.py`.
5. Read `menus/UI-best-practices.md` and `thumbnails-and-icons/RESULTS.md` before the first menu and the first icon.
