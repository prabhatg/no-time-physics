#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE LAW_RAW
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 tensor.sha256 count.sha256 max.sha256 limit.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/study"
cd "$tmp/study"
export EDGE175="$tmp/edge.so"
g++ -std=c++17 -O3 -fPIC -shared edge.cpp -o "$EDGE175"
(
 python sprinkle.py |diff -u sprinkle.log -
 cmp "$src/counts.dat" counts.dat
 cmp "$src/maxima.dat" maxima.dat
) &
worker=$!
lean Overlap.lean |diff -u Overlap.log -
test "$(wc -l <Overlap.log)" -eq 34
if grep -Eq 'sorryAx|ofReduceBool|native' Overlap.log; then exit 1;fi
for file in cert rank orders lattice ledger cosmo coverage;do
 python "$file.py" |diff -u "$file.log" -
 echo "VERIFIED $file"
done
for dir in alphabet marginal modular trace detector displaced;do bash "$dir/replay.sh";done
wait "$worker"
for file in balance ports lens limit;do
 python "$file.py" |diff -u "$file.log" -
 echo "VERIFIED $file"
done
python figure.py
cmp response.svg "$src/response.svg"
test "$(cat cert.log */*.log |grep -c ' unsat$')" -eq 51
test "$(cat cert.log */*.log |grep -c ' sat$')" -eq 9
test "$(grep -c 'UNSAT' displaced/test.log)" -eq 2
grep -q 'VERIFIED Z3 null rays' trace/trace.log
echo 'VERIFIED 56 Lean results, 54 Z3 exclusions and 9 satisfiable controls'
echo 'VERIFIED 407 order witnesses, 6389 extensions, 640 fixed-N records, 288 marked pairs'
