"""Exact local inequalities plus finite, explicit incidence tests."""
from z3 import *
from itertools import product,combinations
def check(name,conds,want=unsat):
    s=Solver()
    s.set(timeout=15000)
    s.add(*conds)
    result=s.check()
    print(name,result)
    assert result==want
k,a,b,r,p,q,t,u,v,d=Reals("k a b r p q t u v d")
check('Wilson-margin',[41*k==5,a>=-6,a<=6,b==1-k*a,41*b<11])
check('pointwise-positive-operator-negative',[p==q,p+q==1,a==Q(1,4),b==Q(3,4),a*p+b*q==p,a-b<0],sat)
check('finite-flux', [p>0,q>0,Or(a!=0,b!=0),p*a*a+q*b*b<=0])
check('cover-curvature',[3*u+35*v==1,4*(u+9*v)!=1+u+v])
check('cover-positive',[u>=0,v>=0,3*u+35*v==1,a>=-1,a<=1,b>=-1,b<=1,1+u*a+v*b< Q(2,3)])
check('all-odd-gap',[r>Q(3,5),r<1,35*r*(1+r)<=3*9*(1+r**3)])
check('lowest-gap',[r>0,r<1,35*(1+r)<=3*11*(r+r*r)])
check('lowest-weight-ratio',[r>0,r<1,6*a==1+r,70*b==r+r*r,3*r*a!=35*b])
check('disjoint-hessian',[d>0,d<1,u==d*(1+u),9*v==d*(1+v),u<=v])
def at(x,i):
    return tuple((a+(j==i))%L for j,a in enumerate(x))
for L in [3,4]:
    sites=list(product(range(L),repeat=3))
    edges={(x,i):Int('f_%d_%s_%d'%(L,x,i)) for x in sites for i in range(3)}
    for twist in [False,True]:
        div=dict.fromkeys(sites,0)
        for (x,i),f in edges.items():
            sign=-1 if i==0 and x[0]==L-1 and twist else 1
            div[x]+=f
            div[at(x,i)]-=sign*f
        for charge in [0,1,2]:
            allowed=(charge==0 or (twist and charge==2))
            check('L%d twist%d Q%d'%(L,twist,charge),[n==(charge if x==sites[0] else 0) for x,n in div.items()],sat if allowed else unsat)
        if twist:
            cond=[n==(2 if x==sites[0] else 0) for x,n in div.items()]
            # Each x cut has flux one for a source of charge two in slice zero.
            # Add proved parity lemmas to avoid exponential integer mod branching.
            for j in range(L):
                sl=[f for (x,i),f in edges.items() if i==0 and x[0]==j]
                check('L%d cut flux %d'%(L,j),cond+[Sum(sl)!=1])
                cond.append(Sum(sl)==1)
                check('L%d parity %d'%(L,j),[Sum(sl)==1,Sum([f%2 for f in sl])<1])
                cond.append(Sum([f%2 for f in sl])>=1)
            for bound in [L-1,L]:
                if bound==L:
                    cond.extend(f==int(i==0 and x[1:]==(0,0)) for (x,i),f in edges.items())
                check('L%d odd-links<=%d'%(L,bound),cond+[Sum([f%2 for f in edges.values()])<=bound],sat if bound==L else unsat)
# A selected odd factor must meet an even number of selected faces on each link.
L=4
sites=list(product(range(L),repeat=4))
cofaces={(x,i):[] for x in sites for i in range(4)}
F=[]
for x in sites:
    for i,j in combinations(range(4),2):
        p=Bool('p%d'%len(F))
        F.append(p)
        for e in [(x,i),(x,j),(at(x,j),i),(at(x,i),j)]:cofaces[e].append(p)
from functools import reduce
cons=[Not(reduce(Xor,ps)) for ps in cofaces.values()]
for n in [5,6]:
    check('nonempty-closed-sheet<=%d'%n,cons+[F[0],PbLe([(p,1) for p in F],n)],sat if n==6 else unsat)
