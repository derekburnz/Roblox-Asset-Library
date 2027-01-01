---
name: carry-over
description: How to open this saved vault in Obsidian and how to start the next game from it.
tags: [vault, home]
---
# Carrying the vault to the next game

This folder is the vault of Clean a Cat, saved on 2026-12-31 when the game was left. [README.md](README.md) is its home page. It holds three things:

| Folder | What | Pages |
|---|---|---|
| [preferences/](preferences/) | Derek's calls, one line each with its date | 11 |
| [history/](history/) | His exact words behind each call | 12 |
| [recurring/](recurring/) | The mistakes that kept coming back, each with its check | 32 |

[checks.md](checks.md) is the one list a thread runs before a pull request, and [inbox.md](inbox.md) is where the nightly run leaves what a person must sort.

## Open it in Obsidian
1. Get the library: `git clone https://github.com/derekburnz/Roblox-Asset-Library`.
2. In Obsidian choose **Open folder as vault** and pick the `vault` folder. Search, backlinks and the graph then work on these pages.
3. To also follow the few links that leave the vault (area guides, the rules page), open the library's root folder as the vault instead.

Obsidian makes a settings folder named `.obsidian/` inside the folder it opens. It is in this repo's `.gitignore`, so it is never committed.

Every page has Obsidian properties at its top: `name`, `description`, `tags`, and on the pages the script reads, `areas` and `match`.

## Start a new game from it
1. Copy `preferences/`, `history/`, `recurring/`, `checks.md`, `inbox.md` and `README.md` into the new game repo as `library/vault/`.
2. Copy `_tools/vault.py` to `library/_tools/vault.py`. It finds the vault in either layout, so no edit is needed. Set the repo name it calls with the `GITHUB_REPOSITORY` variable, or change the default at its top.
3. Copy the two workflows from [../clean-a-cat/code/workflows/](../clean-a-cat/code/workflows/): `vault-issue.yml` (comments on each new issue with the checks and pages that fit it) and `vault-nightly.yml` (reads the day's review verdicts and the owner's new words).
4. Copy the scripted checks, [vault-checks.sh](../clean-a-cat/code/tools/vault-checks.sh) with its allow file, and call it from the pre-push script.
5. Go through the pages with the table below. Keep the pages about Derek and about Roblox work in general. Empty the game pages but keep their shape.
6. Run `python3 -I library/_tools/vault.py selftest`. It fails when a page lacks its properties or a checks line points at a missing page.

The skills that keep the vault current (`repeat-pass`, `routine-upkeep`) and the rules that tell every thread to read it are part of the agent setup, which lives in `derekburnz/Roblox-Game-Template`.

## Which pages carry over
This sorting is Claude's reading of the pages on 2026-12-31, not a call of Derek's.

| Page | Carries to a new game | Why |
|---|---|---|
| [talking-and-process](preferences/talking-and-process.md) | As it is | How he wants to be talked to and how threads run |
| [tools-and-skills](preferences/tools-and-skills.md) | As it is | Tools, checks, usage and models |
| [ui-and-look](preferences/ui-and-look.md) | Most lines | HUD, icons, buttons, colours and text for a phone game for young players |
| [menus-and-windows](preferences/menus-and-windows.md) | Most lines | Window size, place, opening and closing |
| [window-parts](preferences/window-parts.md) | Most lines | Claim buttons, reward cards, odds, arrows |
| [models-and-art](preferences/models-and-art.md) | Most lines | Model quality, pictures and store art; the cat lines are this game's |
| [game-and-store](preferences/game-and-store.md) | Most lines | Prices, odds, passes, the store page and going live |
| [menu-screens](preferences/menu-screens.md) | As reference | Calls on single screens of this game; a like screen in the next game starts from them |
| [pets-and-crates](preferences/pets-and-crates.md) | As reference | Pets, rarity and crate rolls in this game |
| [world-and-town](preferences/world-and-town.md) | As reference | This game's spa, town, props and signs |
| [wash-loop](preferences/wash-loop.md) | As reference | This game's core loop; the game feel lines are worth reading before any core loop |

The recurring pages are mistakes of the work, not of the game, so nearly all carry over: phone overlap and clipping, menus that open by themselves, HUD clutter, text where a picture is needed, merge conflicts in shared files, private data in a public repo, threads that stop early, fixes that did not hold. Each page names Clean a Cat cases as its proof. Keep the check, and let the Seen line start again at zero. Two pages are tied to this game's parts and are reference only: [station-ring-broken](recurring/station-ring-broken.md) and [save-mark-in-cleaned-table](recurring/save-mark-in-cleaned-table.md).

## Where the game repo paths are here
The pages name files by their path in the game repo. This library keeps the same files sorted by kind:

| Path in the game repo | Here |
|---|---|
| `library/vault/` | this folder |
| `library/_tools/vault.py` | [_tools/vault.py](_tools/vault.py) |
| `library/` (rules, area guides, memory copy) | [../clean-a-cat/guides/library/](../clean-a-cat/guides/library/) |
| `docs/` | [../clean-a-cat/guides/docs/](../clean-a-cat/guides/docs/) |
| `CLAUDE.md`, `AGENTS.md` | [game-repo-CLAUDE.md](../clean-a-cat/guides/game-repo-CLAUDE.md), [game-repo-AGENTS.md](../clean-a-cat/guides/game-repo-AGENTS.md) |
| `games/clean-a-cat/tools/` | [../clean-a-cat/code/tools/](../clean-a-cat/code/tools/) |
| `games/clean-a-cat/src/client/UI/` | [../clean-a-cat/menus/luau-ui-kit/](../clean-a-cat/menus/luau-ui-kit/) |
| `games/clean-a-cat/src/` (the rest) | [../clean-a-cat/code/](../clean-a-cat/code/) |
| `.github/workflows/` | [../clean-a-cat/code/workflows/](../clean-a-cat/code/workflows/) |
| `.claude/skills/` | not copied: `derekburnz/Roblox-Game-Template` |

The full list, file by file, is [../clean-a-cat/_pack/manifest.tsv](../clean-a-cat/_pack/manifest.tsv).

## Run the script here
`python3 -I vault/_tools/vault.py selftest` and `python3 -I vault/_tools/vault.py checks ui` work from the library's root with no network. `issue` and `nightly` read the game repo's issues through `gh`.
