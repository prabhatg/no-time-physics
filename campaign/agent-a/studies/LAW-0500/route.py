"""Offset-free delay analysis, no graph packages. Printed numbers in links of data.md."""
from math import pi,sqrt,erfc
from random import Random
from statistics import NormalDist
N=NormalDist()
c=299792458
def close(table):
    d=[list(row) for row in table]
    for k in range(len(d)):
        for row in d:
            for j in range(len(d)):row[j]=min(row[j],row[k]+d[k][j])
    assert all(d[i][i]==0 for i in range(len(d)))
    return d
def diff(u,v):return [a-b for a,b in zip(u,v)]
def witness(d,i,j,x):
    o=[min(a,x+b) for a,b in zip(d[i],d[j])]
    assert o[j]-o[i]==x
    assert all(o[v]-o[u]<=t for u,row in enumerate(d) for v,t in enumerate(row))
    return o
def stress():
    rng=Random(874500)
    checks=0
    for n in (3,4,6,9):
        for trial in range(80):
            w=[[rng.randint(1,30) if i!=j else 0 for j in range(n)] for i in range(n)]
            r=[rng.randint(-40,40) for i in range(n)]
            e=[[v+r[j]-r[i] for j,v in enumerate(row)] for i,row in enumerate(w)]
            d,f=close(e),close(w)
            for i in range(n):
                for j in range(n):
                    if i==j:continue
                    assert d[i][j]==f[i][j]+r[j]-r[i]
                    for x in (-d[j][i],d[i][j],(d[i][j]-d[j][i])/2):
                        witness(d,i,j,x);checks+=1
    return checks
if __name__=='__main__':
    print('exact network offset witnesses',stress())
    # Recorded edge lags. A->C is slower than A->B->C.
    e=[[0,5,14],[3,0,-2],[8,9,0]]
    d=close(e)
    print('closed costs',d)
    i,j=0,2
    for dt in [0,4]:
        print('AC local tag difference',dt,'allowed actual differences',dt-d[i][j],dt+d[j][i])
        for x in (-d[j][i],d[i][j]):
            print('attaining offsets',witness(d,i,j,x))
    # Lee et al. delta difference between baseline and 10m extension.
    obs,sd=19.,26.
    added=48300.
    print('fiber fractional leakage %.9g sd %.8g 95%% interval [%.7g, %.7g]'%(obs/added,sd/added,(obs-1.96*sd)/added,(obs+1.96*sd)/added))
    print('zero leakage z %.7g one percent positive response z %.7g'%(obs/sd,(obs-.01*added)/sd))
    print('independent reference drift ps over 3s %.8g over 90s %.8g'%(5.1654e-11*3e12,5.1654e-11*90e12))
    # Silvestri et al. one and two photon phase in mrad
    obs1,e1,obs2,e2=2.8,.1,5.5,.4
    se=sqrt(4*e1**2+e2**2)
    print('Sagnac phase ratio %.8g z vs double %.8g, unknown covariance absolute z range %.7g %.7g'%(obs2/obs1,(obs2-2*obs1)/se,abs(obs2-2*obs1)/(2*e1+e2),abs(obs2-2*obs1)/abs(2*e1-e2)))
    laser=1545.76e-9
    factor=laser*1e15/(2*pi*c)
    print('directional time difference attoseconds',*['%.8f'%(factor*u) for u in (obs1,e1,obs2/2,e2/2)])
    print('geometric expectation as %.8g'%(4*715*7.3e-5*1e18/c**2))
    # Neumann et al. MESSENGER range, converted to integer cm for subtraction
    dist,ref,solar=2396467543390,2396467490635,48660
    print('spacecraft m excess, after solar correction, after/c (ns)',(dist-ref)/100,(dist-ref-solar)/100,'%.7f'%((dist-ref-solar)*1e7/c))
    print('spacecraft relative residual %.8g'%((dist-ref-solar)/dist))
    # Planning only. Conservatively use 2 comparisons within the family.
    threshold=N.inv_cdf(1-.05/3/2/2)
    for name,sd,delta in [('fiber_ps',26.,100.),('doubling_mrad',se,obs1)]:
        print(name,'critical z %.7g 90%% shift %.7g power %.7g'%(threshold,(threshold+N.inv_cdf(.9))*sd,N.cdf(delta/sd-threshold)+N.cdf(-delta/sd-threshold)))
