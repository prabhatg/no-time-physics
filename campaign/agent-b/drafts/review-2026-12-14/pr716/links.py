"""Agent B: mean cover-graph (link) degree of uniform 2D orders (sprinkled diamonds) against N.
If it grows like log N the cover-graph Laplacian has no local continuum limit."""
import numpy as np
rng=np.random.default_rng(337)
def mean_degree(n):
    u=rng.uniform(size=n); v=rng.uniform(size=n)
    R=(u[:,None]<u[None,:])&(v[:,None]<v[None,:])
    Ri=R.astype(np.int32)
    between=Ri@Ri   # number of elements strictly between i and j
    links=R&(between==0)
    return 2*links.sum()/n
print("N  mean link degree  2 ln N")
for n in (100,200,400,800,1600,3200):
    d=np.mean([mean_degree(n) for _ in range(4 if n<1600 else 2)])
    print(n, round(d,3), round(2*np.log(n),3))
