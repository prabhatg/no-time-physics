"""Supplement the enumeration with exact logical tests of the analytic proof."""
from z3 import *
from collections import Counter
hits=Counter()
def check(label,status,*claims):
    s=Solver()
    s.add(*claims)
    r=s.check()
    assert r==status
    hits[str(r)]+=1
    print(label,r)
p,a,b,c,t,d,x,y,z,w=Reals('p a b c t d x y z w')
check('first party bound',unsat,a<=p,b<=1-p,c<=1,a+b+c>2)
check('private violation',sat,10*a==7,10*b==7,10*c==7,a+b+c>2)
check('bare weight ceiling',unsat,a>=t,b>=t,c>=t,a+b+c==1,3*t>1)
check('probability decomposition',unsat,b+x<=y,c+z<=w,d>=0,a+x+z>a-b-c+d+y+w)
check('resampling',unsat,a-b-c-d+p+t+x-y==0,p>=0,t>=0,x>=0,a>b+c+d+y)
check('blocked mass',unsat,x*y*z*x*y*z==0,x!=0,y!=0,z!=0)
check('nonzero signal',sat,60*a==61,a>1)
for n in (2,3,4):
    v=[Bool('v%d'%i) for i in range(n)]
    check('inverting loop '+str(n),unsat,*[v[i]==v[i+1] for i in range(n-1)],v[-1]==Not(v[0]))
print('supplement totals',hits['unsat'],'unsat',hits['sat'],'sat')
