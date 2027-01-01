# Code

The rest of Clean a Cat's code: the server, the shared rules, the tests, the tools and the workflows. The UI, the effects and the audio modules are in [../menus/](../menus/README.md), [../effects/](../effects/README.md) and [../audio/luau-audio/](../audio/luau-audio/README.md). Tag: Generic after renames.

| Folder | What |
|---|---|
| [server/](server/README.md) | 112 services (`Services/`), helpers (`Util/`, with `RateLimiter.luau`) and the vendored ProfileStore (`Vendor/`) |
| [client/](client/README.md) | 138 controllers (`Controllers/`, [their README](client/Controllers/README.md)) and the wash scene code (`Spa/`) |
| [shared/](shared/README.md) | 431 pure `<Thing>Rules` modules, the 937 live switches (`LiveFlagSwitches/`, one file each), the board's update notes (`BoardUpdates/`), and the base modules below |
| [tests/](tests/README.md) | `TestKit.luau` (a small TestEZ style framework that also runs in a plain Luau VM), `StudioRunner.luau` and 594 spec files |
| [tools/](tools/) | The pre-push check, the claim script, the vault checks, the git hook, `opencloud/` and `cloudcheck/` |
| [workflows/](workflows/) | Every GitHub workflow of the game, its scripts, the issue forms and the label list |
| `repo-root/` and the loose files | `rokit.toml`, the Rojo project files, `selene.toml`, `stylua.toml`, `check.sh` and `check.ps1` (the gate) |

## Worth taking first
| What | Where |
|---|---|
| Saves: ProfileStore behind one service, a schema with a version and migrations, a test that the live build can still read a new save | `server/Services/DataService.luau`, `shared/SaveSchema.luau`, `tests/specs/fixtures/`, `tools/live-save-fixture.sh` |
| Remotes: one typed list, argument guards, a rate limiter | `shared/Remotes.luau`, `shared/Guard.luau`, `server/Util/RateLimiter.luau` |
| Live switches: every feature off by default, flipped in a minute with no publish | `shared/LiveFlags.luau`, `shared/LiveFlagSwitches/`, `server/Services/LiveFlagService.luau`, `tools/opencloud/flags.sh`, `workflows/flags.yml` |
| Money: passes, products, receipts, the double buy guard, odds shown before a paid roll | `shared/Passes.luau`, `shared/Products.luau`, `server/Services/PassService.luau`, `CrateShopService.luau` |
| Funnels and telemetry | `server/Services/FunnelService.luau`, `EventFunnelService.luau`, `GoalFunnelService.luau` |
| Tests and screen checks with no Studio (Node only): unit specs, the UI gate at every device size, a random play of the whole server, leak, freeze, join, map and scene checks | [tools/cloudcheck/](tools/cloudcheck/README.md) |
| Open Cloud: publish, switches, badges, codes, health and error reads, a restart with a countdown, asset upload and permissions | `tools/opencloud/`, with the workflow of the same name in `workflows/` |
| Repo flow: auto-merge, the claim check, publish and publish watch, nightly checks, the vault workflows, the pre-push hook | `workflows/`, `tools/githooks/pre-push`, `tools/prepush.sh`, `tools/claim.sh` |

Vendored, each with its license text beside it: `server/Vendor/ProfileStore.luau` (Apache-2.0, `ProfileStore.LICENSE.md`), `shared/Vendor/Trove.luau` and `shared/Vendor/spr.luau` (MIT). The game's own note called ProfileStore MIT. Its repo says Apache-2.0, so the note is put right here.

## To run any of it
The tools were written for the game repo's layout. Put the files back first:

```sh
python3 -I clean-a-cat/_pack/unpack.py /tmp/cac clean-a-cat/code clean-a-cat/menus/luau-ui-kit clean-a-cat/effects clean-a-cat/audio/luau-audio clean-a-cat/models
cd /tmp/cac/games/clean-a-cat/tools/cloudcheck && npm ci && npm test
```

Tried from this pack on 2026-12-31 with Node 22: 594 spec files, 5,729 tests, 5,721 pass. The 8 that fail are in `AllPassesRules`, `ExpansionRules`, `NotifyRules` and `Passes`. They compare against the game's own ids, which read `0` here, and they pass again once real ids are set. Without `clean-a-cat/models` in the unpack, 10 more fail (`GrimeCoat`, `HotelHopRules`, `HotelPathRules`), since those read the model files.

The other checks in `tools/cloudcheck/` (the UI gate, the random play, leak, freeze and scene checks) were not run from the pack.

## In a new game
- Rename `CleanACat`, `clean-a-cat` and `Clean a Cat`.
- The universe, place and group ids read `0` in this code. Set your own where a script or workflow needs one ([../_pack/report.md](../_pack/report.md) lists each place).
- The workflows here are plain files, so they do not run in this repo. Move the ones you want to `.github/workflows/` of the new game and set its secrets there.
- `dot-gitignore`, `dot-gitattributes` and `dot-styluaignore` are the dot files, renamed so they do nothing here. `unpack.py` gives them their names back.

To read with the code: [the gameplay area guide](../guides/library/areas/gameplay/CONTEXT.md), [the tools area guide](../guides/library/areas/tools/CONTEXT.md), [the reviews](../guides/docs/reviews/) and [the shared rules](../guides/library/_shared/rules.md).
