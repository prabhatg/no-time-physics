#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 park.sha256
python audit.py | diff -u audit.log -
python audit.py grid | diff -u grid.csv -
python data.py | diff -u data.log -
python data.py raw | diff -u counts.csv -
echo 'Exterior bank, selective loss, dose switch and parking passed'
