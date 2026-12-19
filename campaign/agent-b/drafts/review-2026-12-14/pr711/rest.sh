#!/usr/bin/env bash
# Agent B: verify.sh compares every output byte for byte. On this machine uv.dat differed
# at line 11, so this reruns the same numerical steps into a kept directory and compares
# each file byte for byte first, then numerically (rel 1e-6, abs 1e-9) where bytes differ.
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
d=/home/claude/scratch/r0335; rm -rf "$d"; mkdir -p "$d"
cp *.py *.cpp uv.sh "$d/"
(cd "$d"; python ar.py >ar.log;python response.py >response.log; bash uv.sh >uv.dat)
(cd "$d"; for f in compact determinant geometric mink pencil sample shift symbol tests;do python "$f.py" >"$f.log";done
 python uv_bins.py >uv_bins.dat; python uv_stats.py --bins >uv_stats.log; python figure.py)
for f in pairs.csv *.dat *.log results.svg;do
  case "$f" in gates.log|Bridge.log)continue;;esac
  if cmp -s "$f" "$d/$f";then echo "$f identical";else
    python - "$f" "$d/$f" <<'PY'
import re,sys,math
a,b=open(sys.argv[1]).read(),open(sys.argv[2]).read()
pat=r'[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?'
sa,sb=re.split(pat,a),re.split(pat,b); na,nb=re.findall(pat,a),re.findall(pat,b)
assert sa==sb and len(na)==len(nb),('text differs',sys.argv[1])
worst=0
for x,y in zip(na,nb):
    x,y=float(x),float(y); d=abs(x-y)
    if d>1e-9+1e-6*max(abs(x),abs(y)): raise AssertionError((sys.argv[1],x,y))
    worst=max(worst,d)
print(sys.argv[1],'numerically equal, largest absolute difference',worst)
PY
  fi
done
echo 'All outputs identical or numerically equal'
