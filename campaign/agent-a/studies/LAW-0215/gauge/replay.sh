#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 tower.sha256 sample.sha256
lean Noise.lean |diff -u Noise.log -
python diamond.py |diff -u diamond.log -
echo 'Verified phase insertions, causal noise floor, two charged Gram constructions and router controls'
