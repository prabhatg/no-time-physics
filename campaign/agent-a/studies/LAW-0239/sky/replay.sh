#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256 switch.sha256
python - <<'PY'
import sys, math, subprocess, pathlib, re
for name in ['checks','thermal','growth','switch']:
    run=subprocess.check_output([sys.executable,name+'.py'], text=True)
    old=pathlib.Path(name+'.log').read_text()
    num=r'(?<![a-zA-Z])([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)'
    a,b=[re.split(num,x) for x in (run,old)]
    assert a[::2]==b[::2], name
    for x,y in zip(a[1::2],b[1::2]):
        assert math.isclose(float(x),float(y),rel_tol=1e-7,abs_tol=1e-12),(name,x,y)
    print('sky verified',name)
PY
