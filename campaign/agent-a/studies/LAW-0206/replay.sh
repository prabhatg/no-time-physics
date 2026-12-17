#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c MANIFEST.sha256
sha256sum --quiet -c freeze.sha256 extra.sha256 scan.sha256 bound.sha256 hierarchy.sha256 matched.sha256
lean Source.lean |diff -u lean.log -
lean Envelope.lean |diff -u envelope-lean.log -
lean Hierarchy.lean |diff -u hierarchy-lean.log -
python check.py |diff -u check.log -
python envelope.py |diff -u envelope.log -
echo 'Verified finite source identities and rational width envelope'
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
jobs=()
parts=(boost pair order color rival vacuum unruh area light)
for m in "${parts[@]}"; do
 bash "$m/replay.sh" >"$d/$m" 2>&1 &
 jobs+=("$!")
done
for m in scan matched; do
 (python "$m.py" |diff -u "$m.log" -) >"$d/$m" 2>&1 &
 jobs+=("$!")
done
for m in line cost read driven; do python "$m.py" |diff -u "$m.log" -;done
head -n "$(wc -l <hierarchy.log)" matched.log|diff -u hierarchy.log -
python plot.py|diff -u figure.svg -
echo 'Verified radiation sum, plane force, time and distance, driven filters and figure'
status=0
for p in "${jobs[@]}";do wait "$p" || status=1;done
for m in "${parts[@]}" scan matched;do cat "$d/$m";done
test "$status" = 0
echo 'Verified common-mass scan, charge hierarchies and matched transfer'
sha256sum --quiet -c MANIFEST.sha256
echo 'Verified LAW-0206'
