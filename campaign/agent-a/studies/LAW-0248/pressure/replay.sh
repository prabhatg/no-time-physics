#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c freeze.sha256 witnesses.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
verify() {
    local name=$1
    shift
    python "$name.py" "$@" > "$tmp/$name.log"
    diff -u "$name.log" "$tmp/$name.log"
}
verify check
verify contrast
verify certify gb gw sw gt
verify bridge
echo "Pressure tests passed, including nonlinear adversarial transfer."
