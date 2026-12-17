#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c plan.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
g++ -O3 -march=x86-64-v3 -ffp-contract=off -std=c++17 refine.cpp -o "$t/run"
run() { python refine.py "$t/run" "$1" "$2" >"$t/$1-$2.log"; }
run 20 .29 & a=$!
(run 18 .29; run 10 .29; run 10 .45) & b=$!
(run 16 .29; run 14 .29) & c=$!
wait "$a"
wait "$b"
wait "$c"
cat "$t"/*.log >"$t/raw"
diff -u results.log "$t/raw"
python score.py "$t/raw" |diff -u score.log -
echo 'Return refinement checks passed'
