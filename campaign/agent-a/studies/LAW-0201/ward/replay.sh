#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Hyper.lean |diff -u lean.log -
lean Source.lean |diff -u source-lean.log -
lean Degenerate.lean | diff -u degenerate.log -
for i in guards work phase shift trace split landau lattice;do python "$i.py" |diff -u "$i.log" -;done
echo 'Verified charged source shift, spectral partners, auxiliary sign, leading exchange and phase controls'
