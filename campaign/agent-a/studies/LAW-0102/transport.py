"""Independent angular transport. Never forms a Volterra matrix or sinc table."""
from relic import *
from scipy.integrate import cumulative_trapezoid
def audit(row,n=480):
    q,d,c=np.loadtxt('distribution.csv',delimiter=',',skiprows=1).T
    w=(d+c)/sum(d+c)
    a0=T0/2*(entropy(2,3.91)/s0/float(row['D']))**(1/3)
    u=2*q*a0/float(row['mass_GeV'])
    om=float(row['omega'])/h0**2
    def E(a):return np.sqrt((om+rb)/a**3+rr/a**4+1-om-rb-rr)
    x,t,ln,a,X,hub,du,S=history(float(row['r']),float(row['TD']),2048)[1]
    early=np.trapezoid((6.39493e-39*du/a/hub)[:,None]*u/np.hypot(a[:,None],u),x,axis=0)
    A=np.geomspace(a[-1],1e-5,4097)
    cH=299792.458/(100*h0)
    seed=early+np.trapezoid((cH/A/E(A))[:,None]*u/np.hypot(A[:,None],u),np.log(A),axis=0)
    mu,weight=leggauss(64)
    weight=np.outer(w,weight/2)
    A=np.geomspace(1e-5,.01,n+1)
    s=cumulative_trapezoid(1/A**2/E(A),np.log(A),initial=0)
    source=1.5*om*np.log(1000)/n/A/E(A)
    source[0]*=.5
    k=float(row['k_response'])
    v=-1j*k*cH*np.outer(u,mu)
    z=np.exp(-1j*k*np.outer(seed,mu))
    field=np.zeros_like(z)
    cold=1.
    force=0.
    for i,ds in enumerate(np.diff(s)):
        force+=source[i]*cold
        cold+=force*ds
        field+=source[i]*(weight*z.real).sum()
        phase=np.exp(ds*v)
        z=phase*(z+ds*field)
        field*=phase
    ratio=(weight*z.real).sum()/cold
    print(row['case'],'angular/cold, cold',ratio,cold)
    assert abs(ratio-.5)<.001
for row in csv.DictReader(open('cosmos.csv')):
    if row['case'] in ['hot','retune','decay']:audit(row)
