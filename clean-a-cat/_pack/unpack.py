#!/usr/bin/env python3
"""unpack.py: put packed files back into the game repo's own layout.

    python3 -I clean-a-cat/_pack/unpack.py <target folder> [<part> ...] [--list]

The pack sorts the game's files by kind (models, menus, code, ...). The generators, checks and tests were written for
the game repo's layout (`assets/clean-a-cat/blender`, `games/clean-a-cat/src`, ...). This script reads `manifest.tsv`
the other way and copies files to <target folder> under their game repo paths, so those tools run unchanged.

A part is the start of a path here or of a game repo path. No part means everything (about 580 MB).

    unpack.py /tmp/cac clean-a-cat/models/blender-generators clean-a-cat/models/data
        the model generators, ready for `python build_all.py --only Tux --no-fbx` in /tmp/cac/assets/clean-a-cat/blender
    unpack.py /tmp/cac games/clean-a-cat assets/clean-a-cat/rbx rokit.toml
        the whole Rojo project with its models, tests and tools
    unpack.py --list
        the parts, with file counts

What does not come back as it was: the game's universe, place and group ids (they are 0 or a name in angle brackets),
Markdown links (rewritten for this library), and the files the pack left out (`left-out.tsv`). To rename the game,
search for `CleanACat`, `clean-a-cat` and `Clean a Cat` after unpacking.

Standard library only.
"""

from __future__ import annotations

import shutil
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIB = HERE.parents[1]


def rows() -> list[tuple[str, str]]:
    # manifest.tsv is written by pack.py. added.tsv lists the few files added here by hand that belong beside a copied
    # file (a license text), in the same two columns.
    lines = (HERE / "manifest.tsv").read_text(encoding="utf-8").splitlines()[1:]
    if (HERE / "added.tsv").exists():
        lines += (HERE / "added.tsv").read_text(encoding="utf-8").splitlines()[1:]
    return [tuple(line.split("\t")) for line in lines if line]  # type: ignore[misc]


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--list" in sys.argv:
        count = Counter("/".join(here.split("/")[:3]) for _, here in rows())
        for part, n in sorted(count.items()):
            print(f"{n:6d}  {part}")
        return 0
    if not args:
        print(__doc__)
        return 64
    target, parts = Path(args[0]), [p.rstrip("/") for p in args[1:]]
    done = 0
    for game_path, here in rows():
        if parts and not any(p == x or x.startswith(p + "/") for p in parts for x in (game_path, here)):
            continue
        out = target / game_path
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(LIB / here, out)
        shutil.copymode(LIB / here, out)
        done += 1
    print(f"unpack.py: {done} files under {target}")
    return 0 if done else 1


if __name__ == "__main__":
    sys.exit(main())
