#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "${1:-$here/../LAW-0299}"
cmp "$here/cone.py" cone.py
cmp "$here/alpha.log" alpha.log
sed -e '/^cd /d' -e 's|python compare.py|python "$here/compare.py"|' verify.sh | env here="$here" bash
