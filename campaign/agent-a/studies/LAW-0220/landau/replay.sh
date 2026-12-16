#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 finite.sha256
lean Landau.lean |diff -u Landau.log -
python check.py |diff -u check.log -
echo 'Verified Landau projection, Wilson sign, gauge controls, continuation and finite smear budgets'
