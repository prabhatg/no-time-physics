#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c MANIFEST.sha256 --quiet
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
python -V
python -c 'import numpy,scipy,z3;print(numpy.__version__,scipy.__version__,z3.get_version_string())'
if [[ ${1:-} != --skip-lean ]]; then
    lean Work.lean > "$scratch/raw"
    grep "^'L438" "$scratch/raw" > "$scratch/Work.log"
    diff -u Work.log "$scratch/Work.log"
fi
cp *.py "$scratch/"
for x in solver mechanism test; do
    (cd "$scratch"; python "$x.py") > "$scratch/$x.log"
    if [[ $x == solver ]]; then diff -u "$x.log" "$scratch/$x.log"
    else
        python - "$scratch/$x.log" "$x.log" <<'PY'
import math,sys
from pathlib import Path
def tokens(path):
    result=[]
    for line in Path(path).read_text().splitlines():
        fields=line.split()
        if line.startswith("ck_tau,"):
            assert abs(float(fields[-2]))<1e-9
            fields[-2]="within_tolerance"
        result.extend(fields)
    return result
a,b=map(tokens,(sys.argv[2],sys.argv[1]))
assert len(a)==len(b)
for i,(x,y) in enumerate(zip(a,b)):
    if x!=y:
        assert math.isclose(float(x),float(y),rel_tol=2e-6,abs_tol=1e-62),(x,y)
        print('rounding',x,y)
PY
    fi
    echo "matched $x"
done
(cd "$scratch"; python figure.py)
diff -u drag.svg "$scratch/drag.svg"
echo 'figure passed'
