#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
base=$PWD
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
cd "$d"
lean "$base/Mass151.lean"
python "$base/export.py" >neutral.log
python "$base/inputs.py"
for src in strict alt151 cross151; do
 g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$base/$src.cpp" -o "$src"
done
./strict >products.dat
./alt151 >stream.dat
./cross151 >cross.dat
python "$base/classify.py" >results.log
diff -u "$base/results.log" results.log
cat results.log
