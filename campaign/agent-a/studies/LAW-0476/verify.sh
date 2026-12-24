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
  grep "^'L476" "$tmp/raw" > "$tmp/Work.log"
  diff -u Work.log "$tmp/Work.log"
fi
cp *.py "$tmp/"
base=$PWD
cd "$tmp"
for model in annual dark spin joint phase ordered verdict; do
  python "$model.py" > "$model.log"
  diff -u "$base/$model.log" "$model.log"
  echo "matched $model"
done
tail -n+4 "$base/verdict.log" > "$tmp/table"; grep "^|" "$base/ranking.md" > "$tmp/data"; diff -u "$tmp/table" "$tmp/data"
