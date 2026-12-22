"""Exact brackets conditional on rounded response, Gaussian z and SD.
Rational input is decimal round-trip. The reported endpoint is challenged on both sides."""
import z3 as z
from fit421 import endpoint
from inputs421 import slope,data,drift
from scipy.special import ndtri
a=z.Real('a')
tot={'sat':0,'unsat':0}
def dec(x):return z.RealVal(str(float(x)))
def check(conditions,expected):
    s=z.SolverFor("QF_NRA"); s.set(timeout=5000);s.add(*conditions)
    ans=str(s.check());assert ans==expected,ans
    tot[ans]+=1
for m in 'TGE':
    for i,(y,s) in data.items():
        c=slope(m,i)
        if c is None:continue
        if c==0:
            check([a>1,a*dec(c)!=0],'unsat')
            print(m,i,'flat unsat')
            continue
        if drift(i):
            rhs=(dec(abs(y))+dec(ndtri(.975))*dec(s))**2
            ok=a*dec(c)**2<=rhs
        else:
            rhs=(dec(y) if c>0 else -dec(y))+dec(ndtri(.95))*dec(s)
            ok=2*a<=(1+a)*rhs if i=='Cassini' else a*dec(abs(c))<=rhs
        center=float('%.10g'%endpoint(i,m))
        lo=dec(center)*z.RealVal('0.999999999')
        hi=dec(center)*z.RealVal('1.000000001')
        check([a==lo,a>=0,ok],'sat')
        check([a>=hi,ok],'unsat')
        check([a>=0,a<=lo,z.Not(ok)],'unsat')
        print(m,i,'%.10g'%center,'inside sat above unsat below_rejected unsat')
d,h,q,e=z.Reals('d h q e')
check([(d-d)*h+(d-d)*q+0*e!=0],'unsat')
check([d!=0,d+h==d,q!=d,e==q-d,e!=0],'sat')
print('total',tot['sat'],'sat',tot['unsat'],'unsat')
