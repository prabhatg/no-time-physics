#!/usr/bin/env bash
# Optional offline compatibility replay with LAW-0271 extracted next to LAW-0272.
set -euo pipefail
cd "$(dirname "$0")"
here="$PWD"
(cd ../LAW-0271;sha256sum --quiet -c MANIFEST.sha256)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r ../LAW-0271 "$tmp/"
cd "$tmp/LAW-0271"
sed -i '/^[(]cd response;python stats.py/c\python "$PATCH" response' core.sh
sed -i '/-c MANIFEST.sha256/d' verify.sh
export PATCH="$here/compatibility.py"
grep -q 'python "$PATCH"' core.sh
bash verify.sh "$@"
