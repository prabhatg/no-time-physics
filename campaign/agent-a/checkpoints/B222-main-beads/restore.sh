#!/bin/sh
set -eu
if [ "$#" -ne 1 ] || [ -e "$1" ]; then
  echo 'Usage: restore.sh <new-directory-that-does-not-yet-exist>' >&2
  exit 2
fi
case "${1}" in /*) target=$1 ;; *) target=$PWD/$1 ;; esac
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
bd_bin=$(command -v bd)
bd_version=$("$bd_bin" version)
case "$bd_version" in 'bd version 0.49.6 '*) ;; *) echo "Expected bd version 0.49.6; found $bd_version" >&2; exit 2 ;; esac
(cd "$here" && sha256sum -c snapshot.sha256)
mkdir "$target"
cd "$target"
git init -q
git config beads.role maintainer
"$bd_bin" --no-daemon init --prefix pub --backend sqlite --skip-hooks --skip-merge-driver --quiet
"$bd_bin" --no-daemon import --strict --no-git-history -i "$here/beads.jsonl"
"$bd_bin" --no-daemon export -o roundtrip.jsonl
python3 - "$here/beads.jsonl" roundtrip.jsonl <<'PY'
import json
from pathlib import Path
import sys
def read(name):
    issues = [json.loads(line) for line in Path(name).read_text().splitlines()]
    return {x['id']:x for x in issues}
src, restored = [read(path) for path in sys.argv[1:]]
assert src == restored, 'Round-trip changed one or more issue fields, dependencies or status values'
print(f"Restored {len(src)} beads and {sum(len(x.get('dependencies', [])) for x in src.values())} dependencies.")
PY
"$bd_bin" --no-daemon ready --json
