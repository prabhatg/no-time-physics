#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ ${1:-full} == full ]]; then
    (cd "$tmp"; python "$PYTHONPATH/export.py" >export.log)
    for study in full fifth sample; do
        g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$study.cpp" -o "$tmp/$study"
        file="$study.dat"
        if [[ $study == sample ]]; then file=sample.log; fi
        (cd "$tmp"; "./$study" >"$file" 2>"$study.stderr")
        diff -u "$file" "$tmp/$file"
        echo "$file matched"
    done
fi
python classify.py > "$tmp/classify.log"
python rival.py > "$tmp/rival.log"
lean Chart.lean > "$tmp/Chart.log"
for f in classify.log rival.log Chart.log; do diff -u "$f" "$tmp/$f";echo "$f matched";done
