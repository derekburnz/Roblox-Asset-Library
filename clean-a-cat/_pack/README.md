# _pack: how this pack was made

Run again any time to top the pack up from a newer commit of the game repo.

| File | What |
|---|---|
| `pack.py` | Copies the game repo into this pack by the rules at its top (first rule that fits wins), takes the ids out, points Markdown links at their new place and writes the three records below. `python3 -I clean-a-cat/_pack/pack.py <game repo> [--dry-run]` |
| `unpack.py` | Puts files back in the game repo's layout so its tools run unchanged. `python3 -I clean-a-cat/_pack/unpack.py <target> [<part> ...] [--list]` |
| `sheets.py` | Draws the `sheet.jpg` of each model family from the `.model.json` files. Needs numpy and Pillow |
| `studio-files.sh` | Builds `models/studio-files/*.rbxm` with Rojo |
| `vault-preface.txt` | The note `pack.py` puts at the top of the vault's home page |
| `manifest.tsv` | Every copied file: game repo path, then its path here |
| `left-out.tsv` | Every file left out, with the rule that left it out |
| `extras.tsv` | The files that came from the project's shared folder, not the game repo |
| `added.tsv` | Files added here by hand that belong beside a copied file (the ProfileStore license text). `unpack.py` puts them back too |
| `report.md` | The last run: counts by folder, the ids taken out file by file, what happened to links |

## What a top-up does
1. Removes the files of the last `manifest.tsv` and copies again. Hand-written pages, the sheets, the Studio files and the extras are not in the manifest, so they stay.
2. Renames the dot files and the rule pages (`.gitignore` to `dot-gitignore`, `CLAUDE.md` to `CLAUDE-of-that-folder.md`) so they do nothing in this repo.
3. Replaces the game's universe, place and group ids: a named placeholder in pages, `0` in code. `pack.py` holds the ids it searches for. They are public numbers of the game's address, not secrets.
4. Writes the vault script's copy with its paths set for this repo.
5. Puts right the wrong statements listed in `CORRECTIONS` at the top of `pack.py` (ProfileStore was called MIT, it is Apache-2.0).

After a top-up, draw the sheets and build the Studio files again, then read `report.md` and screen what is new before a push. This repo is public.
