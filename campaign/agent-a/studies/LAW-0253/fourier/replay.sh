#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONPATH PYTHONOPTIMIZE
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
sha256sum --quiet -c freeze.sha256
cut -d' ' -f1-15 scores.log >"$d/scores.log"
(cd "$d"; sha256sum --quiet -c "$OLDPWD/primary.sha256")
case "${1:-}" in
  --skip-lean) echo 'Fourier Lean skipped';;
  '')
    : "${MATHLIB_ROOT:?set MATHLIB_ROOT to the built Mathlib 4.19.0 directory}"
    export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
    lean -j2 Fourier.lean | diff -u Fourier.log -
    echo 'Fourier Lean 7 identities';;
  *) exit 2;;
esac
python release_b.py >"$d/b.log" 2>"$d/b.err"
diff -u b.log "$d/b.log"
sed 's/^.*release_b.py:/release_b.py:/' "$d/b.err" |diff -u b.warnings -
g++ -O3 -ffp-contract=off -std=c++17 -shared -fPIC channel.cpp -o "$d/chan.so"
(cd ../eos; PYTHONPATH=. python ../fourier/score.py "$d/chan.so") | diff -q scores.log -
python check.py | diff -u check.log -
echo 'Fourier B table, 2214 path scores, 8 Z3 and 128/192 bit Arb checks passed'
