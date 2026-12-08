#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c protocol.sha256 lock.sha256
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
python predict.py --out "$tmp"
python run.py --lock "$tmp" --out "$tmp"
python - "$tmp" <<'PY'
import csv,math,sys
from pathlib import Path
for name in ('contact_bench','forecast','forecast_spectra','forecast_layers','ledger','spectra','layers','checks'):
    with Path(name+'.csv').open() as f,(Path(sys.argv[1])/(name+'.csv')).open() as g:
        ref,new=list(csv.reader(f)),list(csv.reader(g))
    assert ref[0]==new[0] and len(ref)==len(new),name
    for a,b in zip(ref[1:],new[1:]):
        assert len(a)==len(b)
        for j,(v,w) in enumerate(zip(a,b)):
            if v!=w:
                assert math.isclose(float(v),float(w),rel_tol=1e-9,abs_tol=1e-11),(name,j,v,w)
assert (Path(sys.argv[1])/'T30_recoil.svg').stat().st_size>1000
print('All ledger, spectrum, tomography, exposure and check tables reproduced.')
PY
if [[ ${1-} == --formal ]]; then
    (cd formal && lean Ballistic.lean && python3 check.py)
fi
