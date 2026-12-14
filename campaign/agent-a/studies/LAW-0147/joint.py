"""Check the last open 1110 chart, keeping both pivot derivatives."""
import csv,sympy as s,subprocess
from pathlib import Path
X=s.symbols('x0:24')
W=sum(s.Rational(c)*s.prod(X[int(i)] for i in r) for *r,c in csv.reader(open('quartic1110.csv')))
U=sorted(W.free_symbols,key=X.index)
J=[s.expand(W.diff(x).subs({X[22]:1,X[23]:1})) for x in U]
assert len(J)==16
V=[str(x) for x in U if x not in X[22:]]
Path('joint.in').write_text(','.join(V)+'\n0\n'+',\n'.join(str(p).replace(' ','').replace('**','^') for p in J)+'\n')
subprocess.run('msolve -f joint.in -g 2 -m 800 -t 1 -l 2 -o joint.out'.split(),check=True)
assert '[1\n]:' in Path('joint.out').read_text()
print('1110 open chart x22=x23=1, full gradient, 16 equations in 14 variables, basis [1]')
