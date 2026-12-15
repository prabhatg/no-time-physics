#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256 trap.sha256
python3 -B audit.py | diff -u audit.log -
python3 -B trap.py | diff -u trap.log -
echo 'VERIFIED swerve kinetics, composite audit and 9 Z3 exclusions'
