#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c design.sha256 transfer.sha256 flat.sha256
python branch.py |diff -u branch.log -
python census.py |diff -u census.log -
python flat.py |diff -u flat.log -
python transfer.py |diff -u transfer.log -
python transfer.py reverse |diff -u reverse.log -
echo 'VERIFIED 221 E8 bundle tangents and flat-branch arithmetic'
