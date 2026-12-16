#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lean Gap.lean|diff -u lean.log -
python guard.py|diff -u guard.log -
python evaluate.py|diff -u evaluate.log -
echo 'Verified threshold-only test and asymptotic velocity inequalities'
