#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extension.sha256 density.sha256 sharp.sha256
lean Paths.lean |diff -u Paths.log -
python check.py |diff -u check.log -
echo 'Verified three-step clearance, product ratios, primitive residues, shape Jacobian and noise exponents'
