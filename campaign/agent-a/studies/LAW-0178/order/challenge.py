import z3 as z
import math,sys,json,runpy,numpy as np
from pathlib import Path
# Test code belongs to the same author and reuses the reader.
import test
Q=z.Q
def check(name,want,*constraints):
    s=z.SolverFor('QF_NRA')
    s.set('timeout',10000)
    s.add(*constraints)
    ans=s.check()
    print(name,ans)
    assert ans==want
x,y,w=z.Reals('x y w')
a=1/Q(705600,1)
b=Q(1,2100)-4*x**3
c=Q(1,20)-6*x**2-3*y**2
interval=lambda u,l,h:[l<1000*u,1000*u<h]
# Bracket roots by signs on positive axis. Monotonicity and continuity
# are ordinary analytical arguments, not solver hypotheses on the spectrum.
check('x',z.unsat,z.Or(Q(34,1000)**4>=a,Q(35,1000)**4<=a))
check('y',z.unsat,*interval(x,34,35),z.Or(Q(67,1000)**3>=b,Q(69,1000)**3<=b))
check('initial lower bound counterexample',z.sat,*interval(x,34,35),*interval(y,67,69),x==Q(3499,100000),y==Q(6899,100000),c<Q(169,1000)**2)
check('z',z.unsat,*interval(x,34,35),*interval(y,67,69),z.Or(Q(168,1000)**2>=c,Q(173,1000)**2<=c))
check('slack',z.unsat,*interval(x,34,35),*interval(y,67,69),*interval(w,168,173),4*x+3*y+2*w>=1)
u,v,t=z.Reals('x4 y3 z2')
check('chain fractions',z.unsat,u==a,v==b,t==c,
      z.Or(24*u!=Q(1,29400),6*(4*x**3+v)!=Q(1,350),2*(6*x**2+3*y**2+t)!=Q(1,10)))
p,r=z.Reals('retained shorter_ratio')
check('Poisson rate degeneracy',z.unsat,p==Q(3,4),r>0,r**4==p,24*p!=24*r**4)
check('route degeneracy',z.unsat,p>0,r==p*p,r**3!=p**6)
# Scores below use the actual relations, no moment formula.
C=[[35]*4,[69]*3,[175]*2]+[[1,k,1] for k in range(1,10)]
A=test.layers(C,1024)
rows=[test.stats(A)]
A[-1,:-1]=True
rows.append(test.stats(A))
def peak(hist):
    counts=[v for k,v in hist.items() if int(k)>0]
    return max(counts)/sum(counts)
flat=[peak(row[1][2]) for row in map(json.loads,open(sys.argv[1])) if row[0].startswith('diamond')]
print('flat peak min max >1/3',min(flat),max(flat),sum(v>1/3 for v in flat))
for raw,rep in zip(rows,test.isolate('geometry',rows,np.random.default_rng(178394))):
    print(json.dumps([raw,rep,peak(raw[2])]))
