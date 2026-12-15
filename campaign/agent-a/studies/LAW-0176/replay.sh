#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 tail.sha256 light.sha256 joint.sha256 boost.sha256 order.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/study"
cd "$tmp/study"
export SKY176="$tmp/sky.so"
g++ -std=c++17 -O3 -fPIC -shared sky.cpp -o "$SKY176"
(
 python joint.py |diff -u joint.log -
 cmp joint.dat baseline.dat
 for p in paths.dat joint.dat;do cmp "$src/$p" "$p";done
) &
pid=$!
(
 python export.py |diff -u export.log -
 cmp "$src/records.jsonl" records.jsonl
) &
generator=$!
# Separate reader working directory has no geometry, labels for scoring or simulator.
mkdir "$tmp/reader"
cp "$src/blind.py" "$src/records.jsonl" "$tmp/reader/"
(cd "$tmp/reader" && python blind.py)
cmp "$tmp/reader/inferred.jsonl" inferred.jsonl

echo 'VERIFIED order-only packet reader, all 96 records'

lean Shared.lean |diff -u Shared.log -
test "$(wc -l <Shared.log)" -eq 28
if grep -Eq 'sorryAx|ofReduceBool|native' Shared.log;then exit 1;fi
for f in cert moments tail bulk sample;do
 python "$f.py"|diff -u "$f.log" -
 echo "VERIFIED $f"
done
for p in cells{22,23,42,43}.dat;do cmp "$src/$p" "$p";done
wait "$pid"
wait "$generator"
python evaluate.py|diff -u evaluate.log -
echo 'VERIFIED charged and baseline memberships identical, 96 shared orders'
for f in checks readout species;do
 python "$f.py"|diff -u "$f.log" -
 echo "VERIFIED $f"
done
for d in charges ports edge strong;do bash "$d/replay.sh";done
python figure.py
cmp response.svg "$src/response.svg"
test "$(cat cert.log */*.log|grep -ic ' unsat$')" -eq 57
test "$(cat cert.log */*.log|grep -ic ' sat$')" -eq 13
echo 'VERIFIED 75 Lean results, 57 Z3 exclusions, 13 SAT controls and 1790 enumerated assignments'
