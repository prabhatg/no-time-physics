#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256 better.sha256
lean --version
lean Frame.lean |diff -u Frame.log -
python -B chart.py |diff -u frame.svg -
(cd prior;lean ChainTime.lean;for f in *.py; do python -B "$f"|diff -u "${f%.py}.out" -;done)
echo 'Agent B #403 and #405 checks matched'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
tasks=()
for part in maxwell gravity meters records cosmos color;do
 bash "$part/replay.sh" "${1:-}" >"$tmp/$part" 2>&1 &
 tasks+=("$!")
done
cp *.py "$tmp/"
for f in guard improve front matter response;do
 (cd "$tmp";python -B "$f.py")|diff -u "$f.log" -
done
for f in *.csv;do cmp "$tmp/$f" "$f";done
echo 'Cover, matter, running and free dispersion checks matched'
success=0
for job in "${tasks[@]}";do wait "$job" || success=1;done
for part in maxwell gravity meters records cosmos color;do cat "$tmp/$part";done
test "$success" -eq 0
if grep -nE '\bsorry\b|\badmit\b|^axiom ' *.lean */*.lean;then exit 1;fi
sha256sum --quiet -c MANIFEST.sha256
echo 'Verified LAW-0185'
