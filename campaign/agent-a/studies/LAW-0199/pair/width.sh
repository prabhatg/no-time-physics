#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$1
for b in 2 1;do
 python propose.py 192 8 "$b" >"$d/c192w$b"
 python mesh.py 192 8 "$b"|"$d/verify" 192 8 "$d" "$b"
done
