#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=..
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c freeze.sha256
sha256sum -c locked.sha256
lean Tests.lean
python guard.py >"$tmp/guard.log"
diff -u guard.log "$tmp/guard.log"
here=$PWD
if [ -z "${1:-}" ]; then
  python generate.py "$tmp"
  data=$tmp
else
  data=$1
fi
(cd "$data"; sha256sum -c "$here/cells.sha256")
for script in reader separated; do
  python "$script.py" "$data" >"$tmp/$script.log"
  diff -u "$script.log" "$tmp/$script.log"
done
g++ -O3 -std=c++17 -ffp-contract=off -fPIC -shared cone.cpp -o "$tmp/cone.so"
python latent.py "$tmp/cone.so" 0 4 "$tmp/control" >"$tmp/controls.log"
diff -u controls.log "$tmp/controls.log"
python latent.py "$tmp/cone.so" 48 72 "$tmp/pairs" >"$tmp/test.log"
diff -u test.log "$tmp/test.log"
python isolate.py "$tmp/cone.so" "$tmp/isolate" >"$tmp/isolate.log"
diff -u isolate.log "$tmp/isolate.log"
for raw in pairs isolate; do
  sha256sum "$tmp/$raw" | cut -d' ' -f1 | diff -u "$raw.sha256" -
done
echo 'meter checks passed'
