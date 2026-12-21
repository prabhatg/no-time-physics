"""Post-protocol challenges. The original predictions and trial scores stay frozen."""
from math import comb, pi, sin, cos, sqrt, prod
import csv
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import t, binomtest, binom, norm
from locus385 import R, lip
import sympy as sp

# Perturbation of h+/(1+A) only on [1/8,6]. Check positivity and 2H' >= h.
ell = R(6).sqrt()*105/400
eps = R(3)/10000
for j in range(4,192):
    s = (R(j)/32).union(R(j+1)/32)
    d,e,f,_ = lip(s)
    h = (d+e/50+3*f/100).imag/(R.pi()*ell*s)
    assert h>0 and (2/R('1.04540')-1)*h>2*eps*s**2*(s+1), j
print('additive rival: 188 Arb cells passed')
# U_7 polynomial. After changing s to a+b*x integrate the powers
# of x against sqrt(1-x^2) using exact Catalan moments in units of pi.
x = sp.Symbol('x')
a, b = sp.Rational(49,16), sp.Rational(47,16)
s = a+b*x
for j in range(-2,4):
    poly = sp.Poly(sp.expand(s**(j+2)*(s+1)*sp.chebyshevu(7,x)), x)
    m = sum(c*sp.catalan(i//2)/2**(i+1) for (i,),c in poly.terms() if i%2==0)
    assert m==0
    print('difference moment', j, m)
for v in ['.25','1','2','4']:
    z = R(v)
    u = z+R(49)/16
    r = (R(47)/16)/(u+(u*u-(R(47)/16)**2).sqrt())
    delta = -R.pi()*eps*z**3*(1-z)*r**8
    def integrand(theta):
        y = (49+47*cos(theta))/16
        return .0003*float(v)*y*y*(1+y)*sin(8*theta)*sin(theta)*47/(16*(float(v)+y))
    check, _ = quad(integrand,0,pi,epsabs=1e-14,epsrel=1e-12)
    assert abs(check-float(delta))<1e-14
    print('z',v,'delta K',delta.str(10))

# A reader with no p, simulation times, distances or density in its API.
def score(pairs, related, total, counts, empty):
    if not pairs or not total or not 0<related/pairs<.125:
        return np.nan
    D = brentq(lambda x: 2*prod((x-j)/(2*x-j) for j in range(4))-related/pairs,
               3,1.e8)
    if min(np.diff(counts))<=0 or counts[0]/total<.12**D or counts[4]/total>.85**D:
        return np.nan
    ratio = (counts[3]/counts[0])**(1/D)
    integ = quad(lambda u:6*u*(1-u)*(1+u*(ratio-1))**(D-4),0,1)[0]
    return 4*empty/8192*sqrt(integ/pi)

with open('trials.tsv') as f:
    rows = list(csv.DictReader(f,delimiter='\t'))
assert len(rows)==256
with open('records.tsv','w') as out:
    print('host logN trial records_only'.replace(' ','\t'),file=out)
    for host in ['1','2']:
        for dose in ['12','16','20','24']:
            ys = []
            for row in rows:
                if row['p']!=host or row['e']!=dose: continue
                y = score(int(row['pairs']),int(row['related']),int(row['total']),
                          [int(row['t'+str(i)]) for i in range(5)],int(row['empty']))
                # Compare with a second implementation only after scoring.
                other = 4*int(row['empty'])*float(row['redshift'])/(8192*sqrt(pi)*float(row['H']))
                assert np.isclose(y,other,rtol=2e-7,equal_nan=True)
                ys.append(y)
                print(host,dose,row['trial'],'%.9g'%y,sep='\t',file=out)
            assert len(ys)==32
            ys = np.array(ys)
            v = ys[np.isfinite(ys)]
            n = len(v)
            m = np.mean(v) if n else np.nan
            d = np.std(v,ddof=1)*t.ppf(.975,n-1)/sqrt(n) if n>1 else np.nan
            hits = np.count_nonzero(abs(ys-1)<.03)
            ci = binomtest(hits,32).proportion_ci()
            print('records',host,dose,'valid',n,'mean %.7f [%.7f,%.7f]'%(m,m-d,m+d),
                  'hits',hits,'of 32 [%.4f,%.4f]'%tuple(ci))

# One-sided Fisher conditional test at 3 sigma. Use the two fixed leading
# response predictions. Reject equal rates for excess weighted excitations.
p,q = .005**2*47.42429774, .005**2*4.59037376
alpha = norm.sf(3)
def rejection_region(n):
    # Exact integer tail counts and conservative 3-sigma threshold.
    ways = [comb(n,i) for i in range(301)]
    reject = np.zeros((151,151),dtype=bool)
    assert 0 < alpha-.00134989803163 < 1e-14
    for total in range(301):
        den = comb(2*n,total)
        num = 0
        for i in range(total,-1,-1):
            num += ways[i]*ways[total-i]
            if num*10**14 > den*134989803163: break
            if max(i,total-i)<=150: reject[i,total-i] = True
    return reject

regions = {n:rejection_region(n) for n in (20766,25000,30000,40000)}
for bg in [0.,.0001,.0005]:
    for n in (20766,25000,30000,40000):
        counts = np.arange(151)
        reject = regions[n]
        px,py = [binom.pmf(counts,n,r+bg) for r in [p,q]]
        loss = sum(binom.sf(150,n,r+bg) for r in [p,q])
        assert loss<1e-12
        print('Fisher n',n,'background %.4g power %.7f'%(bg,px@reject@py))
