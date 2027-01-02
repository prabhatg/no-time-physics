#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B checks.py --queries > "$tmp/checks.smt2"
cmp checks.smt2 "$tmp/checks.smt2"
python3 -B checks.py | diff checks.log -
for s in geometry518 physics518 independent518; do
  python3 -B "$s.py" > "$tmp/$s.log"
  # Logs mix labels, punctuation and floating-point values; independent
  # numerical assertions run in each code. Compare numeric tokens with tolerances.
  python3 - "$s.log" "$tmp/$s.log" <<'PY'
import re,sys,math
pattern=r'(?<![\w.])[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?'
a,b=[open(s).read() for s in sys.argv[1:]]
aa,bb=[list(map(float,re.findall(pattern,s))) for s in (a,b)]
assert len(aa)==len(bb),(sys.argv,len(aa),len(bb))
for x,y in zip(aa,bb):
    assert math.isclose(x,y,rel_tol=2e-6,abs_tol=1e-8),(sys.argv,x,y)
PY
  echo "$s replay verified"
done
