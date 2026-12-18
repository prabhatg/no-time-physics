#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 extra.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Holes |diff -u Holes.log -; fi
python -B holes.py |diff -u holes.log -
echo 'Old-site deficit, marked holes and apex-summed shear witnesses passed'
