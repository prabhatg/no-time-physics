#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py "$d/"
group(){ (cd "$d"; for s in "$@"; do python -B "$s.py" > "$s.log" || exit 1; done); }
group response &
p1=$!
group clock clock_spectrum &
p2=$!
group proof audit geometry patch gauge gauge_coeff spectrum &
p3=$!
group shell instruments scales port repair &
p4=$!
if [[ " $* " != *" --skip-lean "* ]]; then
 bash proof.sh > "$d/Inverse.log"
 diff -u Inverse.log "$d/Inverse.log"
 echo 'Lean 25 statements passed'
else echo 'Lean log checked, fresh build skipped'; fi
if grep -E 'sorryAx|error:|warning' Inverse.log; then exit 1;fi
test "$(wc -l <Inverse.log)" = 25
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 19
test "$(grep -c ' sat$' gates.log)" = 12
test "$(ls smt/*.smt2|wc -l)" = 31
for f in smt/*.smt2; do grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log; done
echo 'Z3 19 UNSAT and 12 SAT with ground witnesses passed'
wait "$p1";wait "$p2";wait "$p3";wait "$p4"
for f in *.dat *.log; do
 case "$f" in gates.log|Inverse.log) continue;; esac
 if cmp -s "$f" "$d/$f";then echo "$f reproduced byte for byte"
 elif [[ " $* " == *" --tolerant "* ]]; then
 python - "$f" "$d/$f" <<'PY'
from sys import argv
from math import isclose
a,b=[open(p).read().splitlines() for p in argv[1:]]
assert len(a)==len(b)
for l,r in zip(a,b):
    x,y=l.split(),r.split()
    assert len(x)==len(y)
    for u,v in zip(x,y):
        if u!=v:assert isclose(float(u),float(v),rel_tol=2e-10,abs_tol=2e-12),(u,v)
print(argv[1],'matches at stated numeric tolerance')
PY
 else diff -u "$f" "$d/$f" | head -20;exit 1;fi
done
if [[ " $* " != *" --skip-figure "* ]];then
 (cd "$d";python figure.py)
 cmp results.svg "$d/results.svg"
 echo 'Figure reproduced'
else echo 'Figure rendering skipped';fi
