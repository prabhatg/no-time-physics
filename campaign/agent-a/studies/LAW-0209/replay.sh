#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c MANIFEST.sha256
sha256sum --quiet -c freeze.sha256 critical.sha256 extension.sha256 rate.sha256 density.sha256
lean Match.lean|diff -u lean.log -
lean Shell.lean|diff -u shell-lean.log -
for p in algebra shell;do python "$p.py"|diff -u "$p.log" -;done
echo "Verified clearance of finite inequalities and solver challenges"
for m in stress rival radiation charges color records;do bash "$m/replay.sh";done
for p in boundary third critical static towers density;do python "$p.py"|diff -u "$p.log" -;done
python plot.py|diff -u figure.svg -
sha256sum --quiet -c MANIFEST.sha256
echo "Verified LAW-0209 including the scattering ambiguity, regulator thresholds and infinite spectral examples"
