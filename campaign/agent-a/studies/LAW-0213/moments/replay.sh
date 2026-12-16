#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 tail.sha256 gate.sha256
lean Moments.lean | diff -u Moments.log -
lean Gate.lean | diff -u Gate.log -
echo 'Verified positive continuous spectral rivals, span criterion and capped tail and integrated two-gate theorems'
