"""Conditional recast. Catalog table 2. Vasileiou et al. Tables IV (ML,99.5%) and V (average,95%)."""
from math import sin,cos,pi,sqrt,asin,acos,radians,degrees
from itertools import combinations
from scipy.optimize import brentq
hbar=6.582119569e-25 # GeV s
src=[('080916C',119.85,-56.64,.33,.28),('090510',333.55,-26.583,6.4,4.0),
     ('090902B',264.94,27.324,.49,.58),('090926A',353.4,-66.32,.47,.78)]
def limit(E):return sqrt(3)*hbar/(E*1e10)
for E in (4,13,6.4):
    L=limit(E)
    print('090510 scale 1e10 GeV',E,'sqrt(A)*period %.8e axis %.8e'%(L,L/sqrt(2)))
def sep(p,q):
    a,b=map(radians,p[1:3]);c,d=map(radians,q[1:3])
    return acos(cos(a-c)*cos(b)*cos(d)+sin(b)*sin(d))
def uniform(p,q,col,fuzz):
    beta=sep(p,q)
    delta=min(abs(beta-acos(x)) for x in [1,1/3,-1/3,-1])-radians(2*fuzz)
    assert delta>0
    u,v=[limit(z[col])*1e34 for z in (p,q)]
    def f(t):return 2*asin(min(1,u/(2*t)))+2*asin(min(1,v/(2*t)))-delta
    root=brentq(f,1e-5,1e5,xtol=1e-13)
    return degrees(beta),degrees(delta),root*1e-34
for col in (3,4):
    for fuzz in (0,.2):
        bounds=[]
        for p,q in combinations(src,2):
            a,d,r=uniform(p,q,col,fuzz)
            print('col',col,'fuzz',fuzz,p[0],q[0],'sep %.5f residual %.5f bound %.8e'%(a,d,r))
            bounds.append((r,p[0],q[0]))
        r,p,q=min(bounds)
        print('best col',col,'fuzz',fuzz,p,q,'period %.8e hop %.8e'%(r,r*3*299792458))
# Test the velocity expansion away from the cusp using high-accuracy trigonometry.
for n in [(1,0,0),(1/sqrt(2),1/sqrt(2),0),(1/sqrt(3),)*3]:
    A=3*sum(x**4 for x in n)-1
    k=.01
    w=asin(sqrt(sum(sin(k*x/sqrt(3))**2 for x in n)/3))
    speed=sum(x*sin(2*k*x/sqrt(3)) for x in n)/(sqrt(3)*sin(2*w))
    if abs(A)<1e-10:A=0
    assert abs(1-speed-A*w*w/2)<2e-10
    print('A %.5f radial v/c %.12f'%(A,speed))
