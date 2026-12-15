#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256
echo '4f64f5f76e457e1edc5cbb1f514c120afc5b86cd82d8d8f59508f8987772c91e  ../LAW-0187-records.zip' | sha256sum -c -
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
unzip -q ../LAW-0187-records.zip -d "$dir"
lean --version
lean Mobile.lean | diff -u Mobile.log -
python guards.py |diff -u guards.log -
if grep -nE '\bsorry\b|\badmit\b|^axiom ' *.lean */*.lean;then exit 1;fi
python chart.py |diff -u sharing.svg -
python tilt.py "$dir" |diff -u tilt.log -
python flux.py "$dir" |diff -u flux.log -
export COLOR187="$dir/color187"
modes=(mobile meters color gravity control pairs records vacuum prior)
process(){
 case "$1" in
  mobile) bash mobile/replay.sh "$dir" "$2" ;;
  prior) python prior/check186_b.py |diff -u prior/check186_b.out - ;;
  vacuum) python vacuum.py |diff -u vacuum.log - ;;
  meters) bash meters/replay.sh ;;
  *) bash "$1/replay.sh" "$2" ;;
 esac
}
jobs=()
for part in "${modes[@]}"; do
 (process "$part" "${1:-}"; echo "Verified $part") >"$dir/$part.report" 2>&1 &
 jobs+=("$!")
done
rc=0
for job in "${jobs[@]}";do wait "$job" || rc=1;done
for part in "${modes[@]}";do cat "$dir/$part.report";done
test "$rc" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'Verified LAW-0187'
