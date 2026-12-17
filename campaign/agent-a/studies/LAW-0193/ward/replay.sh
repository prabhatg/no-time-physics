#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 match.sha256
lean Face.lean | diff -u Face.log -
python guards.py | diff -u guards.log -
python build.py | diff -u moments.txt -
python more.py | diff -u more.txt -
python check.py | diff -u check.log -
echo 'Resolved face and strong neutral counterexamples verified'
