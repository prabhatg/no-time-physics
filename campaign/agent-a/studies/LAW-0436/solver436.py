from z3 import *
from decision import rules
def check(name,expr,want=unsat):
    s=Solver()
    s.add(expr)
    v=s.check()
    print(name,v)
    assert v==want
x=Int('x')
for law,(n,k) in rules.items():
    check(law,And(0<=x,x<=n,Xor(x>=k,x>k-1)))
    check(law+'-both',And(0<=k-1,k<=n),sat)
A,B,d,p=Reals("A B d p")
check('energy',And(A>B,B>0,Or(d==0,d>=2),A*d*(d-1)/2-B*d<=-B))
check('fresh',And(p>0,(1+p)/2<=Q(1,2)))
check('sum',Xor(49*x>22115,x>=452))
for n in (2,4,6):
    m=[[Int(f"m{i}_{j}") for j in range(n)] for i in range(n)]
    valid=And(*[Or(a==0,a==1) for r in m for a in r],
              *[Sum(*r)==1 for r in m+list(zip(*m))])
    check('symmetric'+str(n),And(valid,*[a==m[0][0] for r in m for a in r]))
    check('nonlocal'+str(n),And(valid,m[0][-1]==1),sat)
