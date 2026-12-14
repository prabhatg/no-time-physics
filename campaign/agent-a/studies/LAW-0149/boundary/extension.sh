#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONPATH="$PWD" PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ ${1:-full} == full ]]; then
    (cd "$tmp"; python "$PYTHONPATH/export.py" > export.log)
    g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all order4.cpp -o "$tmp/order4"
    (cd "$tmp"; ./order4 >order4.dat)
    diff -u order4.dat "$tmp/order4.dat"
fi
python order4.py > "$tmp/order4.log"
diff -u order4.log "$tmp/order4.log"
echo 'moving quartic matched'
