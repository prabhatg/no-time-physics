from model import *
from trials import rows
c=A(5)/4;s=A(3)/4
def pair(e,p):return c*e-s*p,c*p-s*e
def invariant(e,p,t,x):
    E,P=pair(e,p)
    a,b=pair(t,x)
    assert (E*a-P*b-(e*t-p*x)).contains(0)
def meter(x):return int((x.mid()*10**8+A(".5")).floor().unique_fmpz())
print('boost: right-moving packet energy factor and duration factor',float(c-s),float(c+s))
for v in [A(0),1/A(2).sqrt()]:
    for t in [A('.96'),T]:
        u=t*(1-v)-1
        a,b=pair(t,t*v)
        f,g=pair(u,A(-1))
        assert (a-b-f+g).contains(0)
        assert ((a*a-b*b).sqrt()-t*(1-v*v).sqrt()).contains(0)
        assert (a-f)>0 and (1-v)*t>A('.1')
        print('v tcross uStart tCrossPrime',*[meter(k) for k in [v,t,u,a]])
for tag,G in cases:
    m=A(tag)/100
    for P in [A(0),m,A(5)]:
        for delta in [-A('.02'),A(0),A('.02')]:
            E=(m*m+delta+P**2).sqrt()
            invariant(E,P,A(0),L)
            for t in [A('.96'),T]:
                invariant(E,P,t,A(0))
                invariant(E,P,t,t*P/E)
    E,P=pair((m*m+25).sqrt(),A(5))
    print('tag mixed naive length/true ticks',tag,meter(P*c/5))
    assert P*c/5<A('.9')
# Additional missing packets only on the designated branch. Its readout is erased.
Q=[q for q in rows('detectors.csv') if q['window']==1]
for case in ('both','noClock','noPhase','none'):
    a=sum(q['time']==1 and case in ('both','noPhase') for q in Q)
    b=sum(q['arm']==1 and case in ('both','noClock') for q in Q)
    print(case,len(Q),a,b)
# Matched rivals even when packets arrive
for t in (A('.96'),T):
    dt=t*(1-1/A(2).sqrt())
    assert (dt-dt*3/4-dt/4).contains(0)
    # shorter launch, added excess delay
    assert dt*3/4>A('.1') and 11*3<9*4
assert ((5*(L/2)+5*L/2).cos()-(5*L).cos()).contains(0)
print('identical arrivals for 3/4 launch interval and additional delay; phase offset hides half arm')
