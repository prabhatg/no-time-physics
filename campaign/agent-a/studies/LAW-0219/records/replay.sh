#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 challenge.sha256 reflection.sha256 revision.sha256
lean Overlap.lean | diff -u Overlap.log -
python check.py | diff -u check.log -
echo 'Verified translated diamond overlap, separate clock and arm, angle, drift, finite shift budgets and selective erasure'
sha256sum --quiet -c motion.sha256
lean Motion.lean | diff -u Motion.log -
python motion.py | diff -u motion.log -
echo 'Verified moving ruler, midpoint challenge, speed and monitored coincidence controls'
