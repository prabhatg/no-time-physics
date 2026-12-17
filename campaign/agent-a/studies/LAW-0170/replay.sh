#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 extension.sha256 boost.sha256 cone.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/study"
cd "$tmp/study"
lean Recoil.lean |diff -u Recoil.log -
test "$(wc -l <Recoil.log)" -eq 31
if grep -Eq 'sorryAx|ofReduceBool|native' Recoil.log;then exit 1;fi
echo 'VERIFIED 31 Lean identities'
for dir in universal ward gauge; do bash "$dir/replay.sh"; done
for file in sky light boost cert; do
 python "$file.py"|diff -u "$file.log" -
 echo "VERIFIED $file"
done
python figure.py
cmp bands.svg "$src/bands.svg"
test "$(cat */audit.log cert.log |grep -ic unsat)" -eq 49
test "$(cat */audit.log cert.log |grep -c ' sat')" -eq 4
echo 'VERIFIED 49 Z3 exclusions and 4 witnesses. Orbit proof and physical interpretations require mathematical and experimental review.'
