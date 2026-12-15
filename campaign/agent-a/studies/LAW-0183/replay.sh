#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256
lean --version
python -B plot.py |diff -u results.svg -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
unzip -q ../LAW-0183-records.zip -d "$tmp"
(cd "$tmp";sha256sum --quiet -c -) <records.sha256
python -B review-b.py |diff -u review-b.log -
(cd scan
 (cd "$tmp/scan";sha256sum --quiet -c -) <exact.sha256
 (cd "$tmp/scan";sha256sum --quiet -c -) <temper.sha256
 python -B analyze.py "$tmp/scan" "$tmp/scan" |diff -u scan.log -)
(cd trace
 sha256sum --quiet -c freeze.sha256
 (cd "$tmp/trace";sha256sum --quiet -c -) <rows.sha256
 (cd "$tmp/trace";sha256sum --quiet -c -) <joint.sha256
 lean Fold.lean |diff -u Fold.log -
 python -B renew.py
 for script in score joint; do python -B "$script.py" "$tmp/trace" |diff -u "$script.log" -;done
 python -B null.py "$tmp/trace" |sed -n '/^star /,$p' |diff -u null.log -
 python -B boxes.py |diff -u boxes.log -)
(cd widths
 sha256sum --quiet -c freeze.sha256 electric.sha256 refresh.sha256
 (cd "$tmp/widths";sha256sum --quiet -c -) <solved.log
 bash generate.sh "$tmp/widths" |diff -u generated.log -
 python -B score.py "$tmp/widths" |diff -u slab.log -
 python -B wilson.py |diff -u check.log -
 for s in check_ring magnetic;do python -B "$s.py" |diff -u "$s.log" -;done)
(cd pulse
 python -B charge.py "$tmp/trace" |diff -u charge.log -
 for s in infer certified;do python -B "$s.py" |diff -u "$s.log" -;done)
echo "Verified common samples, moment reconstructions and delayed bounds"
(cd sheet
 lean Bridge.lean |diff -u Bridge.log -
 for s in guards flow static;do python -B "$s.py" |diff -u "$s.log" -;done)
for d in bulk color gravity meters thermal;do bash "$d/replay.sh";done
if grep -En 'sorry|admit|^axiom ' */*.lean */*.log;then exit 1;fi
if [[ ${1:-} == --full ]];then
 for d in trace widths scan;do bash "$d/replay.sh";done
fi
echo 'Verified LAW-0183'
