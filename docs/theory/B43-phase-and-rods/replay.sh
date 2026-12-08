#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
experiments=${1:-../../../experiments}
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
export PYTHONDONTWRITEBYTECODE=1
python3 selfcheck.py
python3 clock_audit.py "$experiments/T133/raw-outputs.csv" "$out"
python3 contact_check.py "$experiments/G197" "$out"
for table in phase-bins.csv phase-witnesses.csv phase-summary.csv contact-rod-reconstruction.csv
do
  cmp "$table" "$out/$table"
done
echo 'Rebuilt all four tables.'
