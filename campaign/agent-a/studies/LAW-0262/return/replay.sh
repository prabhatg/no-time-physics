#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 bound.sha256 seeds.sha256 walls.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -O3 -ffp-contract=off -std=c++17 pair.cpp -o "$d/pair"
bash cases.sh "$d/pair" |diff -u pair.log - &
pid=$!
g++ -O3 -ffp-contract=off -std=c++17 seed.cpp -o "$d/seed"
python seed.py "$d/seed" |diff -u seed.log - &
spid=$!
python bound.py |diff -u bound.log -
python line.py |diff -u line.log -
if [[ ${1:-} != --skip-lean ]];then
    export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
    lean -j2 Line.lean |diff -u Line.log -
fi
wait "$pid"
wait "$spid"
echo "Verified nonlinear transverse and daughter-line tests"
