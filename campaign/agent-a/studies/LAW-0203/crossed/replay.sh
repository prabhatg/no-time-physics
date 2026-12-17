#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet freeze.sha256
for task in algebra strip front; do
 python "$task.py" | diff -u "$task.log" -
done
echo "Verified instant generator traces through order four, crossed strip and light-front rotations"
