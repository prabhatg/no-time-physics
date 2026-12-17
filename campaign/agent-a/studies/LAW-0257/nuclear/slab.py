from flint import arb as A, ctx
from z3 import Reals, SolverFor, sat, unsat

a,b,u,v,x,y,r,s,k = Reals("a b u v x y r s k")
def check(name, answer, *eqs):
    z=SolverFor('QF_NRA')
    z.add(*eqs)
    got=z.check()
    assert got==answer
    print(name,got)
check("universal",unsat,(r*a)*b != (r*b)*a)
check("mass_defect",unsat,a>b,b>0,k>0,1+k*a<=1+k*b)
check("one_sided",sat,a>b,b>0,u>0,v>0,a*u==b*v,a*u*r==b*v*r,r>0)
check("paired_product",unsat,a>b,b>0,u*v==1,x*y==1,(a*u)*(a*v)==(b*x)*(b*y))
check("drift",sat,a>b,b>0,u>0,v>0,u*v!=1,(a*u)*(a*v)==b*b)
check("clock_null",unsat,r>0,s>0,a>0,b>0,(r*a)*(s*b)!=(r*b)*(s*a))
check("trace_change",sat,r>0,s>0,a>0,b>0,(r*a)*(s*b)!=(s*b)*(s*a))

for ctx.prec in (128,192):
    print("bits",ctx.prec)
    H=A("1.00782503223 +/- 9e-11")
    n=A("1.00866491606 +/- 4e-10")
    def defect(Z,N,m):
        M=A(m)
        return (Z*H+N*n)/M-1
    T=defect(22,26,"47.94794198 +/- 3.8e-7")
    P=defect(78,117,"194.9647917 +/- 1e-6")
    W=defect(74,110,"183.95093092 +/- 9.4e-7")
    rho=19300
    c=299792458
    L=A('6.62607015e-34')*c/(2*A.pi()*A('1.602176634e-19')*A('.005'))
    G=A("6.67430e-11 +/- 1.5e-15")
    d,t,h=map(A,("52e-6","100e-6","20e-6"))
    F=2*A.pi()*G*rho*L/3*(1-(-t/L).exp())*(-d/L).exp()
    g=F*L/h*(1-(-h/L).exp())
    da=g*(1+W)*(T-P)
    dy=L*((1+T)/(1+P)).log()
    dz=F*L/c**2*(1-A(-1).exp())
    X=700000/L
    ceiling=((1+X).log()-X)/A(10).log()
    for key,val in dict(ti=T,pt=P,w=W,delta=T-P,lambda_um=L*10**6,
      slab_ms2=g,contrast_ms2=da,gap_nm=dy*10**9,
      paired_ratio=((1+T)/(1+P))**2,redshift=dz,clock_gap=A('5.5e-19')/dz,
      log10_at_700km=ceiling,normalization_gap=A('.923')*3,
      coeff_delta=(1+W)*(T-P)/3).items():
        print(key,val.str(11))
    assert T>P and da>0 and ceiling < -7*10**9
    assert A("1.79e-14")<da<A("1.80e-14")
    assert A("33.77")<dy*10**9<A("33.79")
    assert A("1.00171")<((1+T)/(1+P))**2<A("1.00172")
    assert A("7.28e-33")<dz<A("7.29e-33")
