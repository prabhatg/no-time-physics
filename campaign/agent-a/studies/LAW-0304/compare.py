import sys,numpy as np
a,b=[open(f).read().splitlines() for f in sys.argv[1:]]
assert len(a)==len(b)
for x,y in zip(a,b):
    u,*v=x.split();t,*w=y.split()
    assert t==u and np.allclose(list(map(float,v)),list(map(float,w)),atol=1e-8,rtol=1e-7),(x,y)
