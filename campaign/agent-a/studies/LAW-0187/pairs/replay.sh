#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C.UTF-8
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
sha256sum -c freeze.sha256
for name in checks audit score shell torus rivals certify;do
    out=$name
    if [[ "$name" == certify ]];then out=certified;fi
    python3 "$name.py" >"$tmp/$out.txt"
    diff "$out.txt" "$tmp/$out.txt"
done
lean Checks.lean >"$tmp/lean.txt"
diff lean.txt "$tmp/lean.txt"
g++ -std=c++17 -O3 -Wno-return-type match.cpp -o "$tmp/match"
"$tmp/match" >"$tmp/means"
python3 match.py "$tmp/means" >"$tmp/match.txt"
diff match.txt "$tmp/match.txt"
tail -3 score.txt
tail -1 shell.txt
tail -1 match.txt
