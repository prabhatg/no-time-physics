#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if (( $# > 1 )); then echo "usage: bash replay.sh [--formal]" >&2; exit 2; fi
case "${1-}" in
    ""|--formal) ;;
    *) echo "usage: bash replay.sh [--formal]" >&2; exit 2 ;;
esac
python3 -B replay.py
if [[ "${1-}" == "--formal" ]]; then bash pooled_witness/replay.sh; fi
