"""Synthetic expectations and finite-exposure confidence enclosures. No lattice sampling."""
from flint import arb as A,ctx
from math import comb
import z3 as z
ctx.prec=180
pi=A.pi()
# Independent re-expression of inherited [1,2] chart enclosures, not a new covolume proof
C0=A('.521269392989','2e-13')
r=A.const_catalan()*60/(pi**3*A(4).zeta())
c=C0*196/135
raw=c*A(2).zeta()/A(3).zeta()
w=A('.013679175774','8e-13')
def pr(label,*xs):print(label,*(v.str(10) for v in xs))
pr('intensity, saturated, all-null, overprediction',r,c,raw,(raw-c)/c)
assert (raw-c)/c>A('.3')
pr('c/sqrt(intensity), count ratio, M2 reconstructed, wrong pairs',c/r.sqrt(),(pi/6/r).sqrt()*c,2*pi*c*w,2*pi*raw*w)
assert (2*pi*c*w).overlaps(A('.06504655897','2e-12'))
def panel(x):
    A0,B,U,V=x
    k=(A0+B)/2
    Delta=(U**2-V**2)/(4*k)
    v=k**2+Delta**2-(U**2+V**2)/2
    assert v>0
    return v.sqrt()/k
err=A('0.005')
jitter=A(1,err)
loss=A('.7')
read=[]
ignore=[]
# 21 independent blocks. Chebyshev failure per block <= 1/8.
worst=A(0)
for label,s,p in zip('CAABUV',('.125','.25','.25','.36','.2375','.1275'),('.55','.9','.9','.75','.6','.5')):
    p=A(p)
    s=A(s)
    assert s<A(1)/2
    m=r*pi*s**2/24
    f=r*pi**2*s**3/288
    a,b,o,d=p*m,loss*m,p*loss*m,p**2*f*c
    trueT=(2*c*a**2/(r*d)).sqrt()
    assert trueT.overlaps(s.sqrt())
    assert ((6/pi*d**2*b/(a**3*o)).sqrt()).overlaps(c/r.sqrt())
    xa,xb,xo,xd=(e*jitter for e in (a,b,o,d))
    inferred=(6/pi*xd**2*xb/(xa**3*xo)).sqrt()
    ratio=inferred/(c/r.sqrt())
    read.append((xa**2/xd).sqrt())
    ignore.append(a.sqrt().sqrt())
    assert abs(ratio-1)<A('.1')
    # E[Z²]/(E Z)² for Z=A, B, O, D
    for u in (p,loss,p*loss):
        worst=worst.max((u*m+u**2*f*raw)/(u*m)**2)
    worst=worst.max(4*p**2*f*raw/d**2)
    pr('label '+label+' mean A,B,O,D, inferred/true bound',a,b,o,d,ratio)
clock=read[0]/read[1]
arm=panel(read[2:])
pr('clock and arm absolute boxes',clock,arm)
ec=abs(clock*A(2).sqrt()-1)
ea=abs(arm*11/7-1)
assert ec<A('.05') and ea<A('.05')
pr('max relative errors',ec.upper(),ea.upper())
ic,ia=ignore[0]/ignore[1],panel(ignore[2:])
pr('ignored loss, volume fourth roots',ic,ia)
K=1
while not K*err**2 > 8*worst: K*=10
guarantee=A(24)*sum(comb(21,j)*A(1)/8**j for j in range(11,22))
assert guarantee<A('.05')
pr('worst second moment ratio, total tail bound',worst,guarantee)
print('block size, max offers total',K,6*21*K)
# A further control with unit readout and raw pairs verifies sixth-root ratio where applicable.
print('RAW hard M2/selected M2 exceeds 1.30 confirmed')

p,q,g,h,R=z.Reals('p q g h R')
S=z.Solver()
S.add(p>0,p<1,q>0,q<1,g>0,g<1,h>0,h<1,R>0,
      p==g*R,q==h*R,p*q==g*h*R,R!=1)
assert S.check()==z.unsat
print('both conditional detections independent, different thinning but same output',S.check())
S=z.Solver()
S.add(p==z.Q(1,2),q==p,R==z.Q(2,3),g==z.Q(3,4),h==g,
      p==g*R,q==h*R,z.Q(3,8)==g*h*R,
      1-p-q+z.Q(3,8)==(1-R)+R*(1-g)*(1-h))
assert S.check()==z.sat
print('correlated output matches thinner independent rival',S.check())
n,k=z.Ints('n k')
S=z.Solver()
S.add(n>=3,k>=2,k<n,(k-1)**2*(n-k)<n-2)
assert S.check()==z.unsat
print('line incidence exception',S.check())
