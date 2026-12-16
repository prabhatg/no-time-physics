#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 follow.sha256
for f in controls cover triple test;do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified independent timing and arm controls, three-shot coincidence and hidden veto bounds'
