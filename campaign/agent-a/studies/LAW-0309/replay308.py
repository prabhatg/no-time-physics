"""Recheck 308's archived results without treating an optimizer's last digits as data."""
import sys,zipfile,tempfile,subprocess,os,json,hashlib
from pathlib import Path
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
archive=Path(sys.argv[1]).resolve()
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='5bbc5e0fa67b7f00a3027a623eed5e8d6f0c36892eab10a261c9553bc3e6a273'
with tempfile.TemporaryDirectory() as t:
    zipfile.ZipFile(archive).extractall(t)
    root=Path(t)/'LAW-0308';os.chdir(root)
    # Run frozen manifest first. Only the ephemeral invocation is changed.
    subprocess.run(['sha256sum','--quiet','-c','MANIFEST.sha256'],check=True)
    orig=Path('verify.sh').read_text()
    code=orig[:orig.index('(cd "$t"')]+r'''
cp certificate.py "$t"/
(cd "$t" && python stems.py > fresh.log && python - <<'PY'
import json
import numpy as np
from stems import problem
for k in [2,3,4]:
    v=json.load(open('solution%d.json'%k))
    x=np.array(v['x'])
    assert len(x)==(16 if k==4 else 5)
    assert len(set(v['pick']))==len(v['pick'])==(10 if k==4 else 1)
    assert v['k']==k and all(y==1 for y in v['signs'])
    assert np.isfinite(x).all() and min(abs(x))>1e-4
    assert max(abs(problem(k)(x)))<1e-9
print('fresh search meets tolerance')
PY
python certificate.py > fresh-cert.log
cat fresh-cert.log|grep ^certified
)
''' + orig[orig.index('for mod in certificate'):]
    subprocess.run(['bash','-c',code,'./verify.sh',*sys.argv[2:]],check=True)
