from flint import arb as A, ctx
from fractions import Fraction as F
import z3 as z
ctx.prec=180
pi=A.pi()
V=A('0.0763304661814','3.51e-14')
C0=1/(8*pi*V)
C2=1/(8*V)
Z=A(15)/4
assert (2*C2/pi).overlaps(2*C0)
lam0=A.const_catalan()*16*Z/(pi**3*A(4).zeta())
def out(label,*v):
    print(label,*[a.str(12) if isinstance(a,A) else a for a in v])
# p=f/B at a typical event; ordinary density of r=f*r^4/(h*H)
B=A(2)/7+A(1)/9
H=A(2)/13+A(1)/5
lam=lam0*B/H
second=lam0**2*(2+A(1)/13)/H
out('site normalizer, ordinary normalizer, mean density, long-distance relative covariance',B,H,lam,second/lam**2-1)
out('one hop saturated C, weight',C0*196/135,135/(2*pi*C0*196))
# A ≤ 1/2. r* = sqrt(Aac/2), jacobian=ac/(4r*).
power=A(3)/4
K=2*C0/(4*Z*B)*(A(3)/2)*((A(2)**(3+power)-1)/(3+power))**2/2**power
Kmean=pi**2*K/(1+power)
Kdiag=1/(16*pi**2*K*(1-power))
out('joint density constant, mean count, diagonal cost',K,Kmean,Kdiag)
assert K>0 and Kmean<2**(1+power)/((2+2*power)*B)*10531
# all m,l; on the hard height band E[middle height^-2] = (3/2)/Z
C=96*pi*C0*A(2).zeta()**2*(A(3)/2/Z)*(A(7)/3)**2
out('all-turn cap C, product floor 16,64,256 bins',C,*[n*n/(512*C) for n in (16,64,256)])
for j in [1,4,8,16,32,64]:
    s=A(2)**(-j)
    n=Kmean*s**(1+power)
    cap=(2*s)**(1+power)/((2+2*power)*B)
    diag=Kdiag*s**(1-power)
    out('j s mean P_floor P_cap P_floor/s² diagonal cost',j,s,n,n/10531,cap,n/(10531*s*s),diag)
# Exact overlap accounting for independent thinning. A first or final
# selected lift has at most 81 partners, pre-thin paths <=10368/r².
r,M,D=z.Reals('r M D')
def reject(name,*conds):
    t=z.Solver()
    t.add(*conds)
    ans=t.check()
    print(name,ans)
    assert ans==z.unsat
reject('conditional second cost',r>0,r<=1,M>=0,M*r*r<=10368,D>=0,D<=162,
       1+D*r+M*r*r>10531)
# Fixed bin [s/2,s], c = 1/8. 7/3 obstruction from sum over supports.
x,a,p=z.Reals('x a p')
reject('cap low thinning',x>=z.Q(1,2),a>=0,a<=1,p<=x*a**6,p>2*x*a**4)
reject('cap high thinning',x>=z.Q(1,2),a>=1,p<=1,p>2*x*a**4)
# Interior massless convolution at two and three steps.
# Sheet marginal δ_+/(2π) = u du, with 0<u<T/2.
# J two-step net factor −G(σ), positive G(1) by alternating bound.
M3=A('.045556987482','2.22e-13')
M4=A('.0361154272764','4.62e-14')
M5=A('.0300612219676','5.08e-14')
M6=A('.0257629621544','8.8e-15')
lo=M3-M4/8+M5/192-M6/9216
hi=lo+M6/(4**4*24*120)
assert lo>0
out('G(1) lower, upper, magnitude of smooth J at sigma=1',lo,hi,lo.union(hi)/(8*pi))
out('unit endpoint omitted three-step coefficient M4/(64 pi)',M4/(64*pi))
# Balanced two-input product: independent marks vs common phase rival
# Old independent law h uniform input in inverse coordinate.
s=A(16).log()/15
m=A(2)/5
flip=(1-m*m/s)/2
assert (s*s*flip).overlaps(s*(s-m*m)/2)
out('dark, phase flip, separate and common transmission products',s*s*flip,flip,s*s,A(1)/16)
# color moment of diag(e^{i pi u},e^{-i pi u},1), u uniform [-1,1]
lw={0:1}
for _ in range(4):
    lw={j:sum(lw.get(j-k,0) for k in (-1,0,1)) for j in range(-4,5)}
assert lw[0]==19
print('diagonal trace fourth moment',F(lw[0],81))
u,v,w=z.Reals('u v w')
reject('two output charge balance', (u*u+v*v+2*u*v*w)+(u*u+v*v-2*u*v*w)!=2*(u*u+v*v))
# Probe uniformly perturbed by at most e on the entire diamond.
base=M3/(8*pi)
three=M4/(64*pi)
tail=M5/(1536*pi)*48/47
signal=three*4/pi**2
e=A(1)/100
total=base+three+tail
out('first-site amplitude center, tail cap, compressed maximum and full minimum at e=.01',
     signal,tail,e*total,signal-tail-e*total)
out('normalized compressed cap and full floor',e*total/(lo/(8*pi)),(signal-tail-e*total)/(hi/(8*pi)))
assert signal-tail>2*e*total
# First-site coupling vs a change of coordinate phase.
assert e*total/(lo/(8*pi))<A('0.013') and (signal-tail-e*total)/(hi/(8*pi))>A('0.028')
reject('finite fringe separation',u<=z.Q(13,1000),v>=z.Q(28,1000),u>=v)
# Transfer to shared-scale mixtures.
c0=C0*196/135
ce=c0*(A(2)/5+A(1)/11)/B
out('selected mixture c, c/sqrt(lambda), bias of unit amplitude',ce,ce/lam.sqrt(),ce/c0)
out('weighted selected pair statistic / Nmean^1.5, single massless channel',(pi/6).sqrt()/(2*pi*lam.sqrt()))
T=[A(1)/8,A(1)/4,A(1)/4,A('.36'),A('.2375'),A('.1275')]
def panel(rate):
    C,A0,U0,U1,u,v=[(t*r).sqrt() for t,r in zip(T,rate)]
    k=(U0+U1)/2
    delta=(u*u-v*v)/(4*k)
    arm=(k*k+delta*delta-(u*u+v*v)/2).sqrt()
    return C/A0,arm/k
good=panel([A(1)]*6)
bad=panel([A(2)**(-3),A(1),A(1),A(1),A(2)**(-3),A(2)**(-3)])
out('fixed or ensemble calibrated, scale mismatch r=.5 vs 1',*good,*bad)
assert good[0].overlaps(1/A(2).sqrt()) and good[1].overlaps(A(7)/11)
assert bad[0]<good[0]*A('.95') and bad[1]>good[1]*A('1.05')
