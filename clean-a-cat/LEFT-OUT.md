# What was left out, and why

## From the game repo
Counted by `_pack/pack.py`. The full list, file by file, is [_pack/left-out.tsv](_pack/left-out.tsv).

| Files | What | Why |
|---|---|---|
| 943 | `docs/growth/go-live/` | One note per live switch. They only mean something inside the game repo |
| 162 | `.claude/` (skills, helper roles, hooks, settings) | The agent setup lives in `derekburnz/Roblox-Game-Template`. Two scripts the assets need came along: the Blender check script and the audio gate |
| 85 | `docs/playtests/captures/` | Playtest screenshots. A screen can show a player's name |
| 49 | `library/areas/growth/transcripts/` | Other people's videos written out as text. Not ours to publish again |
| 25 | `library/areas/sync/studio-reports/` | One-off Studio reports with screenshots. A screen can show a player's name |
| 1 | `library/areas/growth/past-work/video-takeaways-2026-12-05.md` | It names an ad budget figure. Money numbers stay out of public repos |

A link to a left out page points at the game repo at the packed commit, so it still opens while that repo is public.

## From the project's shared folder
Only finished files were taken: the store page video with its music, the store art rounds, the ad test pictures, the group and social art and the winter event picture (`_pack/extras.tsv`).

| Left out | Why |
|---|---|
| `notes/growth-private/`, `decisions/answers/` | Private: money numbers and Derek's saved answers |
| `references/` | Screenshots and videos of other games. Not ours to publish |
| `inbox/`, `uploads/` | Derek's own screenshots and uploads. They can show account and player names |
| `work/3870-simple-videos/` (the finished social videos) | The story kit's notes name a music track from outside. Its license for a public copy is not known, so no finished social video is here. Their scripts and shot lists are in `video-kit/videos/` |
| `work/1798-page-video/` takes, drafts and the r15 gameplay cut | Raw and unfinished video, up to 50 MB a file. The two finished cuts are in `video-kit/page-video/` |
| `work/<issue>-<name>/` (about 240 folders), `archive/` | Before and after pictures and scratch files of single issues. What lasted is already in the game repo |
| `tools/` | Scratch scripts. The ones worth keeping were moved into the game repo's library and are in `guides/` and `video-kit/` |
| `notes/upload-ids/` | Lists of uploaded asset ids. The game repo's own lists are in `guides/library/areas/review-qa/upload-ids/` |
| `.zip` files | The same pictures again |

## From the PC (`Downloads`)
Nothing was taken from the PC.

| Left out | Why |
|---|---|
| `roblox/Clean-a-Cat/` | A working copy of the game repo. Its extra folders hold raw video takes, screen captures and scratch files |
| `roblox/*.rbxl`, `studio-places/` | Built place files. `rojo build` makes one from the code at any commit, and `models/studio-files/` holds every model for Studio |
| `images/` | Draft pictures from Google Flow, each with a screenshot of the Flow page that can show the signed-in account. The picked ones are in `thumbnails-and-icons/` |
| `roblox/Catch-a-Cat-Cafe/` | The first pack's game, not this one |
| Every other folder | Not about Roblox |

## Never in any of them
No key, token, password or login cookie was found in what was copied. A search for the shapes the game repo's own leak check looks for (keys, tokens, private keys, cookies, email addresses, Roblox profile links and user ids) found none.
