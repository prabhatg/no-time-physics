import z3 as z
def check(name,goal,*assume):
    s=z.SolverFor('QF_NRA');s.add(*assume,z.Not(goal));out=s.check()
    print(name,out);assert out==z.unsat
a,b,c,h,x,y,p,q=z.Reals('a b c h x y p q')
check('positive-scale-row',a*h*h+2*b*h+c>1,a>0,h>0,c>1,z.Or(b>=0,a*(c-1)>b*b))
check('orthogonal-remainder',a+b>1,a>1,b>=0)
check('schur-two', (p*x+q*y)**2<=(p*p+q*q)*(x*x+y*y))
check('CAR-diagonal',1-a-b<0,a+b>1)
# No closed strictly increasing chain. Any permutation preserving every index weakly
# with at least one strict increase changes the sum.
for n in [2,4,8,16]:
    f=[z.Int('i'+str(i)) for i in range(n)]
    s=z.Solver();s.add(z.Distinct(f))
    for i,u in enumerate(f):s.add(i<=u,u<n)
    s.add(z.Or([u>i for i,u in enumerate(f)]))
    print('determinant nonidentity',n,s.check());assert s.check()==z.unsat
f=z.Int('families')
s=z.Solver()
s.add(f>0,f!=3,(4*f)%2==0,f*(6-192+24-54+216)==0,f*(6-12+6-6+6)==0)
assert s.check()==z.sat
print('anomaly rival family count',s.model()[f])
