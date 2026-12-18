#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]]; then
    bash ../proof.sh Phase | diff -u Phase.log -
fi
test "$(grep -c 'depends on axioms' Phase.log)" -eq 4
if grep -E 'error|warning|sorryAx' Phase.log;then exit 1;fi
python -B check.py |diff -u check.log -
echo 'Lowest-mode phase clock, speed and winding challenges passed'
