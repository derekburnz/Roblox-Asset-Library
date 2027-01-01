#!/usr/bin/env python3
"""pack.py: copy the reusable work of the game repo derekburnz/Clean-a-Cat into this library.

    python3 -I clean-a-cat/_pack/pack.py <path to a Clean-a-Cat checkout>            pack (or top up)
    python3 -I clean-a-cat/_pack/pack.py <path to a Clean-a-Cat checkout> --dry-run  only say what would happen

What it does, in order:
  1. Lists every tracked file of the game repo (`git ls-files`) and sends each one through RULES below. The first
     rule that fits decides: a place in this library, or "left out" with a reason. A file no rule fits stops the run,
     so nothing is copied or dropped by accident.
  2. Removes the files the last run wrote (the old manifest), then copies the new set. Hand-written files (the
     READMEs, this folder) are never in the manifest, so a top up leaves them alone.
  3. In every copied text file, takes out the game's universe, place and group ids (IDS below).
  4. In every copied Markdown page, rewrites each relative link: to the file's new place here when it was copied, and
     to the game repo at the packed commit when it was not. A link that was already broken is left and reported.
  5. Puts right the few wrong statements listed in CORRECTIONS (a license named wrongly).
  6. Writes `manifest.tsv` (game repo path, path here), `left-out.tsv` (game repo path, reason) and `report.md`.

`unpack.py` reads the manifest the other way and puts any part back into the game repo's own layout, which is what
the generators, checks and tests expect.

Nothing here needs the network. Python 3.10 or newer, standard library only.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIB = HERE.parents[1]  # the library repo's root
PACK = "clean-a-cat"  # the pack folder, under the library root
GAME_REPO = "derekburnz/Clean-a-Cat"

# The model families: CleanACat_<Key>_<Name> goes to models/<folder>/.
FAMILY = {
    "Cat": "cats",
    "Pet": "pets",
    "NPC": "npcs",
    "Prop": "props",
    "Area": "areas",
    "Theme": "themes",
    "Outfit": "outfits",
    "Build": "builds",
    "Tool": "tools",
    "Station": "stations",
    "Bow": "bows",
    "Decor": "decor",
}
FAM = "(" + "|".join(FAMILY) + ")"


def family(m: re.Match, sub: str = "") -> str:
    return f"{PACK}/models/{FAMILY[m.group(1)]}/{sub}{m.group(0).rsplit('/', 1)[1]}"


# Reasons for leaving a file out. The report groups by these.
OUT_SETUP = "agent setup (skills, helper roles, hooks, settings): it lives in derekburnz/Roblox-Game-Template"
OUT_TRANSCRIPT = "other people's videos written out as text: not ours to publish again"
OUT_GOLIVE = "one note per live switch: only means something inside the game repo"
OUT_CAPTURE = "playtest screenshots: a screen can show a player's name"
OUT_MONEY = "names an ad budget figure, and money numbers stay out of public repos"
OUT_STUDIO = "one-off Studio check reports with screenshots: a screen can show a player's name"

# (regex on the game repo path, where it goes). Where it goes is a template for re.sub, a function of the match, or
# ("out", reason). First match wins. Paths on the right are from the library root.
RULES: list[tuple[str, object]] = [
    # ---- the vault: its own top-level folder, so Obsidian can open it
    (r"library/vault/(.*)", r"vault/\1"),
    # ---- models
    (rf"assets/clean-a-cat/rbx/CleanACat_{FAM}_[^/]*\.model\.json", lambda m: family(m)),
    (r"assets/clean-a-cat/rbx/([^/]*)", rf"{PACK}/models/data/\1"),
    (rf"assets/clean-a-cat/exports/CleanACat_{FAM}_[^/]*\.fbx", lambda m: family(m, "fbx/")),
    (r"assets/clean-a-cat/exports/([^/]*)", rf"{PACK}/models/build-report/\1"),
    (rf"docs/concepts/clean-a-cat/previews/CleanACat_{FAM}_[^/]*\.png", lambda m: family(m, "previews/")),
    (r"docs/concepts/clean-a-cat/(.*)", rf"{PACK}/models/concepts/\1"),
    (r"assets/clean-a-cat/blender/(.*)", rf"{PACK}/models/blender-generators/\1"),
    # the one outside script the model gate imports (MIT, its LICENSE comes with it)
    (r"\.claude/skills/blender-asset-qa/(LICENSE|scripts/.*)", rf"{PACK}/models/blender-generators/_third_party/blender-asset-qa/\1"),
    # ---- menus
    (r"games/clean-a-cat/src/client/UI/(.*)", rf"{PACK}/menus/luau-ui-kit/\1"),
    (r"assets/clean-a-cat/ui/icons/(.*)", rf"{PACK}/menus/icons/\1"),
    (r"assets/clean-a-cat/ui/(.*)", rf"{PACK}/menus/mockups/\1"),
    # ---- effects and sound
    (r"games/clean-a-cat/src/client/Effects/(.*)", rf"{PACK}/effects/luau-effects/\1"),
    (r"games/clean-a-cat/src/client/Audio/(.*)", rf"{PACK}/audio/luau-audio/\1"),
    (r"assets/clean-a-cat/audio/(.*)", rf"{PACK}/audio/\1"),
    (r"\.claude/skills/audio-pipeline/scripts/(audio_gate\.py)", rf"{PACK}/audio/\1"),
    # ---- store art and videos
    (r"assets/clean-a-cat/store/(.*)", rf"{PACK}/thumbnails-and-icons/store/\1"),
    (r"library/areas/model/store-art/(.*)", rf"{PACK}/thumbnails-and-icons/home-thumbnails/\1"),
    (r"library/areas/growth/store-page-uploads/(.*)", rf"{PACK}/thumbnails-and-icons/store-page-uploads/\1"),
    (r"library/areas/motion-fx/video-tools/(.*)", rf"{PACK}/video-kit/video-tools/\1"),
    (r"library/areas/growth/story-kit/(.*)", rf"{PACK}/video-kit/story-kit/\1"),
    (r"library/areas/growth/videos/(.*)", rf"{PACK}/video-kit/videos/\1"),
    # ---- code
    (r"games/clean-a-cat/src/(client|server|shared)/(.*)", rf"{PACK}/code/\1/\2"),
    (r"games/clean-a-cat/tests/(.*)", rf"{PACK}/code/tests/\1"),
    (r"games/clean-a-cat/tools/(.*)", rf"{PACK}/code/tools/\1"),
    (r"games/clean-a-cat/([^/]*)", rf"{PACK}/code/\1"),
    (r"(rokit\.toml|\.gitattributes|\.gitignore)", rf"{PACK}/code/repo-root/\1"),
    (r"\.github/workflows/(.*)", rf"{PACK}/code/workflows/\1"),
    (r"\.github/scripts/(.*)", rf"{PACK}/code/workflows/scripts/\1"),
    (r"\.github/(.*)", rf"{PACK}/code/workflows/\1"),
    # ---- left out
    (r"\.claude/.*", ("out", OUT_SETUP)),
    (r"library/areas/growth/transcripts/.*", ("out", OUT_TRANSCRIPT)),
    (r"docs/growth/go-live/.*", ("out", OUT_GOLIVE)),
    (r"docs/playtests/captures/.*", ("out", OUT_CAPTURE)),
    (r"library/areas/sync/studio-reports/.*", ("out", OUT_STUDIO)),
    (r"library/areas/growth/past-work/video-takeaways-2026-12-05\.md", ("out", OUT_MONEY)),
    # ---- guides: the rest of library/ and docs/ keep their shape, so the pages still link to each other
    (r"library/CLAUDE\.md", rf"{PACK}/guides/library/README.md"),
    (r"library/(.*)", rf"{PACK}/guides/library/\1"),
    (r"docs/(.*)", rf"{PACK}/guides/docs/\1"),
    (r"CLAUDE\.md", rf"{PACK}/guides/game-repo-CLAUDE.md"),
    (r"AGENTS\.md", rf"{PACK}/guides/game-repo-AGENTS.md"),
    (r"README\.md", rf"{PACK}/guides/game-repo-README.md"),
    (r"assets/README\.md", rf"{PACK}/guides/game-repo-assets-README.md"),
    (r"LICENSE", rf"{PACK}/LICENSE"),
]

# A file with one of these names would change how git or an agent treats this library, so it is renamed on the way in.
RENAME = {".gitignore": "dot-gitignore", ".gitattributes": "dot-gitattributes", ".styluaignore": "dot-styluaignore",
          "CLAUDE.md": "CLAUDE-of-that-folder.md", "AGENTS.md": "AGENTS-of-that-folder.md"}

# The game's own ids. Not secret, but a copied script must never reach the old game by itself, so they are taken out
# (the first pack did the same). In pages they become a name in angle brackets, in code a 0.
IDS = {
    "10778773655": "<LIVE_UNIVERSE_ID>",
    "79301459457383": "<LIVE_PLACE_ID>",
    "10778775478": "<DEV_UNIVERSE_ID>",
    "111265803618777": "<DEV_PLACE_ID>",
    "107520049": "<GROUP_ID>",
}
ID_RE = re.compile(r"(?<![0-9])(" + "|".join(IDS) + r")(?![0-9])")
PAGE_EXT = {".md", ".txt", ".html", ".htm"}
TEXT_EXT = PAGE_EXT | {".luau", ".lua", ".py", ".sh", ".ps1", ".yml", ".yaml", ".json", ".toml", ".js", ".mjs", ".css",
                       ".tsv", ".csv", ".patch", ".svg", ".xml", ""}
# Model files are big and hold no ids: skip them in the text pass.
SKIP_TEXT = re.compile(r"\.model\.json$|/build-report/manifest\.json$")

# The vault script looks for `library/vault` two folders above itself. Here the vault is a top-level folder with the
# script inside it, so the copy in `vault/_tools/` gets these lines instead (the plain copy stays in guides/).
VAULT_TOOL_SRC = "library/_tools/vault.py"
VAULT_TOOL_DST = "vault/_tools/vault.py"
VAULT_TOOL_OLD = """ROOT = Path(__file__).resolve().parents[2]
VAULT = ROOT / "library" / "vault"
MEMORY = ROOT / "library" / "memory"
"""
VAULT_TOOL_NEW = """ROOT = Path(__file__).resolve().parents[2]
VAULT = ROOT / "library" / "vault"
MEMORY = ROOT / "library" / "memory"
if not VAULT.is_dir():
    # Roblox-Asset-Library layout: vault/_tools/vault.py, the vault is the folder above this one.
    VAULT = Path(__file__).resolve().parents[1]
    ROOT = VAULT.parent
    MEMORY = ROOT / "clean-a-cat" / "guides" / "library" / "memory"
"""
VAULT_HOME = "vault/README.md"

# Wrong statements in copied files that this library must not repeat: (path here, old, new, why). Each is put right
# after the copy, so a top up keeps the fix until the game repo itself is fixed (then the old text is gone and the
# line is skipped).
CORRECTIONS = [
    (
        f"{PACK}/code/server/Vendor/ProfileStore.luau",
        "https://github.com/MadStudioRoblox/ProfileStore (MIT).",
        "https://github.com/MadStudioRoblox/ProfileStore (Apache-2.0, text in ProfileStore.LICENSE.md; the first two "
        "lines are ours).",
        "ProfileStore's own LICENSE is Apache-2.0, not MIT",
    ),
    (
        f"{PACK}/code/server/README.md",
        "(`ProfileStore.luau`, MIT)",
        "(`ProfileStore.luau`, Apache-2.0, text in `Vendor/ProfileStore.LICENSE.md`)",
        "ProfileStore's own LICENSE is Apache-2.0, not MIT",
    ),
]
VAULT_PREFACE = HERE / "vault-preface.txt"

LINK_RE = re.compile(r"(!?\[[^\]\n]*\]\()([^)\s]+)((?:\s+\"[^\"\n]*\")?\))")


def git(src: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(src), *args], check=True, capture_output=True, text=True).stdout


def route(path: str) -> tuple[str | None, str | None]:
    """(path here, None) or (None, reason left out)."""
    for pattern, target in RULES:
        m = re.fullmatch(pattern, path)
        if not m:
            continue
        if isinstance(target, tuple):
            return None, target[1]
        dst = target(m) if callable(target) else m.expand(target)
        head, _, name = dst.rpartition("/")
        if name in RENAME:
            dst = f"{head}/{RENAME[name]}"
        return dst, None
    raise SystemExit(f"pack.py: no rule fits {path}. Add one to RULES (a place, or left out with a reason).")


def is_text(dst: str) -> bool:
    return Path(dst).suffix.lower() in TEXT_EXT and not SKIP_TEXT.search(dst)


def scrub_ids(text: str, page: bool) -> tuple[str, int]:
    return ID_RE.subn((lambda m: IDS[m.group(1)]) if page else "0", text)


def rel(from_file: str, to_path: str) -> str:
    return os.path.relpath(to_path, os.path.dirname(from_file)).replace(os.sep, "/")


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    if len(args) != 1:
        print(__doc__)
        return 64
    src = Path(args[0]).resolve()
    sha = git(src, "rev-parse", "HEAD").strip()
    when = git(src, "log", "-1", "--format=%cs").strip()
    dirty = git(src, "status", "--porcelain").strip()
    if dirty:
        raise SystemExit("pack.py: the game repo checkout has changes that are not committed. Pack from a clean commit.")
    files = [f for f in git(src, "ls-files", "-z").split("\0") if f]

    manifest: dict[str, str] = {}
    left: dict[str, str] = {}
    for f in files:
        dst, why = route(f)
        if dst is None:
            left[f] = why or ""
        else:
            manifest[f] = dst
    taken = Counter(manifest.values())
    twice = [d for d, n in taken.items() if n > 1]
    if twice:
        raise SystemExit(f"pack.py: two files would land on {twice[:5]}")

    # Folders of the game repo, for links that point at a folder.
    src_dirs: dict[str, set[str]] = defaultdict(set)  # game repo folder -> folders here that hold its files
    for f, d in manifest.items():
        sp, dp = f.split("/")[:-1], d.split("/")[:-1]
        # walk up both paths while the names match: library/areas/ui/traps -> .../guides/library/areas/ui/traps
        while sp and dp and sp[-1] == dp[-1]:
            src_dirs["/".join(sp)].add("/".join(dp))
            sp, dp = sp[:-1], dp[:-1]
    all_src_dirs = {"/".join(f.split("/")[:i]) for f in files for i in range(1, f.count("/") + 1)}

    print(f"pack.py: {GAME_REPO} at {sha[:7]} ({when}): {len(files)} files, {len(manifest)} copied, {len(left)} left out")
    if dry:
        for folder, n in sorted(Counter("/".join(d.split("/")[: 3 if d.startswith(PACK + "/") else 1]) for d in manifest.values()).items()):
            print(f"  {n:5d}  {folder}")
        for why, n in Counter(left.values()).most_common():
            print(f"  left out {n:5d}  {why}")
        return 0

    # 2. remove what the last run wrote, then copy
    old = HERE / "manifest.tsv"
    if old.exists():
        for line in old.read_text(encoding="utf-8").splitlines()[1:]:
            path = LIB / line.split("\t")[1]
            if path.is_file():
                path.unlink()
        for top in (LIB / PACK, LIB / "vault"):  # folders the old set left empty
            for folder in sorted((p for p in top.rglob("*") if p.is_dir()), reverse=True):
                if not any(folder.iterdir()):
                    folder.rmdir()
    for f, d in manifest.items():
        out = LIB / d
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src / f, out)
        shutil.copymode(src / f, out)

    # 3 and 4. ids out, links kept working
    ids_out: list[tuple[str, int]] = []
    link_stats = Counter()
    broken: list[tuple[str, str]] = []
    blob = f"https://github.com/{GAME_REPO}/blob/{sha}/"
    tree = f"https://github.com/{GAME_REPO}/tree/{sha}/"
    for f, d in manifest.items():
        if not is_text(d):
            continue
        path = LIB / d
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        new, n = scrub_ids(text, Path(d).suffix.lower() in PAGE_EXT)
        if n:
            ids_out.append((d, n))
        if d.endswith(".md"):
            def fix(m: re.Match) -> str:
                target = m.group(2)
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith(("#", "<")):
                    return m.group(0)
                raw, _, anchor = target.partition("#")
                anchor = "#" + anchor if anchor else ""
                if raw.startswith("/"):
                    goal = raw.lstrip("/")
                else:
                    goal = os.path.normpath(os.path.join(os.path.dirname(f), raw)).replace(os.sep, "/")
                goal = goal.rstrip("/")
                if goal.startswith(".."):
                    link_stats["outside the repo"] += 1
                    return m.group(0)
                if goal in manifest:
                    link_stats["to its new place"] += 1
                    return m.group(1) + rel(d, manifest[goal]) + anchor + m.group(3)
                if goal in all_src_dirs or goal in ("", "."):
                    here = src_dirs.get(goal, set())
                    if len(here) == 1:
                        link_stats["to its new place"] += 1
                        return m.group(1) + rel(d, next(iter(here))) + "/" + anchor + m.group(3)
                    link_stats["to the game repo"] += 1
                    return m.group(1) + tree + goal + anchor + m.group(3)
                if goal in left:
                    link_stats["to the game repo"] += 1
                    return m.group(1) + blob + goal + anchor + m.group(3)
                link_stats["already broken"] += 1
                broken.append((d, target))
                return m.group(0)

            new = LINK_RE.sub(fix, new)
        if new != text:
            path.write_text(new, encoding="utf-8")

    # derived files
    tool = (src / VAULT_TOOL_SRC).read_text(encoding="utf-8")
    if VAULT_TOOL_OLD not in tool:
        raise SystemExit(f"pack.py: {VAULT_TOOL_SRC} no longer has the folder lines this script swaps. Update VAULT_TOOL_OLD.")
    (LIB / VAULT_TOOL_DST).parent.mkdir(parents=True, exist_ok=True)
    (LIB / VAULT_TOOL_DST).write_text(tool.replace(VAULT_TOOL_OLD, VAULT_TOOL_NEW), encoding="utf-8")
    if VAULT_PREFACE.exists():
        home = (LIB / VAULT_HOME).read_text(encoding="utf-8")
        head, mark, body = home.partition("\n---\n")  # the page opens with its properties between two --- lines
        note = VAULT_PREFACE.read_text(encoding="utf-8").replace("{sha}", sha).replace("{short}", sha[:7]).replace("{when}", when)
        if mark:
            (LIB / VAULT_HOME).write_text(head + mark + "\n" + note.strip() + "\n" + body, encoding="utf-8")

    corrected = []
    for d, old, new, why in CORRECTIONS:
        path = LIB / d
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        if old in text:
            path.write_text(text.replace(old, new), encoding="utf-8")
            corrected.append((d, why))

    # 6. the records
    with (HERE / "manifest.tsv").open("w", encoding="utf-8") as out:
        out.write(f"# {GAME_REPO}@{sha} ({when})\there\n")
        for f in sorted(manifest):
            out.write(f"{f}\t{manifest[f]}\n")
    with (HERE / "left-out.tsv").open("w", encoding="utf-8") as out:
        out.write("# game repo path\treason\n")
        for f in sorted(left):
            out.write(f"{f}\t{left[f]}\n")

    def group(d: str) -> str:
        # The folder a copied file is counted under: two levels inside the pack, one outside. A loose file is itself.
        parts = d.split("/")
        depth = 3 if d.startswith(PACK + "/") else 1
        return "/".join(parts[:depth]) + ("/" if len(parts) > depth else "")

    by_folder = Counter(group(d) for d in manifest.values())
    size: Counter = Counter()
    for d in manifest.values():
        size[group(d)] += (LIB / d).stat().st_size
    lines = [
        "# Pack report",
        "",
        f"Written by `pack.py`. Game repo `{GAME_REPO}` at commit `{sha}` ({when}).",
        "",
        f"{len(files)} tracked files: {len(manifest)} copied, {len(left)} left out.",
        "",
        "## Copied",
        "",
        "| Folder or file here | Files | MB |",
        "|---|---|---|",
    ]
    lines += [f"| `{k}` | {n} | {size[k] / 1e6:.1f} |" for k, n in sorted(by_folder.items())]
    lines += ["", "## Left out", "", "| Files | Why |", "|---|---|"]
    lines += [f"| {n} | {why} |" for why, n in Counter(left.values()).most_common()]
    lines += [
        "",
        "## Ids taken out",
        "",
        "The game's universe, place and group ids, in " + str(len(ids_out)) + " files ("
        + str(sum(n for _, n in ids_out)) + " places). In a page they read `<LIVE_UNIVERSE_ID>`, `<LIVE_PLACE_ID>`, "
        "`<DEV_UNIVERSE_ID>`, `<DEV_PLACE_ID>` or `<GROUP_ID>`. In code they are `0`: set your own before a run.",
        "",
        "| File | Places |",
        "|---|---|",
    ]
    lines += [f"| `{d}` | {n} |" for d, n in sorted(ids_out)]
    if corrected:
        lines += ["", "## Corrections", "", "Wrong statements put right in the copy (`CORRECTIONS` in `pack.py`):", ""]
        lines += [f"- `{d}`: {why}" for d, why in corrected]
        lines += [""]
    lines += ["", "## Links in the copied pages", "", "| Links | What happened |", "|---|---|"]
    lines += [f"| {n} | {k} |" for k, n in link_stats.most_common()]
    if broken:
        lines += ["", "Already broken in the game repo (left as they were):", ""]
        lines += [f"- `{d}`: `{t}`" for d, t in sorted(set(broken))]
    (HERE / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"pack.py: wrote {len(manifest)} files; ids out of {len(ids_out)} files; links: {dict(link_stats)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
