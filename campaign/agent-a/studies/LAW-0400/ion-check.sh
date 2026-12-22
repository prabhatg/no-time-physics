#!/usr/bin/env bash
# Supply the unpacked LAW-0399 folder as argument if using a standalone archive.
set -euo pipefail
cd "$(dirname "$0")"
src=$(realpath "${1:-../LAW-0399}")
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
(cd "$src" && sha256sum --quiet -c MANIFEST.sha256)
cp "$src"/{ions.py,real.py,sym.py,ionwalsh.cpp,ion_window.txt,compare.py} "$tmp/"
cd "$tmp"
g++ -O3 -shared -fPIC -std=c++17 ionwalsh.cpp -o ionwalsh.so
for x in real sym; do
    python "$x.py" > "$x.log"
    python compare.py "$x.log" "$src/$x.log"
    head -n 14 "$x.log"
done
