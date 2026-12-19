#!/usr/bin/env bash
# Run against a clean LAW-0326 directory. Preserve its original files.
set -euo pipefail
p=$(cd "$1" && pwd)
src=$(cd "$(dirname "$0")" && pwd)
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$p"
sha256sum --quiet -c MANIFEST.sha256
cp *.py parent-mass.txt patch.dat "$t/"
for x in field probes edges matter shell sphere clock transfer ruler mass; do
 (cd "$t"; python "$x.py" > "$x.log")
 python compare.py "$x.log" "$t/$x.log"
done
for f in *.dat;do python "$src/arrays.py" "$f" "$t/$f";done
python figure.py |diff -u pressure.svg -
echo 'Parent numerical replay and figure passed'
