"""Material probes: predictive formulas use calibration; evaluator solves physical equations."""
from functools import lru_cache
import math
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
from io45 import load
from population import pairs,triples

def inferred_length(s,c,world,enriched):
    base=c['unit_bond'];alpha=c['hot_bond']-base;beta=c['hot_pair']-2*(base+alpha)
    gamma=c['hot_triple'][world]-3*(base+alpha)-2*beta if enriched else 0.
    return len(s)*base+sum(s)*alpha+pairs(s)*beta+triples(s)*gamma

def material_formula(s,c,world,enriched,force):
    compliance=sum(c['unit_load_elongation'][x] for x in s)
    return inferred_length(s,c,world,enriched)+force*compliance

@lru_cache(None)
def apparatus_rod(s,world,force):
    dev=load('device.json');n=len(s)
    K=np.diag([dev['hot_stiffness'] if x else dev['cold_stiffness'] for x in s])
    D=np.eye(n)-np.eye(n,k=-1)
    rest=[]
    for i,h in enumerate(s):
        a=s[i-1] if i else 0;b=s[i+1] if i+1<n else 0
        rest.append(1+dev['hot_extension']*h+dev['pair_extension']*h*b+dev['triple_extension'][world]*a*h*b)
    f=D.T@K@np.array(rest);f[-1]+=force
    x=np.linalg.solve(D.T@K@D,f)
    assert max(abs(D.T@(K@(D@x-rest))-np.eye(n)[-1]*force))<1e-12
    return float(x[-1])

def predicted_clocks(s,c):
    k=np.array([1/c['unit_load_elongation'][i] for i in s])/c['bead_mass']
    main=k+np.r_[k[1:],0];off=-k[1:]
    w=math.sqrt(eigh_tridiagonal(main,off,select='i',select_range=(0,0),eigvals_only=True)[0])
    j=len(s)//2-1;g=c['local_spin_gap'][str(s[j])+str(s[j+1])]
    return w,g,np.exp(1j*g*math.pi/(2*w))
@lru_cache(None)
def apparatus_clocks(s):
    # Solving the Newton equations through an actual end-bead zero-crossing avoids
    # identifying a synthetic readout deadline with the period used by the forecast.
    dev=load('device.json');n=len(s);D=np.eye(n)-np.eye(n,k=-1)
    k=np.array([dev['hot_stiffness'] if h else dev['cold_stiffness'] for h in s])
    H=D.T@np.diag(k)@D/dev['mass']
    values,modes=np.linalg.eigh(H);mode=modes[:,0].copy()*np.sign(modes[-1,0])
    j=n//2-1;gap=dev['spin_gap'][str(s[j])+str(s[j+1])]
    # Spin amplitudes for H_spin=(gap/2)X, initialized |0>. Integrate
    # u=real(a0) and v=imag(a1) jointly with the bead displacements.
    def rhs(t,y):
        return np.r_[y[n:2*n],-H@y[:n],gap*y[-1]/2,-gap*y[-2]/2]
    def contact(t,y):return y[n-1]
    contact.terminal=True;contact.direction=-1
    ini=np.r_[mode,np.zeros(n),1.,0.]
    res=solve_ivp(rhs,(0.,150.),ini,events=contact,method='DOP853',atol=2e-12,rtol=2e-12,max_step=.5)
    assert len(res.t_events[0])==1
    when=res.t_events[0][0];a,b=res.y_events[0][0][-2:]
    z=(a*a-b*b)-1j*(2*a*b)
    # Isolated doublet spectroscopy independently measures the gap.
    energy=np.linalg.eigvalsh([[0.,gap/2],[gap/2,0.]])
    return math.pi/(2*when),float(np.diff(energy)[0]),z

def echo_formula(s,c):
    mass=c['bead_mass'];flex=c['unit_load_elongation']
    lag=[math.sqrt(mass*flex[h]) for h in s]
    Z=[math.sqrt(mass/flex[h]) for h in s]
    amp=math.prod(4*a*b/(a+b)**2 for a,b in zip(Z,Z[1:]))
    return 2*sum(lag),amp

@lru_cache(None)
def apparatus_echo(s):
    # Energy-normalized bidirectional waves propagate across each segment.
    # Absorbing launch port. Compare opposite terminal reflection signs.
    from collections import defaultdict
    Z=[1. if h==0 else .5 for h in s];d=[1+h for h in s]
    def fire(sign):
        flight=defaultdict(lambda: defaultdict(float))
        flight[d[0]][(0,1)]=1.;returned=np.zeros(4*len(s)+3)
        for tick in range(1,len(returned)):
            for (j,way),a in list(flight[tick].items()):
                if way==-1 and j==0:returned[tick]+=a;continue
                if way==1 and j==len(s)-1:
                    flight[tick+d[j]][(j,-1)]+=sign*a;continue
                k=j+way;refl=(Z[k]-Z[j])/(Z[k]+Z[j])
                trans=2*math.sqrt(Z[k]*Z[j])/(Z[k]+Z[j])
                flight[tick+d[j]][(j,-way)]+=refl*a
                flight[tick+d[k]][(k,way)]+=trans*a
        return returned
    echo=(fire(1)-fire(-1))/2
    hit=np.flatnonzero(abs(echo)>1e-10)[0]
    return float(hit),float(echo[hit])
