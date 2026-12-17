#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extra.sha256
lean Passive.lean | diff -u lean.log -
python guard.py | diff -u guard.log -
python bright.py | diff -u bright.log -
python triples.py | diff -u triples.csv -
python sharp.py | diff -u sharp.log -
python escape.py | diff -u escape.log -
bash density/replay.sh
echo 'Verified retuning floor, alternative line, density and detector'
