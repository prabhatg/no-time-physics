#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
sha256sum -c freeze.sha256 extension.sha256 row.sha256
for name in test car controls row witness guards;do
    python3 "$name.py" >"$tmp/$name.txt"
    diff "$name.txt" "$tmp/$name.txt"
done
lean Spin.lean >"$tmp/lean.txt"
diff lean.txt "$tmp/lean.txt"
grep '^pass ' test.txt
grep '^4 .*given' row.txt
echo "Verified 36 exact 3+1 witnesses, normalized CAR and branch controls"
