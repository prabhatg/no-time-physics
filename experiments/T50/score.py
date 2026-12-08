from util import *
import numpy as np
from scipy.linalg import expm
from fractions import Fraction
def run(out):
    cfg=casefile(); mech=[r for r in rows(ROOT/'T33_mechanical.csv') if r['axis']=='Z']; wire=rows(ROOT/'G113_wire.csv')[0]
    action=rows(ROOT/'T33_calibration.csv')[0]
    alpha=math.atan2(float(action['Y']),float(action['X']))/float(action['action'])
    rel=float(Fraction(wire['relative_speed'])); raw=[]; obs=[]; tests=[]
    for label,h,sg in cfg['routes']:
        vs=[0.]
        for j in range(h):vs.append((vs[-1]+rel)/(1+vs[-1]*rel))
        for r in mech:
            m=r['material'];psi=np.array([1,1])/np.sqrt(2); dt=cfg['source_dt']
            U=expm(-1j*alpha*dt*np.diag([float(r['E_minus']),float(r['E_plus'])]))
            phase=[]; times=[]
            for i in range(cfg['sample_steps']):
                local=sg*cfg['origin']+i*dt;t=local;x=0.
                for v in vs[1:]:
                    d=1 if v*t>x else -1
                    t=(d*t-x)/(d-v);x=t*v
                receive=t*math.sqrt(1-vs[-1]**2)
                pX=abs((psi[0]+psi[1])/np.sqrt(2))**2
                pY=abs((psi[0]-1j*psi[1])/np.sqrt(2))**2
                # Define positive gap as advancing phase of ground relative to excited.
                c=(2*pX-1)-1j*(2*pY-1)
                raw.append(dict(route=label,material=m,bin=i,emitted=local,received=receive,Xplus=pX,Yplus=pY))
                phase.append(c);times.append(receive);psi=U@psi
            angles=np.unwrap(np.angle(phase))
            measured=float(np.polyfit(np.array(times)-times[0],angles,1)[0])
            local=float(np.polyfit(np.arange(len(angles))*dt,angles,1)[0])
            obs.append(dict(route=label,material=m,rest=local,received=measured))
    f=rows(ROOT/'forecast.csv');tests+=comparisons(f,obs,['route','material'],['rest','received'])
    for name,_,_ in cfg['routes']:
        a,b=[r['received'] for r in obs if r['route']==name]
        tests.append((name+' material frequency ratio',abs(b/a-1.5),'<=',1e-10))
    group=[(r,p) for r,p in zip(obs,f) if r['route']=='three']
    tests.extend([('A-only-rival A match',abs(group[0][0]['received']-float(group[0][1]['A_only_rival'])),'<=',1e-9),('A-only-rival B miss',abs(group[1][0]['received']-float(group[1][1]['A_only_rival'])),'>=',.5),('both slowed at reference',max(abs(r['received']-float(p['both_drift_rival'])) for r,p in group),'<=',1e-9)])
    save(out,'observations.csv',obs);save(out,'analyzers.csv',raw);check(out,tests)
    plot(out,'Two material phase standards through the same relay chain','Angular frequency in radians per receiver tick',[(r['route']+' / '+r['material'],r['received']) for r in obs])
if __name__=='__main__':run(sys.argv[1])
