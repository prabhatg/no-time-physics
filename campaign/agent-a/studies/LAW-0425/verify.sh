#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c MANIFEST.sha256 --quiet
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
python -V
python -c 'import z3;print(z3.get_version_string())'
if [[ ${1:-} != --skip-lean ]]; then
    lean Work.lean > "$scratch/raw"
    grep "^'L425" "$scratch/raw" > "$scratch/Work.log"
    diff -u Work.log "$scratch/Work.log"
fi
for x in solver425 proof; do
    python "$x.py" > "$scratch/$x.log"
    diff -u "$x.log" "$scratch/$x.log"
    echo "matched $x"
done
