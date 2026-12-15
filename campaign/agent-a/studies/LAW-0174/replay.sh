#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 memory.sha256 squeeze.sha256 repair.sha256 routing.sha256 loop.sha256 readout.sha256 strain.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/study"
cd "$tmp/study"
lean Response.lean |diff -u Response.log -
test "$(wc -l < Response.log)" -eq 49
if grep -Eq 'sorryAx|ofReduceBool|native' Response.log; then exit 1;fi
echo 'VERIFIED 49 Lean results'
for file in cert channels curvature orders phase repair routing loop strain; do
 python "$file.py" |diff -u "$file.log" -
 echo "VERIFIED $file"
done
python figure.py
for file in strain.svg routing31415.dat routing174381.dat orders.dat centers.dat;do cmp "$file" "$src/$file";done
for dir in cut cut/higgs paired paired/ruler pole pole/volume; do bash "$dir/replay.sh";done
test "$(cat cert.log */*.log */*/*.log|grep -c ' unsat$')" -eq 57
test "$(cat cert.log */*.log */*/*.log|grep -c ' sat$')" -eq 6
echo 'VERIFIED 57 Z3 exclusions and 6 controls'
echo 'VERIFIED 407 orders with 6389 extensions, two 128-pair wave tests and count ruler'
