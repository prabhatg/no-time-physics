#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 bulk.sha256 refinement.sha256
lean Green.lean | diff -u Green.log -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
here=$PWD
(cd "$tmp" && python "$here/propose.py")
cmp "$tmp/boxes.txt" boxes.txt
cmp "$tmp/shifts.txt" shifts.txt
python verify.py | diff -u check.log -
python guard.py | diff -u guard.log -
# A deliberately wrong value at the first force reading must fail.
sed -i '1s/[[:digit:]]*$/0/' "$tmp/boxes.txt"
if (cd "$tmp" && python "$here/verify.py") >"$tmp/bad" 2>&1; then
    echo 'Accepted a zero force' >&2
    exit 1
fi
grep -q 'AssertionError:' "$tmp/bad"
echo 'Verified periodic and infinite static Coulomb tests and rejected zero force'
