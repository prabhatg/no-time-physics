#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256
echo '47803073bfd4f48f5c1f8dde19134ac7d35db695a0fa0bebff052b3b56a29497  ../LAW-0186-records.zip' | sha256sum -c -
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
unzip -q ../LAW-0186-records.zip -d "$dir"
lean --version
lean Frame.lean | diff -u Frame.log -
lean Paths.lean | diff -u Paths.log -
python paths.py | diff -u paths.log -
for f in guard analytic; do python "$f.py" |diff -u "$f.log" -;done
if grep -nE '\bsorry\b|\badmit\b|^axiom ' *.lean */*.lean;then exit 1;fi
python chart.py "$dir/improved.dat" | diff -u flux.svg -
python offset.py "$dir/fields186" |diff -u offset.log -
modes=(improved records fields maxwell gravity color meters retarded cells prior)
process(){
 case "$1" in
  improved)
   cd improved
   sha256sum --quiet -c design.sha256
   if [[ $2 == --full ]];then bash generate.sh |cmp - "$dir/improved.dat";else
    g++ -std=c++17 -O3 -fno-math-errno box.cpp -o "$dir/test";"$dir/test"
   fi
   python score.py "$dir/improved.dat" |diff -u score.log - ;;
  fields)
   if [[ $2 == --full ]];then bash fields/replay.sh --full;else bash fields/replay.sh "$dir/fields186";fi ;;
  retarded)
   (cd retarded; sha256sum --quiet -c freeze.sha256)
   (cd "$dir";PYTHONPATH="$root" python "$root/retarded/link.py") |diff -u retarded/link.log -
   cmp "$dir/link.csv" retarded/link.csv ;;
  prior)
   cd prior
   for f in *.py;do python "$f"|diff -u "${f%.py}.out" -;done ;;
  cells)
   cd cells
   sha256sum --quiet -c freeze.sha256
   python cell.py "$dir/cell.dat";cmp cell.dat "$dir/cell.dat"
   python read.py|diff -u read.log - ;;
  meters) bash meters/replay.sh ;;
  *) bash "$1/replay.sh" "$2" ;;
 esac
}
root=$PWD
jobs=()
for part in "${modes[@]}"; do
 (process "$part" "${1:-}"; echo "Verified $part") >"$dir/$part.report" 2>&1 &
 jobs+=("$!")
done
rc=0
for job in "${jobs[@]}"; do wait "$job" || rc=1;done
for part in "${modes[@]}";do cat "$dir/$part.report";done
test "$rc" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'Verified LAW-0186'
