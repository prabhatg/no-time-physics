from pathlib import Path
import csv,json,hashlib,math,subprocess,tempfile,sys,os
from itertools import zip_longest
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
for stage,files in json.loads((ROOT/'locks.json').read_text()).items():
    for name,want in files.items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==want,(stage,name)
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    env=dict(os.environ,OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",PYTHONDONTWRITEBYTECODE="1")
    for program in ("predict.py","score.py"):
        subprocess.run([sys.executable,"-B",str(ROOT/program),tmp],env=env,check=True)
    for f in p.iterdir():
        if f.suffix=='.svg':
            assert ET.parse(f).getroot().tag.endswith('svg'); continue
        with f.open() as a,(ROOT/f.name).open() as b:
            for x,y in zip_longest(csv.reader(a),csv.reader(b)):
                assert x is not None and y is not None and len(x)==len(y),f.name
                for u,v in zip(x,y):
                    if u!=v: assert math.isclose(float(u),float(v),rel_tol=1e-8,abs_tol=1e-9),(f.name,u,v)
    print("Clean replay passed; all generated files byte-identical:",all(f.read_bytes()==(ROOT/f.name).read_bytes() for f in p.iterdir()))
