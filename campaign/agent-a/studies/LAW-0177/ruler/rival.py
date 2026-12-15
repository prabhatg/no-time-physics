"""An exploratory attack that shares the two first order statistics."""
import numpy as np, z3 as z
from test import isolate,stats
import test
print('Z3',z.get_version_string())
u,v,w=z.Reals('u v w')
s=z.Solver()
s.set(timeout=10000)
s.add(u>0,v>u,w>v,u+v+w==1,4*(u*v+v*w+w*u)==1,84*u*v*w==1)
# Existence also follows from the three sign changes in the report.
s.add(z.Or(10*2*(u*v+v*w+w*u)!=5,350*6*u*v*w!=25))
status=s.check()
print('contrary moment equations',status)
assert status==z.unsat
rng=np.random.default_rng(177094)
test.sample=rng
roots=np.sort(np.roots([1,-1,.25,-1/84]))
assert np.all(roots>0) and np.isrealobj(roots)
# Put event IDs into near-equal groups with deterministic layer sizes.
groups=np.arange(32768)%5
n=np.bincount(groups)
cut=np.rint(np.cumsum(roots)[:2,None]*n).astype(int)
layers=((np.arange(32768)//5)>=cut[:,groups]).sum(axis=0)
def relation(i,j):
    return (groups[i]==groups[j]) & (layers[i]!=layers[j])
packet=stats(groups,custom=relation)
print('roots',*[f'{x:.8f}' for x in roots])
pred=isolate('infer.py',[packet])[0]
print('blind counts, dimension and acceptance',packet,pred)
assert pred==[4,True]
