"""Two-level transfer forecast and radial energy-integral predictions."""
import csv
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

def link(c,z):
    # Compute tag probability from the registered two-state sector; no previous instrument data are read here.
    h=z['reference_gap']*z['reference_gate']/z['reference_phase']
    k=2*z['electric_spacing'];j=z['vacuum_hop_splitting']/2
    psi=np.array([1.,0.],complex)
    for t,sign,bias,phase,chart in c['gates']:
        assert chart==0
        d=(k*(c['m']+.5)+bias)/2
        off=-j*sign*np.exp(1j*phase)
        op=np.array([[-d,off.conjugate()],[off,d]])
        freq=math.hypot(abs(off),d)
        u=np.eye(2)*math.cos(freq*t/h)-1j*(math.sin(freq*t/h)/freq if freq else t/h)*op
        psi=u@psi
    p=float(abs(psi[1])**2)
    return p, k*(c['m']+.5)*c['ratio'],k*(c['m']+.5)

def solve(m,r,v,gate,D):
    gamma=math.sqrt(1+v*v)
    e=gamma-m/(2*r)
    M=m*e
    def functions(q):
        g=e+m/(2*q);u=math.sqrt(g*g-1);f=1-2*M/q
        return (g/u,1/u,math.sqrt(f+u*u)/(f*u))
    def integral(a,k):
        return quad(lambda q:functions(q)[k],a,r,epsabs=1e-12,epsrel=1e-12)[0]
    stop=brentq(lambda q:integral(q,0)-gate,r-gate,r,xtol=1e-14)
    tau=integral(stop,1)
    flight=(r-stop)+2*M*math.log((r-2*M)/(stop-2*M))
    receiver=math.sqrt(1-2*M/D)*(integral(stop,2)+flight)
    return dict(mass=M,shell_clock=tau,receiver_clock=receiver,circumference=2*math.pi*stop)

def make():
    design=json.loads(Path('cases.json').read_text());defaults=design['common']
    source={c['label']:c for c in json.loads(Path('upstream/G507/cases.json').read_text())}
    z=json.loads(Path('upstream/G507/calibration.json').read_text())
    rows=[]
    for case in design['cases']:
        c={**defaults,**case}
        src=source[c['source']]
        p,E,Eref=link(src,z)
        gain=c['added_rest_mass_standard']/c['calorimeter_standard']*c.get('duty',1.)
        m0,r,v,t,D=(c[k] for k in ['base_rest_mass','radius','inward_proper_speed','interior_clock_gate','detector_radius'])
        def read(m):return solve(m,r,v,t,D)
        x0,x1=read(m0),read(m0+gain*E)
        avg=read(m0+p*gain*E)
        ref=read(m0+gain*Eref)
        status='exhausted' if not src['free_slots'] else ('missed' if src['return_budget']<src['required_gate'] else 'returned')
        for sensor in x0:
            rows.append(dict(case=case['label'],source=c['source'],expected_status=status,sensor=sensor,tag_probability=p,right_calorimeter=E,left_calorimeter=0.,left=x0[sensor],right=x1[sensor],candidate=(1-p)*x0[sensor]+p*x1[sensor],mean_rival=avg[sensor],reference_scale_rival=(1-p)*x0[sensor]+p*ref[sensor]))
    return rows
if __name__=='__main__':
    import sys
    rows=make();w=csv.DictWriter(sys.stdout,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
