#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Prefix.lean|diff -u lean.log -
for s in classes bounds verify;do python "$s.py"|diff -u "$s.log" -;done
echo 'Verified independent prefix multiplicities, neutral recoil exclusion and unstable free control'
