#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 extension.sha256
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
for name in score windows twist predict guard;do
  python3 "$name.py" >"$tmp/$name.txt"
  diff "$name.txt" "$tmp/$name.txt"
done
lean Toron.lean >"$tmp/lean.txt"
diff lean.txt "$tmp/lean.txt"
bash run_match.sh "$tmp" >"$tmp/match.txt"
diff match.txt "$tmp/match.txt"
cat match.txt
grep '^8 0 1 2.* speed' windows.txt
