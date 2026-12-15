"""Z3 check independent of barycentric computation."""
import z3 as z
from fractions import Fraction as F
print('Z3',z.get_version_string())
def guard(label,expect,*claims,linear=False):
    s=z.SolverFor('QF_LRA' if linear else 'QF_NRA')
    s.add(*claims)
    result=s.check()
    print(label,result)
    assert result==expect
    if result==z.sat:
        prob=[s.model().eval(a).as_fraction() for a in weights]
        print("ordered model", *prob)
        # Exact replay in the thermal two-channel model with rational factors
        # ranging from 1/5 to 4/5 and canonical residues at T=12.
        for sign,rho in [(1,F(1,2)),(-1,F(1))]:
            records=[]
            for odd in [True,False]:
                vals=[(F(1,5)+F(3*u,640),p) for i,(u,p) in enumerate(zip(nodes,prob)) if bool(i%2)==odd]
                assert sum(p for x,p in vals)==1 and min(p for x,p in vals)>0
                raw=[(x,p*(1+sign*x**12)) for x,p in vals]
                norm=sum(a for x,a in raw)*(1+rho if sign>0 else 1)
                records.append([sum(a*(x**j+rho*x**(12-j))/(1+sign*x**12) for x,a in raw)/norm for j in range(13)])
            assert records[0]==records[1]
            if sign==1: assert records[0][0]+records[0][-1]==1
        print('model thermal replay passed')
nodes=[0,2,7,16,28,41,56,72,87,100,112,121,126,128]
weights=[z.Real('w'+str(j)) for j in nodes]
base=[a>0 for a in weights]+[sum(weights[1::2])==1, weights[-1]>z.Q(7,100),weights[-2]>z.Q(16,100)]
for k in range(14):
    base.append(sum((-1)**i*(u**k)*a for i,(u,a) in enumerate(zip(nodes,weights)))==0)
    if k>=12:
        guard('matching through '+str(k), z.sat if k==12 else z.unsat,*base,linear=True)
a,b,x,y=z.Reals('a b x y')
guard('two positive levels fake rank one',z.unsat,a>0,b>0,x>y,y>=1,
    (a*x*x+b*y*y)*(a+b)==(a*x+b*y)**2)
guard('reversed gap ordering',z.unsat,0<x,x<y,y<1,
    z.Or((x+63*y)/64>=y,(x+63*y)/64<=x))
guard('invalid thermal denominator',z.unsat,0<x,x<1,z.Or(1-x**12<=0,1+x**12<=0))
guard('fermionic jump failure',z.unsat,a>=0,x>0,x<1,
    (1+a*x**12)+(a+x**12)!=(1+a)*(1+x**12))
guard('massless speed within 1 percent',z.unsat,64*x==3+63,x<=z.Q(101,100))
guard('massive speed within 1 percent',z.unsat,x>0,64*x*x==9+63,x<=z.Q(101,100))
