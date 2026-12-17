#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
for s in freeze refinement full normal nonlinear; do sha256sum -c "$s.sha256"; done
(cd tetra && sha256sum -c design.sha256 sign.sha256 sharp.sha256 stack.sha256)
(cd escape && sha256sum -c design.sha256)
src=$PWD
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp -r . "$d/test"
cd "$d/test"
check(){
 python "$1.py" >"$1.new"
 diff -u "$1.log" "$1.new"
 mv "$1.new" "$1.log"
 echo "VERIFIED $1"
}
for f in weak relation tests tangent rank normal; do check "$f"; done
(cd tetra && rm -f basis.csv census.csv && check census && cmp "$src/tetra/basis.csv" basis.csv && cmp "$src/tetra/census.csv" census.csv && check stack)
(cd escape && check drift)
check nonlinear
for f in Visible tetra/Bound; do
 lean "$f.lean" | diff -u "$f.log" -
 echo "VERIFIED $f.lean"
done
bash fallback/replay.sh
! grep -E 'sorryAx|^.*: error:' Visible.log tetra/Bound.log fallback/Screen.log
echo 'VERIFIED LAW-0162. Exact geometry, 44 Lean statements and 312 Z3 calls. Physical vacuum unresolved.'
