#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256 competition.sha256
if [[ ${1:-} != --skip-lean ]];then bash proof.sh | diff -u Sunset.log -;fi
test "$(grep -c 'depends on axioms' Sunset.log)" -eq 17
if grep -E 'warning|error|sorryAx' Sunset.log;then exit 1;fi
for f in exact response; do python "$f.py" | diff -u "$f.log" -; done
echo 'Gauge projection, stress, barrier, spectra and record tests passed'
(cd sky; python expansion.py|diff -u scores.log -; python plot.py|diff -u residuals.svg -)
echo 'Two priors, two resolutions and predictive scores passed'
for f in hidden rival dirac fields force;do bash "$f/replay.sh" "$@";done
grep -hE ' (un)?sat$' *.log */*.log |awk '{print $NF}'|sort|uniq -c
