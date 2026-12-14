#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONPATH="$PWD" PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ ${1:-full} == full ]]; then
    (cd "$tmp"; python "$PYTHONPATH/export.py" > export.log; python "$PYTHONPATH/top.py")
    for name in mixed normal quartic moving; do
        g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$name.cpp" -o "$tmp/$name"
        (cd "$tmp"; "./$name" > "$name.dat")
        diff -u "$name.dat" "$tmp/$name.dat"
        echo "$name matched"
    done
fi
python verify.py > "$tmp/verify.log"
python rival.py > "$tmp/rival.log"
lean Boundary.lean > "$tmp/Boundary.log"
for f in verify.log rival.log Boundary.log; do diff -u "$f" "$tmp/$f";echo "$f matched";done
