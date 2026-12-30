"""Exact schedule census. Independent enumeration of the phase differences, no simulated time variable."""
import cmath as cm
from math import sin,cos,pi,tan,atan,exp,log,sqrt
from itertools import product
marks=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]
E=(1,-1,0); C=(1,1,-1)
def power(z,u):
    return cm.exp(1j*sum(p*q for p,q in zip(z,u)))
def exponent(rates,steps,u):
    return sum(r*(power(s,u)-1) for r,s in zip(rates,steps))
def census(n):
    out=[]
    for d,e,f,g in product(range(n+1),repeat=4):
        a,b,c=n-d-e-g,n-d-f-g,2*n-e-f-g
        if min(a,b,c)>=0: out.append((a,b,c,d,e,f,g))
    return out
for n in (1,2,4,8,16):
    grid=census(n)
    for angle in (.1,.4,pi/2):
        steps=[[angle*v for v in m] for m in marks]
        count=0
        for p in grid:
            z=[exponent(p,steps,u) for u in (E,C)]
            target=2*n*(1-cos(angle))
            gap=-sum(v.real for v in z)-target
            assert gap>=-1e-10
            if abs(gap)<1e-10: count+=1
            assert abs(gap-2*(p[0]+p[1])*(1-cos(angle))-p[3]*(1-cos(2*angle)))<1e-10
            for stops in (1,8):
                T=.5
                vis=abs((1-z[0]*T/stops)*(1-z[1]*T/stops))**(-stops)
                assert vis<=1/(1+T*target)+1e-10
        assert count==n+1
    print('resolution, schedules, sharp per angle',n,len(grid),count)
# New rival. Preserve one-body phase gains exactly, protect both neutral coherences.
for theta in (.01,.1,.5,pi/2):
    phi=theta/2
    rates=[1+cos(phi),1-cos(phi)]
    steps=[(phi,phi,theta),(phi+pi,phi+pi,theta)]
    for i,u in enumerate(marks[:3]):
        assert abs(exponent(rates,steps,u)-[1,1,2][i]*(cm.exp(1j*theta)-1))<1e-12
    assert all(abs(exponent(rates,steps,u))<1e-12 for u in (E,C))
print('varying angle escape: 4 angles, all 5 harmonics pass')
# Interpretive control. An ordinary timed clock samples a balanced four-step history at a block boundary.
hist=[(1,0,0),(0,1,0),(0,0,1),(0,0,1)]
for seq in (hist,hist[::-1]):
    for u in E,C:
        v=1
        for s in seq: v*=power([pi/2*k for k in s],u)
        assert abs(v-1)<1e-12
print('balanced externally stopped histories protect both')
# Fixed-angle harmonic cross prediction at equal gaps, compared with calibrated Gaussian noise.
for alpha in (.005,.05,.5,1.):
    theta=2*atan(alpha)
    for f in (0,.2,.8,1):
        rates=[(1-f)/sin(theta)]*2+[f/sin(theta)]
        steps=[(theta,0),(0,theta),(theta,theta)]
        plus=exponent(rates,steps,(1,1))
        minus=exponent(rates,steps,(1,-1))
        assert abs((2-plus.imag)-alpha*(minus.real-plus.real))<1e-12
print('sum frequency residual = alpha times damping difference, 16 checks')
# Prospective primary triangle test. Scores in [-1,1], 0 for nonreads.
n=100000; b=.005
eps=sqrt(2*log(2/.01)/n)
l=.95-b-eps
print('prospective error, lower if mean=.95, product and alpha upper at omega*T=100',eps,l,l*l,(1/l**2-1)/200)
print('power lower against true mean >=.95, bounded bias both ways, reject alpha>=.001',
      1-2*exp(-n*(.95-2*b-eps-1/sqrt(1.2))**2/2))
# A common random clock that fits EVERY harmonic in a finite ladder.
# Weights computed in two ways: Dirichlet square and discrete inverse Fourier transform.
for n in [1,2,3,4,5,7,8,11,16,31,64]:
    for theta in [.02,.1,.6,pi/2]:
        z=cm.exp(1j*theta)
        q=[cm.exp(1j*(theta+2*pi*j)/n) for j in range(n)]
        weights=[abs(sum(x**l for l in range(n))/n)**2 for x in q]
        assert abs(sum(weights)-1)<1e-12 and min(weights)>=0
        for x,p in zip(q,weights):
            inv=sum((1+k*(z-1)/n)*x**(-k) for k in range(n))/n
            assert abs(inv-p)<1e-11
        for k in range(n+1):
            gain=n*sum(p*(x**k-1) for x,p in zip(q,weights))/sin(theta)
            assert abs(gain-k*(1j-tan(theta/2)))<1e-9
        if theta==.1:
            mismatch=abs(n*sum(p*(x**(n+1)-1) for x,p in zip(q,weights))-(n+1)*(z-1))
            assert abs(mismatch-abs(z-1)**2)<1e-11
            assert abs(sum(p*(x**n-z) for x,p in zip(q,weights)))<1e-11
print('44 finite ladder clock constructions through N=64; all marginals and next-gap discrepancy verified')
# A mixture of the minimal n and n+1 constructions: endpoint gains stay fixed.
for n in (1,2,3,10,64):
    for i in range(101):
        q=n+i/100
        lower=2*max(0,n-sqrt(n*(q-n)*(q-1)))/q
        assert lower<=2*(1-i/100)+1e-12
print('505 intermediate cap checks; n=2 q=2.5 residual / (alpha*omega) >= %.10f'%(2*(2-sqrt(1.5))/2.5))
