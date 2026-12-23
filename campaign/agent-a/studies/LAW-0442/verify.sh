#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c MANIFEST.sha256 --quiet
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python -V
python -c 'import numpy,scipy,z3,h5py,lal;print(numpy.__version__,scipy.__version__,z3.get_version_string(),h5py.__version__,lal.__version__)'
if [[ ${1:-} != --skip-lean ]]; then
    lean Work.lean > "$tmp/raw"
    grep "^'L442" "$tmp/raw" > "$tmp/Work.log"
    diff -u Work.log "$tmp/Work.log"
fi
cp *.py *.npz "$tmp/"
base=$PWD
cd "$tmp"
if [[ -n ${GWOSC_CACHE:-} ]]; then
    python prepare.py "$GWOSC_CACHE" > prepare.log
    diff -u "$base/prepare.log" prepare.log
    python extra.py "$GWOSC_CACHE" > extra.log
    python - "$base" <<'PY'
import numpy as np,sys,glob
for f in glob.glob('*.npz'):
    for key,val in np.load(f).items():
        assert np.allclose(val,np.load(sys.argv[1]+'/'+f)[key],rtol=1e-8,atol=1e-60)
PY
else
    python extra.py cache --offline > extra.log
fi
python -c "import numpy as np;np.save('psd.npy',np.load('strain.npz')['psd'])"
python maker.py psd.npy
diff -u "$base/truth.json" truth.json
python search.py blind blind.npy > blind.log
python search.py event > event.log
python search.py vary > vary.log
for x in solver modes sensitivity wide; do python "$x.py" > "$x.log"; done
diff -u "$base/solver.log" solver.log
python - "$base" <<'PY'
from pathlib import Path
import sys,math
for name in ['blind','event','vary','wide','extra','sensitivity','modes','solver']:
    def read(f):
        lines=Path(f,name+'.log').read_text().splitlines()
        return ' '.join(row for row in lines if not row.startswith(('blind hash','17081','PSD segment count'))).split()
    a,b=read('.'),read(sys.argv[1])
    assert len(a)==len(b),(name,len(a),len(b))
    for x,y in zip(a,b):
        if x!=y:
            assert math.isclose(float(x),float(y),rel_tol=3e-6,abs_tol=2e-5 if name in ['event','blind','vary','wide','extra'] else 1e-190),(name,x,y)
    print('matched',name)
PY
python figure.py
diff -u "$base/evidence.svg" evidence.svg
echo 'matched figure'
