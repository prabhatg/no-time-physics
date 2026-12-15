#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
sha256sum -c protocol.sha256
python read.py | diff -u data.txt -
python score.py | diff -u score.log -
echo "VERIFIED 64 commutator rulers and resonant ambiguity"
