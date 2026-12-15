#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c targets.sha256
lean_exe=${LEAN:-lean}
if ! command -v "$lean_exe" >/dev/null && [[ -x /tmp/lean-4.19.0-linux/bin/lean ]]; then
  lean_exe=/tmp/lean-4.19.0-linux/bin/lean
fi
{ "$lean_exe" --version; "$lean_exe" Check.lean; python3 -B checks.py; } | diff -u evidence.log -
echo "LAW-0177 mathematics checks reproduced"
