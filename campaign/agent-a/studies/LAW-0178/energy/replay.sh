#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v lean >/dev/null; then export PATH="/tmp/lean-4.19.0-linux/bin:$PATH"; fi
sha256sum -c freeze.sha256
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
{ python --version; lean --version; lean Guards.lean; echo 'Lean proofs passed'; } > "$work/lean.log"
diff -u lean.log "$work/lean.log"
python audit.py > "$work/audit.log"
diff -u audit.log "$work/audit.log"
echo 'Energy and physical review reproduced'
