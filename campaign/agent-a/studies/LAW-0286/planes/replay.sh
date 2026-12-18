#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c plan.sha256
python incidence.py | diff -u incidence.log -
echo 'Mirror incidence, ordering and fixed-site mass tests passed'
