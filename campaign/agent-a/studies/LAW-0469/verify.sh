#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c MANIFEST.sha256 --quiet
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python -V
python -c 'import numpy,scipy,z3;print(numpy.__version__,scipy.__version__,z3.get_version_string())'
if [[ ${1:-} != --skip-lean ]]; then
  lean Work.lean > "$tmp/raw"
  grep "^'L469" "$tmp/raw" > "$tmp/Work.log"
  diff -u Work.log "$tmp/Work.log"
fi
cp *.py "$tmp/"
base=$PWD
cd "$tmp"
pids=()
for model in strip quantum transport; do python "$model.py" > "$model.log" & pids+=($!); done
for model in solver cool modes birth instrument exit; do python "$model.py" > "$model.log"; done
for p in "${pids[@]}";do wait "$p"; done
python plot.py
for f in solver.log window.svg; do diff -u "$base/$f" "$f"; done
python - "$base" <<'PY'
from pathlib import Path
import sys,math
for name in "cool.log strip.log modes.log birth.log instrument.log quantum.log transport.log exit.log".split():
    a,b=[Path(d,name).read_text().split() for d in ('.',sys.argv[1])]
    assert len(a)==len(b)
    for x,y in zip(a,b):
        if x!=y:
            assert math.isclose(float(x),float(y),rel_tol=3e-6,abs_tol=1e-9),(x,y)
    print('matched',name)
print('matched solver and figure')
PY
