#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extension.sha256
lean Particle.lean|diff -u lean.log -
for m in traces high rough loop tower;do python "$m.py"|diff -u "$m.log" -;done
echo "Verified threshold singlet loop, longitudinal Ward cancellation and tower insertions"
