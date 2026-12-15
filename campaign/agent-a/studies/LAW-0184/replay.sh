#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256
lean --version
python -B chart.py |diff -u test.svg -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
echo '83df3710338455b86cadeb06ebf6f184f0b00f2ca8b73aeaa6b0c06f3b0397ec  ../LAW-0183-records.zip' |sha256sum -c -
unzip -q ../LAW-0183-records.zip -d "$d/old"
unzip -q ../LAW-0184-records.zip -d "$d/new"
(cd "$d/new";sha256sum --quiet -c -) <records.sha256
python -B order183_b.py |diff -u order183_b.log -
(cd order;lean Order.lean |diff -u Order.log -;python classify.py |diff -u classify.log -)
(cd sprinkle;sha256sum --quiet -c freeze.sha256;for s in cone refine; do python "$s.py" |diff -u "$s.log" -;done)
echo 'Verified order and sprinkled tests'
python mobile/screening.py "$d/old/scan" |diff -u mobile/screening.log -
bash mobile/replay.sh "$d/new/mobile" "${1:-}"
bash geometry/replay.sh "$d/new/mobile"
for s in transfer symmetry hopping color flux;do bash "$s/replay.sh" "${1:-}";done
if [[ ${1:-} == --full ]];then
 bash spectral/replay.sh "$d/old/trace"
else
 bash spectral/replay.sh "$d/old/trace" "$d/new/spectral"
fi
if grep -nE 'sorry|admit|^axiom ' */*.lean */*.log;then exit 1;fi
echo 'Verified LAW-0184'
