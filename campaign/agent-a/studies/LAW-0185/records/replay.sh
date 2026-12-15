#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH=.. OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 extension.sha256 battery.sha256 clocks.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
lean Tape.lean |diff -u Tape.log -
for s in guards score battery clocks;do python -B "$s.py"|diff -u "$s.log" -;done
bash simulate.sh "$tmp"|diff -u thermal.sha256 -
python -B integrate.py "$tmp"|diff -u integrate.log -
echo 'Verified compact entropy, modular test and battery-dependent records'
