#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c MANIFEST.sha256 --quiet
for test in benchmark koszul products rational conditions shape/invariant shape/weak; do
    python "$test.py" | diff -u "$test.log" -
    echo "VERIFIED $test"
done
lean Local.lean | diff -u Local.log -
echo 'VERIFIED local Lean'
(cd axes && python axes.py | diff -u axes.log -)
echo 'VERIFIED restricted axes'
bash charged/replay.sh
bash strict/replay.sh
python figure.py | diff -u spectrum.svg -
echo 'VERIFIED LAW-0151'
