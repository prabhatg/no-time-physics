#!/bin/bash
set -euo pipefail
d=$1
for w in case1024_68 dual1024_67; do gzip -dc "$w.json.gz" >"$d/$w.json"; done
python verify.py "$d/dual1024_67.json" "$d/case1024_68.json"
python probe.py "$d/case1024_68.json"
python transport.py
python rays.py | diff -u rays.log -
