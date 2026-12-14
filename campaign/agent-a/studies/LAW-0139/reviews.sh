#!/usr/bin/env bash
set -euo pipefail
sha256sum -c B.sha256
for n in e1_kernels e2_threshold e3_rules f1_phase_memory_moduli; do
  if [[ "$#" == 0 ]]; then python3 -I "$n.py" > "$n.log"; fi
  if diff -u -L "$n.out" -L "$n.log" "$n.out" "$n.log" > "$n.diff"; then
    echo MATCH > "$n.diff"
  else
    test "$?" = 1
  fi
done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sed -e 's/^PART1=False/PART1=True/' -e "/^print('3) F(r)/,\$d" e2_threshold.py > "$tmp/enabled.py"
python3 -I "$tmp/enabled.py" > extra.log
python3 -I - <<'PY'
import re
from pathlib import Path
def read(s): return Path(s).read_text().splitlines()
for n in ['e1_kernels','e3_rules']:
    assert read(n+'.diff')==['MATCH']
raw=read("e2_threshold.log")
expected=read("e2_threshold.out")
extra=read("extra.log")
assert raw==expected[19:] and extra[:20]==expected[:20]
assert len(extra[20:])==5
for row in extra[20:]:
    for error in re.findall(r'\|f\d-d\| ([^ ]+)',row):
        assert error=='-' or float(error)<2e-39
print('e2 matched all stored rows across raw and enabled runs. Extra rows follow.')
print(*extra[20:],sep='\n')
def strip(s): return re.sub(r'\d\.\de-1[56]', 'roundoff', s)
f='f1_phase_memory_moduli'
a,b=read(f+'.out'),read(f+'.log')
assert list(map(strip,a))==list(map(strip,b))
print('f1 differing lines within displayed roundoff diagnostics',sum(x!=y for x,y in zip(a,b)))
PY
