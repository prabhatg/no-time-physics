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
    grep "^'L441" "$tmp/raw" > "$tmp/Work.log"
    diff -u Work.log "$tmp/Work.log"
fi
cp *.py "$tmp/"
for x in solver tensor memory propagate lab inject; do
    (cd "$tmp"; python "$x.py") > "$tmp/$x.log"
    if [[ $x == solver ]]; then diff -u "$x.log" "$tmp/$x.log"
    else
        python - "$tmp/$x.log" "$x.log" <<'PY'
import math,sys,pathlib
a,b=[pathlib.Path(f).read_text().split() for f in sys.argv[1:]]
assert len(a)==len(b)
for x,y in zip(a,b):
    if x!=y:
        assert math.isclose(float(x),float(y),rel_tol=2e-6,abs_tol=1e-50),(x,y)
PY
    fi
    echo "matched $x"
done
(cd "$tmp"; python figure.py)
diff -u transfer.svg "$tmp/transfer.svg"
echo 'figure passed'
