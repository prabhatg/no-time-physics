#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
if [[ " $* " != *" --skip-lean "* ]];then
  bash proof.sh Bridge >"$d/Bridge.log"
  diff -u Bridge.log "$d/Bridge.log"
  echo 'Lean 38 declarations checked'
else echo 'Lean logs only, fresh build skipped';fi
if grep -E 'sorryAx|warning|error:' Bridge.log;then exit 1;fi
test "$(wc -l < Bridge.log)" = 38
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 19
test "$(grep -c ' sat$' gates.log)" = 12
test "$(ls smt/*.smt2|wc -l)" = 31
for f in smt/*.smt2;do grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log;done
echo 'Z3 19 UNSAT and 12 SAT with ground witnesses passed'
cp *.py *.cpp uv.sh "$d/"
if [[ -n "${MASS_REPLAY:-}" ]];then
  for f in ar.py ar_links.cpp response.py response.cpp shift.py;do cmp "$f" "$MASS_REPLAY/$f";done
  cp "$MASS_REPLAY"/{ar,response}.{log,dat} "$d/"
  echo 'Verified inputs for separate mass and entropy runs'
else
  (cd "$d"; python ar.py >ar.log;python response.py >response.log)
fi
if [[ -n "${UV_REPLAY:-}" ]];then
  for f in uv.sh uv_base.py uv.py;do cmp "$f" "$UV_REPLAY/$f";done
  cp "$UV_REPLAY/uv.dat" "$d/"
  echo 'Verified inputs for separate resolution run'
else
  (cd "$d"; bash uv.sh >uv.dat)
fi
(
  cd "$d"
  for f in compact determinant geometric mink pencil sample shift symbol tests;do
    python "$f.py" >"$f.log"
  done
  python uv_bins.py >uv_bins.dat
  python uv_stats.py --bins >uv_stats.log
  python figure.py
)
for f in pairs.csv *.dat *.log results.svg;do
  case "$f" in gates.log|Bridge.log)continue;;esac
  cmp "$f" "$d/$f"
done
echo 'All numerical outputs, paired data, clock summaries and figure byte-identical'
