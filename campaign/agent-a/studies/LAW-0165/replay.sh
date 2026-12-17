#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 tomography.sha256
src=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r . "$work/test"
cd "$work/test"
for audit in gravity axion; do bash "$audit/replay.sh"; done
rm roll.log tests.log angle.svg
for f in roll tests; do
 python "$f.py" >"$f.log"
 diff -u "$src/$f.log" "$f.log"
 echo "VERIFIED $f"
done
test "$(grep -Ec ' (sat|unsat)$' tests.log)" -eq 25
python figure.py
cmp angle.svg "$src/angle.svg"
lean Volume.lean |diff -u Volume.log -
test "$(wc -l <Volume.log)" -eq 27
! grep -Eq 'sorryAx|ofReduceBool|native' Volume.log
echo 'VERIFIED LAW-0165. 27 Lean statements, 51 Z3 checks, rational history enclosures. Microscopic dark energy and a measured volume clock unresolved.'
