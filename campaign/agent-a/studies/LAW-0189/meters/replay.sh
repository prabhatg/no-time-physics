#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
root=$PWD
src=${1:-../../fresh189}
pilot=${2:-}
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
sha256sum -c freeze.sha256
sha256sum -c extend.sha256
lean Meters.lean
python checks.py >"$w/checks"
diff checks.log "$w/checks"
python clock.py >"$w/analytic"
diff analytic.log "$w/analytic"
opts=(-O3 -std=c++17 -Wno-return-type -ffp-contract=off -fcx-limited-range)
g++ "${opts[@]}" read.cpp -o "$w/read"
g++ "${opts[@]}" search.cpp -o "$w/search"
if [[ ! -f $src/2-6-0.bin ]]; then
  src=$w
  g++ "${opts[@]}" -I../base ../generate.cpp -o "$w/generate"
  for i in 0 1;do "$w/generate" 6 32 "$i" "$w/2-6-$i.bin" >"$w/obs$i" & done
  wait
fi
function measure_period(){
  local t=$1 suffix=$2 from=$3
  "$w/read" "$from-0.bin" "$from-1.bin" "$w/flux$suffix" "$t" >"$w/clock$suffix"
  (cd "$w"; grep -E "  (flux|clock)$suffix$" "$root/inputs.sha256" |sha256sum -c -)
  python clock.py "$w/clock$suffix" >"$w/c"
  diff "clock$suffix.log" "$w/c"
  python ruler.py "$w/flux$suffix" "$w/search" >"$w/r"
  diff "ruler$suffix.log" "$w/r"
}
measure_period 16 16 "$src/2-6"
if [[ -n $pilot ]];then measure_period 12 '' "$pilot/6-12";fi
echo 'Meters passed'
