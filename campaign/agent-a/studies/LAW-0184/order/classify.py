from itertools import permutations,product,combinations
import z3 as z
import numpy as np
# Recover the eight unmarked neighbors and their opposite relation from local incidences.
def box(a,b):
    return tuple((min(x,y),max(x,y)) for x,y in zip(a,b))
def count(b):
    return int(np.prod([u-l+1 for l,u in b]))
o=(0,)*4
P=list(product(range(-1,2),repeat=4))
def adj(x):return set(y for y in P if count(box(x,y))==2)
N=sorted(adj(o));F=[adj(x) for x in N]
pairs=[(i,j) for i,j in combinations(range(len(N)),2) if F[i]&F[j]=={o}]
G=[p for p in permutations(range(8)) if all(tuple(sorted((p[i],p[j]))) in pairs for i,j in pairs)]
print('points, neighbors, opposite pairs, stabilizer candidates',len(P),len(N),pairs,len(G))
assert len(G)==384
def query(name,eq,want=z.unsat):
    s=z.Solver();s.add(*eq);ans=s.check();print(name,ans);assert ans==want
# Cone directions may be counted as future only by breaking a symmetry.
p=z.Bools(' '.join('f'+str(i) for i in range(8)))
unique=[z.Not(z.And(p[i],p[j])) for i,j in pairs]
query('kinematic neighbors as future',unique+[z.Or(p)]+[p[u]==p[0] for u in range(8)])
query('unmarked future after choosing orientation',unique+[p[0],z.Sum([z.If(v,1,0) for v in p])==1],z.sat)
# With time chosen, independent coefficients survive a common spatial symmetry.
a,b,c,d,e,f=z.Reals('a b c d e f')
Q=[a>0,b>0,c>0,d>0]
query('temporal stabilizer allows split',Q+[a*d!=b*c],z.sat)
query('full covariance forbids split',Q+[a==b,c==d,a*d!=b*c])
query('single response gives no transfer arrow',[a>0,b>0,c>0,d>0,a*d==b*c,a!=b],z.sat)
# Leading Wilson mass does not scale away if it is held fixed in cutoff units.
query('two derivative leading, quartic independent',[a==b,c==d,e!=f],z.sat)
# C* string endpoints. Integrate lattice gauge transformations on a line of length four.
g=z.Reals('g0 g1 g2 g3')
delta=sum(g[i]-g[i+1] for i in range(3))+g[3]+g[0]
query('single winding charge two',[delta!=2*g[0]])
n=z.Int('n')
query('unit charge impossible',[2*n==1])
# Exact massless mixed and axial dispersion at equal |p|. sin² and cos on p=(5k,0,0),(4k,3k,0).
for k in [.2,.1,.05,.025,.0125]:
    a=np.array([[5.,0,0],[4.,3,0]])*k
    t=1+(1-np.cos(a)).sum(1)
    v=np.arccosh((1+t*t+(np.sin(a)**2).sum(1))/(2*t))/(5*k)
    w=2*np.arcsinh(np.linalg.norm(np.sin(a/2),axis=1))/(5*k)
    print('momentum, two Wilson and two Maxwell E/|p|',*(f'{y:.9f}' for y in [5*k,*v,*w]))
