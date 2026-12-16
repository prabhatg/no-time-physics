#!/usr/bin/env bash
# Run the archived predecessor with a tolerant echo comparison in an isolated copy.
set -euo pipefail
cd "$(dirname "$0")"
here="$PWD"
archive_dir="${ARCHIVE_DIR:-$here/../../../archives}"
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
(cd "$archive_dir" && sha256sum -c LAW-0232.sha256 && unzip -q LAW-0232.zip -d "$temp")
cd "$temp/LAW-0232"
sha256sum --quiet -c MANIFEST.sha256
cmp echo.log "$here/echo.log"
cmp echo.py "$here/echo.py"
cp "$here/compare.py" .
sed 's/evolve witness core echo checks/evolve witness core checks/' replay.sh >run-tolerant.sh
python compare.py
bash run-tolerant.sh "$@"
