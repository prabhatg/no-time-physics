#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD"
unset PYTHONOPTIMIZE
sha256sum -c --quiet MANIFEST.sha256
sha256sum -c review-inputs.sha256
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
compare() {
    local result="$1"
    shift
    echo "Checking $result"
    "$@" > "$tmp/log"
    diff -u "$result" "$tmp/log"
}
case "${1:-full}" in
    full)
        compare polar.log python polar.py
        compare quadratic6.log python quadratic6.py
        compare cross6.log python cross6.py
        compare linear6.log python linear6.py 1 2 12 11
        compare reciprocal.log python reciprocal.py
        ;;
    certificate) echo 'Using archived cochain traces for the reduction.' ;;
    *) exit 2 ;;
esac
compare branches/axes.log python branches/axes.py
compare mass2.log python mass2.py
compare reduce6.log python reduce6.py
compare certificate.log python certificate.py
compare Rescue.log lean Rescue.lean
compare Reciprocal.log lean Reciprocal.lean
sha256sum -c --quiet MANIFEST.sha256
echo "Review checks matched."
