# Clean a Cat pack

Everything reusable from the game **Clean a Cat**, saved when the game was left on Dec 31 2026. It was copied from the game repo `derekburnz/Clean-a-Cat` at commit `1d730a3`, plus a few finished files from the project's shared folder. The game repo was not changed.

It sits beside the first pack (Catch a Cat Cafe, the library's top-level folders) and uses the same folder names. Derek's preferences and the list of repeat mistakes are in the top-level [vault](../vault/README.md).

Tags: **Generic** works in any game as is, **Reskin** needs new names or colours, **Reference** is kept to read.

## Folders

| Folder | What is in it | Tag |
|---|---|---|
| [models/](models/README.md) | 1,120 Part-built models in 12 families: 109 cats in 7 poses each (clean, dirty, sitting, held), 41 pets, 45 people and helper kittens, 91 props, 32 areas (spa plots, street, town, garden, hotel), 30 room themes, 29 outfits, 29 spa builds, 25 wash tools, 15 stations, bows and signs. A picture sheet of every family, a Studio file of every family, 519 FBX, 543 previews, and the 99 Python generators that build all of it | rig and generators Generic, models Reskin |
| [menus/](menus/README.md) | The whole client UI in code (203 modules: window frame, HUD, toasts, gamepad and phone fit helpers, every screen), 982 icons and pictures drawn from the models, HTML mockups | kit Generic, screens Reskin |
| [effects/](effects/README.md) | 94 client effect modules: cat and customer motion, carry, foam and water, reveals, camera moves, cutscenes, presets | Generic after renames |
| [audio/](audio/README.md) | 56 original sounds and songs made from code (`synth/`), the license log, the audio gate and the client audio modules | Generic, all original |
| [code/](code/README.md) | The rest of the game: server services, shared rules, 598 test files, the cloud checks that test screens without Studio, Open Cloud scripts, every GitHub workflow | Generic after renames |
| [thumbnails-and-icons/](thumbnails-and-icons/README.md) | The store icon and thumbnails in every round, the 12 ad pictures of the last test, group and social art | Reference, lessons Generic |
| [video-kit/](video-kit/README.md) | The store page video (two finished cuts with their music), the cut and mix tools, the story video kit and the script of every social video | tools Generic |
| [guides/](guides/README.md) | The game's working library and documents: rules, area guides with their traps, growth playbooks, the design, decisions, reviews, the project memory copy | Reference |
| [_pack/](_pack/README.md) | The scripts that made this pack and the record of every file | Generic |

## How to use it
- **A model in Studio, no tools:** drag a file from [models/studio-files/](models/studio-files/) into Studio. Each holds one whole family.
- **A model in a Rojo project:** copy its `.model.json` into the folder your project maps to `ReplicatedStorage.Assets`. No upload is needed.
- **A tool that must run** (the model generators, the cloud checks, the tests): put the files back in the game repo's layout first with `python3 -I clean-a-cat/_pack/unpack.py <folder> <part>`. The tools were written for that layout.
- **A new game:** rename `CleanACat`, `clean-a-cat` and `Clean a Cat`, set your own ids (below), and upload sounds and pictures again under your own group.

## Ids and secrets
No secret is in this pack. The game's universe, place and group ids were taken out of 69 files: a page says `<LIVE_UNIVERSE_ID>`, `<LIVE_PLACE_ID>`, `<DEV_UNIVERSE_ID>`, `<DEV_PLACE_ID>` or `<GROUP_ID>`, and code has `0` there. The list is in [_pack/report.md](_pack/report.md). Uploaded asset ids (pictures, sounds, passes, badges) are still in the code as a record. They belong to the old group and do not load in another game.

## Left out
1,265 files of the game repo were left out, each for a reason, and so were some folders of the shared folder and of the PC. The list and the reasons: [LEFT-OUT.md](LEFT-OUT.md).

## License
[LICENSE](LICENSE) is the game repo's own: the code is MIT, and the models, pictures, sounds, videos and written content are Derek's with all rights reserved. Third-party files keep their own licenses, each beside its file: ProfileStore (Apache-2.0) and Trove and spr (MIT) in `code/`, the Blender check script (MIT) in `models/blender-generators/_third_party/`, and the Fredoka font license in the group art folder.
