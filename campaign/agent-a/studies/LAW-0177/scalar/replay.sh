#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c protocol.sha256 axial.sha256 search.sha256 certify.sha256
sed 's/search.py/first.py/' first.sha256 | sha256sum -c -
for i in first search certify algebra; do
    python "$i.py" | diff -u "$i.log" -
done
"${LEAN:-lean}" Pole.lean | diff -u Pole.log -
echo "scalar audit OK"
