#!/usr/bin/env bash
# studio-files.sh: build one Studio model file (.rbxm) per model family from the .model.json files, with Rojo.
#   bash clean-a-cat/_pack/studio-files.sh [path to rojo]
# Rojo 7.7.1 made the files in models/studio-files/. Get it from github.com/rojo-rbx/rojo/releases or `rokit install`.
set -euo pipefail
rojo=${1:-rojo}
models=$(cd "$(dirname "$0")/../models" && pwd)
work=$(mktemp -d)
mkdir -p "$models/studio-files"
for dir in "$models"/*/; do
	fam=$(basename "$dir")
	ls "$dir"*.model.json >/dev/null 2>&1 || continue
	cat >"$work/$fam.project.json" <<JSON
{ "name": "CleanACat_$fam",
  "globIgnorePaths": ["**/fbx", "**/fbx/**", "**/previews", "**/previews/**", "**/*.md", "**/*.jpg", "**/*.rbxm"],
  "tree": { "\$path": "$models/$fam" } }
JSON
	"$rojo" build "$work/$fam.project.json" -o "$models/studio-files/CleanACat_$fam.rbxm"
done
rm -r "$work"
