#!/bin/bash
# 쓰는 법: run.sh <spec-distill 폴더> <결과 폴더> <케이스> <번째>
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
sd="$1"; out="$2/$3-$4"; c="$3"
grill="$(ls -d "$HOME"/.claude/plugins/cache/claude-plugins-official/mattpocock-skills/*/ | sort -V | tail -1)"
mkdir -p "$out"
"$here/make_repo.sh" "$c" "$out/repo"
cat "$here/common-persona.md" "$here/$c/persona.md" > "$out/persona.md"
python3 "$here/../drive.py" --plugin-dir "$sd" --plugin-dir "$grill" --cwd "$out/repo/work" \
  --prompt-file "$here/$c/request.md" --persona-file "$out/persona.md" --out "$out" \
  --stop-skill '^(?!.*(grilling|intent-sync))'
