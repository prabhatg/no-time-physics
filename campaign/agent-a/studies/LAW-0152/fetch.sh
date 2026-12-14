#!/usr/bin/env bash
set -euo pipefail
target=${1:-oxford}
mkdir -p "$target"
for name in sms202.m GUTall.m; do
 curl --fail --location --retry 2 "https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/linebundlemodels/$name.gz" -o "$target/$name.gz"
done
