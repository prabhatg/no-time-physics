#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 volume-freeze.sha256 prior.sha256
p=../../LAW-0193/recoil/levels.csv
if test -f "$p"; then
    sha256sum -c matched-freeze.sha256
    awk -F, 'NR == 1 || ($4 == 0 && $5 == "live")' "$p" |diff prior.csv -
else
    head -1 matched-freeze.sha256 |sha256sum -c -
    echo "Using frozen previous live rest brackets (standalone replay)"
fi
lean Gap.lean |diff lean.log -
python guards.py |diff guards.log -
python propose.py |diff brackets.csv -
python check.py |diff levels.csv -
if sed '2s/,[0-9]*,[0-9]*$/,1,2/' brackets.csv |python check.py /dev/stdin >/dev/null 2>&1; then
    echo "Invalid root accepted" >&2
    exit 1
fi
python continuum.py |diff continuum.csv -
python volume.py |diff volume.csv -
python matched.py |diff matched.csv -
python report.py |diff report.log -
echo 'Verified LAW-0194 matched toy controls'
