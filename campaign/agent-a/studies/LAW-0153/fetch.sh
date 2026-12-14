#!/usr/bin/env bash
set -euo pipefail
dir=${1:-oxford}
mkdir -p "$dir"
base="https://www-thphys.physics.ox.ac.uk/projects/CalabiYau"
curl --fail --location --retry 2 "$base/linebundlemodels/sms202.m.gz" -o "$dir/sms202.m.gz"
curl --fail --location --retry 2 "$base/discretesymmetries/symmlst.txt" -o "$dir/symmlst.txt"
