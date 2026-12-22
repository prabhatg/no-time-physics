#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c MANIFEST.sha256 --quiet
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
python -V
python -c 'import numpy,scipy,z3,flint,sympy;print(numpy.__version__,scipy.__version__,z3.get_version_string(),flint.__version__,sympy.__version__)'
if [[ ${1:-} != --skip-lean ]]; then
    lean Work.lean > "$scratch/raw"
    grep "^'L420" "$scratch/raw" > "$scratch/Work.log"
    diff -u Work.log "$scratch/Work.log"
fi
cp *.py "$scratch/"
for x in solver420 static420 reader gates guard score420 transverse matter420 repair_check; do
    (cd "$scratch"; python "$x.py") > "$scratch/$x.log"
    if [[ $x == static420 ]]; then test -s "$scratch/static420.log"; fi
    if [[ $x == solver420 ]]; then diff -u "$x.log" "$scratch/$x.log"
    else
        python - "$scratch/$x.log" "$x.log" <<'PY'
import math,sys
from pathlib import Path
a,b=[Path(f).read_text().split() for f in (sys.argv[2],sys.argv[1])]
assert len(a)==len(b)
for x,y in zip(a,b):
    if x!=y:
        assert math.isclose(float(x),float(y),rel_tol=2e-6,abs_tol=2e-15),(x,y)
        print('rounding',x,y)
PY
    fi
    echo "matched $x"
done
(cd "$scratch"; python figure.py)
diff -u transfer.svg "$scratch/transfer.svg"
echo 'figure passed'
