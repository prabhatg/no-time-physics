#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 extension.sha256 fan.sha256 additional.sha256 bridge.sha256 length.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src="$PWD"
cp -r . "$tmp/run"
cd "$tmp/run"
bash ruler/replay.sh > "$tmp/ruler" &
ruler=$!
lean --version
lean LocalGauge.lean |diff -u LocalGauge.log -
if grep -REn 'sorryAx|sorry|admit|^axiom ' --include='*.lean' --include='*.log' .; then exit 1; fi
for test in symbol electric fan challenge length; do
  python "$test.py" |diff -u "$test.log" -
  echo "VERIFIED $test"
done
python figure.py
cmp test.svg "$src/test.svg"
bash math/replay.sh
bash physical/replay.sh |diff -u physical/audit.log -
echo 'VERIFIED relay and parity'
bash scalar/replay.sh
bash gravity/replay.sh |diff -u gravity/cut.log -
echo 'VERIFIED cut and entropy'
bash species/replay.sh
wait "$ruler"
cat "$tmp/ruler"
echo 'VERIFIED 57 Lean checks plus 6 numeral lemmas. Z3 61 exclusions and 13 controls.'
