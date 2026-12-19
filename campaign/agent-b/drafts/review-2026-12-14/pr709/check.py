import sympy as sp, numpy as np, random
from fractions import Fraction as F
print("== 1. Pole identity E_N(x/(x+b)) = prod x_i/(x_i+b), exact, random nodes")
random.seed(334)
for N in (3,4,6,8):
    xs=random.sample([sp.Rational(k,7) for k in range(1,80)],N); b=sp.Rational(random.randint(1,50),13)
    w=[sp.prod([xj/(xj-xi) for xj in xs if xj!=xi]) for xi in xs]
    E=lambda f: sp.nsimplify(sum(wi*f(xi) for wi,xi in zip(w,xs)))
    lhs=E(lambda x:x/(x+b)); rhs=sp.prod([x/(x+b) for x in xs])
    contacts=[E(lambda x,k=k:x**k) for k in range(1,N)]
    print(f" N={N} identity {sp.simplify(lhs-rhs)==0}  constant passes {E(lambda x:1)==1}  x^1..x^{N-1} vanish {all(c==0 for c in contacts)}")
print("== 2. Spin weights (4D, conserved sources): static and traceless-probe normalisation")
U,V=sp.symbols('U V')
mass0=2*U-V; mass2=(3*U-V)/2; scal=V
print(" static (U=V=1):",[e.subs({U:1,V:1}) for e in (mass0,mass2,scal)]," light (V=0) relative to massless:",[sp.nsimplify(e.subs({V:0})/mass0.subs({V:0})) for e in (mass0,mass2,scal)])
print("== 3. Blind challenge bounds recomputed from blind.dat (eps=1e-5)")
rows=[l.split() for l in open('../w709/campaign/agent-a/studies/LAW-0334/blind.dat') if l.strip()]
xs=[F(r[0]) for r in rows]; G=[F(r[1]) for r in rows]; H=[F(r[2]) for r in rows]
for N in (3,4,5,6):
    x=xs[:N]; w=[np.prod([F(1)]+[xj/(xj-xi) for xj in x if xj!=xi]) for xi in x]
    EG=sum(wi*g for wi,g in zip(w,G)); EH=sum(wi*h for wi,h in zip(w,H)); D=F(1,100000)*sum(abs(wi) for wi in w)
    lo=float(4*EH-3*EG-7*D); hi=float(EH+D)
    print(f" N={N} l1 {sum(abs(wi) for wi in w)} lower {lo:.6f} upper {hi:.6f} contains 11/14={11/14:.6f}: {lo<=11/14<=hi}")
print("== 4. Aitken extrapolation of A's clock errors (exterior/interior 2,4,8)")
for name,s in (("vacuum correlation error %",(9.92,7.13,5.68)),("fourth-probe error %",(45.28,35.14,31.19))):
    a,b,c=s; lim=c-(c-b)**2/((c-b)-(b-a))
    print(f" {name}: geometric-tail limit {lim:.2f} (ratio of steps {(c-b)/(b-a):.3f})")
print("== 5. Equivalence-principle bound as a coupling limit (eta scales as coupling squared)")
for eta_b,label in ((8.7621997807766e-8,'benchmark charge 8'),(3.4338345471890e-8,'charge 6'),(1.6165147366760e-7,'charge 10')):
    print(f" {label}: eta {eta_b:.3e}; MICROSCOPE ~1e-15 needs coupling <= {np.sqrt(1e-15/eta_b):.2e} of the benchmark")
print(" alpha drift: benchmark 4.0e-15/yr vs (1.0+-1.1)e-18/yr -> linear in coupling x roll: <= ~8e-4 of the benchmark at 2 sigma (3.2e-18 / 4.0e-15)")
print(" Cassini: gamma-1 = -1.28e-4 scales as coupling^2 -> coupling <= ~0.44 of the benchmark at 2 sigma (sqrt(2.5e-5 / 1.28e-4), weakest)")
