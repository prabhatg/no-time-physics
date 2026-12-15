from pathlib import Path
from math import isclose
import sys
for name in ('read.log','challenge.log','scan.csv','original.csv','original.log'):
    def stream(path):
        return path.read_text().replace(',',' ').split()
    for i,(a,b) in enumerate(zip(stream(Path(name)),stream(Path(sys.argv[1])/name),strict=True)):
        if a==b:continue
        assert isclose(float(a),float(b),rel_tol=2e-6,abs_tol=2e-10),(name,i,a,b)
    print('verified',name)

