#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum -c freeze.sha256 extension.sha256 residue.sha256
lean Vertex.lean |diff -u Vertex.log -
python guard.py |diff -u guard.log -
python paths.py |diff -u rays.csv -
python verify.py |diff -u verify.log -
python leg.py |diff -u legs.csv -
python legcheck.py |diff -u leg.log -
cat verify.log leg.log
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp verify.py rays.csv "$d/"
cd "$d"
python - <<'PY'
from pathlib import Path
f=Path('rays.csv')
r=f.read_text().splitlines()
v=r[-1].split(',')
v[6]=v[5]
r[-1]=','.join(v)
f.write_text('\n'.join(r)+'\n')
PY
if python verify.py > /dev/null 2>err; then exit 1; fi
grep -q AssertionError err
echo 'Rejected corrupted planar amplitude'
echo 'Verified tagged and untagged face vertices'
