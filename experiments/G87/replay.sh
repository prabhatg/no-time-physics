#!/usr/bin/env bash
set -euo pipefail
ref="$(cd "$(dirname "$0")" && pwd)"
cd "$ref"
sha256sum -c manifest.sha256
(cd first_late && sha256sum -c frozen.sha256)
sha256sum -c frozen.sha256 late_protocol.sha256 late_refinement.sha256 audit_frozen.sha256
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
mkdir "$work/code"
cp ./*.py G86_records.csv "$work/code/"
cd "$work/code"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export G87_CASE_DIR="$work/cases" G87_STATE_DIR="$work/states"
for packet in reference held; do
  for barrier in 0 2 8; do
    if [[ "$packet" == reference && "$barrier" == 8 ]]; then
      python run.py "$packet" "$barrier" --audit
    else
      python run.py "$packet" "$barrier"
    fi
  done
  python run.py "$packet" 0 --original 8
done
python late_gate.py
python collect.py
python audit_checks.py
python figure.py
python verify_replay.py "$ref" "$PWD"
