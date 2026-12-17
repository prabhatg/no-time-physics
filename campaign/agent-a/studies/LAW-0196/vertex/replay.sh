#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum -c freeze.sha256 extension.sha256 quartic.sha256 contact.sha256
lean Repeat.lean | diff -u Repeat.log -
python guard.py | diff -u guard.log -
python orders.py | diff -u orders.log -
python walks.py | diff -u walks.log -
python probe.py | diff -u results.csv -
python verify.py | diff -u verify.log -
cat verify.log
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp verify.py walks.log orders.log results.csv "$d/"
cd "$d"
python - <<'PY'
from pathlib import Path
p=Path('results.csv')
rows=p.read_text().splitlines()
source=rows[1].split(',')
mixed=rows[5].split(',')
assert mixed[2:4]==['rival','mix']
mixed[-2:]=source[-2:]
rows[5]=','.join(mixed)
p.write_text('\n'.join(rows)+'\n')
PY
if python verify.py > /dev/null 2>err; then exit 1; fi
grep -q AssertionError err
echo 'Rejected forged mixed reading'
cp "$OLDPWD/results.csv" results.csv
python - <<'PY'
from pathlib import Path
p=Path('walks.log')
rows=p.read_text().splitlines()
rows[-1]='total 0 0'
p.write_text('\n'.join(rows)+'\n')
PY
if python verify.py > /dev/null 2>err; then exit 1; fi
grep -q AssertionError err
echo 'Rejected erased fourth response'
