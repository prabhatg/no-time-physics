#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 followup.sha256
for m in radial cosmo gradient;do python "$m.py"|diff -u "$m.log" -;done
echo "Verified quartic link, two-radius profile, radiation comparison and tidal gradient"
