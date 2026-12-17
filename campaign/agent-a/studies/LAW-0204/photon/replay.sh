#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
lean Response.lean | diff -u lean.log -
python guard.py | diff -u guard.log -
python uniform.py | diff -u uniform.log -
python score.py | diff -u data.log -
python post.py
