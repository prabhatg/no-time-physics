"""Agent B independent float check of the LAW-0193 disk exclusion table (tight.csv).
Recomputes D(0), the conditional mean bound, q, c and r1000 from the stated formulas,
and grid-checks the two analytic lemmas used (H0 >= r^2 and the complex-shift loss)."""
import numpy as np, csv, sys
from scipy import integrate
from math import log, asinh, sqrt, sinh, cosh, pi
# D(0) = (2/3) sum_j P^j(0,0); P = prod of four (1,4,1)/6 steps; P^j(0,0) = p_j^4 with p_j central prob.
def central(J):
    p=np.zeros(2*J+1); p[J]=1.0; out=[1.0]
    for j in range(J):
        p=(np.roll(p,1)+4*p+np.roll(p,-1))/6; out.append(p[J])
    return np.array(out)
c=central(4000); D0=(2/3)*np.sum(c**4)
tail=(2/3)*sum((3/(2*pi*j))**2 for j in range(4001,10**6))  # p_j ~ sqrt(3/(2 pi j)) since variance 1/3 per step
print(f"D(0) partial sum to 4000 = {D0:.6f}; asymptotic tail ~ {tail:.2e}; total ~ {D0+tail:.6f}; claimed < .903")
# Lemma 1: 3(1-P)/2 >= r^2, r = max|k_i|/pi.  Lemma 2: Re H(k0+i g/2) >= H(k) - sinh^2(g/4).
rng=np.random.default_rng(1); worst1=1e9; worst2=1e9
for _ in range(200):
    k=rng.uniform(-pi,pi,(20000,4)); g=rng.uniform(0,3)
    f=(2+np.cos(k))/3; P=f.prod(1); H0=1.5*(1-P); r=np.abs(k).max(1)/pi
    worst1=min(worst1,(H0-r**2).min())
    f0=(2+np.cos(k[:,0])*cosh(g/2))/3; ReH=1.5*(1-f0*f[:,1:].prod(1))
    worst2=min(worst2,(ReH-(H0-sinh(g/4)**2)).min())
print(f"min(H0-r^2) = {worst1:.3e} (>=0 expected); min(ReH_shift-(H0-sinh^2)) = {worst2:.3e} (>=0 expected)")
def mom(n,a):
    f=lambda u: u**(a/2)*np.exp(n*(np.log1p(-u)+u)) if u<1 else 0.0
    return integrate.quad(f,0,1,limit=400,points=[min(.5,3/np.sqrt(n+1))])[0]
rows=list(csv.DictReader(open(sys.argv[1])))
bad=0; ex=0
for R in rows:
    k=int(R['k']); n=int(R['N']); m=1/k
    y=n*m**4*log(1+1/m**2)
    mu=mom(n,1)/mom(n,0)+y
    q=mu+4*m*m*0.903
    b0=m*m/1000
    B=2*log(1+1/b0); c=4*n*m**4*B
    s2=m*m*(1-q)-b0
    r = 0 if (s2<=0 or c>=1) else 2000*asinh(sqrt(s2))/m
    gam_over_M=(2*m*r/1000)/(2*asinh(m))
    rA=int(R['r1000']); ok = (r==0 and rA==0) or (rA>0 and rA<=r+1)
    bad+= not ok; ex+= gam_over_M>1.5
    print(f"k={k:3d} N={n:5d} mu={mu:.4f} q={q:.4f}(A {int(R['q10000'])/1e4:.4f}) c={c:.4f} r_B={r:7.1f} r_A={rA:5d} gamma/M={gam_over_M:.3f} {'OK' if ok else 'MISMATCH'}")
print("rows",len(rows),"mismatches",bad,"gamma/M>1.5:",ex)
