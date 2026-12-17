#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
src="$PWD"
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
if [ "$#" -eq 0 ];then
 unzip -q ../../LAW-0183-records.zip trace/rows trace/0.obs trace/1.obs -d "$temp"
 prior="$temp/trace"
else
 prior=$1
fi
new="$temp/new"
mkdir -p "$new/long"
if [ "$#" -eq 2 ];then
 for f in rows 0.obs 1.obs;do
    xz -dc "$2/$f.xz" > "$new/$f"
    xz -dc "$2/long/$f.xz" > "$new/long/$f"
 done
else
 bash sample.sh "$new" |diff -u streams.sha256 -
 bash solve.sh "$new" |diff -u rows.sha256 -
 bash long.sh "$new/long" |diff -u stream36.sha256 -
 bash solve36.sh "$new/long" |diff -u rows36.sha256 -
fi
sha256sum --quiet -c freeze.sha256 design.sha256 rotor.sha256 long.sha256 extra.sha256
(cd "$prior";echo 'e0d5bdd47190e4738ea5208e301a075648a2f52f6ccb367b4ce67e15f25edfaa  rows'|sha256sum --quiet -c -)
(cd "$new";sha256sum --quiet -c "$src/rows.sha256";grep obs "$src/streams.sha256"|sha256sum --quiet -c -)
(cd "$new/long";sha256sum --quiet -c "$src/rows36.sha256";grep obs "$src/stream36.sha256"|sha256sum --quiet -c -)
lean Causality.lean |diff -u Causality.log -
for p in guards rotor certificate certificate36;do python3 "$p.py" |diff -u "$p.log" -;done
for p in score longer stress;do python3 "$p.py" "$prior" "$new" |diff -u "$p.log" -;done
python3 refit.py "$prior" "$new" > "$temp/fresh.log"
python3 verify.py "$prior" "$new" "$temp/fresh.log"
echo 'Verified LAW-0184 spectral challenge'
