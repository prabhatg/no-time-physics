#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c heavy.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
g++ -O3 -shared -fPIC -std=c++17 links.cpp -o "$t/links.so"
for mod in big run scale wilson transfer; do
 python "$mod.py" "$t/links.so" > "$t/$mod.log"
 python compare.py "$mod.log" "$t/$mod.log"
 echo "$mod passed"
done
