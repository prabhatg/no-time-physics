"""Gate checks. Analytic models and deterministic arithmetic, no fitted data."""
from math import cos, pi, sin, atan, sqrt

# Three disjoint terminal positions and two straight equal-length lines.
def span(angle):
    a=(1.,0.)
    c=(cos(angle),sin(angle))
    return sqrt(sum((x-y)**2 for x,y in zip(a,c)))
assert abs(span(pi/3)-1)<1e-14 and span(pi)==2
print("same route length 2 direct spans",span(pi/3),span(pi))

# Stationary equal feature size, binary tree layers with three children at the root.
for ratio in (1,10,100):
    def N(h):return 3*2**h-2
    def bound(h):return (1+2*h*ratio)**3
    h=next(n for n in range(1,100) if N(n)>bound(n))
    assert all(N(n)<=bound(n) for n in range(h))
    print("c_tau_over_delta depth nodes cap",ratio,h,N(h),bound(h))

# Two discrete hypotheses for an isolated one-packet trigger in a known sine mode.
def overlap(x):
    if x>=1:return 0.
    return (1-x)*cos(pi*x)+sin(pi*x)/pi
for x in (1,.5,.1,.01):
    u=overlap(x)
    err=(1-sqrt(1-u*u))/2
    print("delay_over_width overlap min_error","%.9g %.9g %.9g"%(x,u,err))
    if x==.1:
        # Midpoint quadrature checks the normalized amplitude inner product.
        k=10000
        v=sum(2*sin(pi*(j+.5)/k)*sin(pi*((j+.5)/k-x)) for j in range(k//10,k))/k
        assert abs(u-v)<1e-8

# Small-signal lossless loop with line time tau/2 and two reactive sections.
# At a carrier, the envelope group delay is tau in both cases.
for rates in ((8,8),(6,12)):
    assert abs(.5+sum(2/b for b in rates)-1)<1e-14
    phase=lambda x:.5*x+sum(2*atan(x/b) for b in rates)
    lo,hi=0.,4*pi
    for _ in range(75):
        m=(lo+hi)/2
        if phase(m)<2*pi: lo=m
        else:hi=m
    assert abs(phase(m)-2*pi)<1e-13
    print("pole_rates",*rates,"next_spacing_over_nondispersive","%.10f"%(m/(2*pi)))
