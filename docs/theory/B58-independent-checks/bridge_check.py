"""Independent G231 grant-to-fringe audit using original launch weights and local detector survival."""
import argparse
import cmath
import math
from collections import defaultdict
from pathlib import Path
from gravity import read
from predict import write

def main():
    p=argparse.ArgumentParser();p.add_argument('grants',type=Path);p.add_argument('bridge',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    seeds=defaultdict(list)
    for r in read(a.grants):seeds[r['world'],r['route'],r['seed']].append(r)
    rows=defaultdict(lambda:[0,0.,0.,0j])
    for (world,route,seed),records in seeds.items():
        p0,p1=1.,0.;armed=False;clock=phase=0.;n=0
        for r in sorted(records,key=lambda r:int(r['grant'])):
            t=float(r['clock'])+12;dn=int(r['packet'])
            # Difference of the two total central mass decrements in geometric units.
            def dm(q):
                e=q*.00572
                return e*math.sqrt(1-2*.145/12)+e*e/24
            dg=.5*(dm(n+dn)-dm(n))/24**2;n+=dn
            def z(T):
                return dg*max(0.,T-t)**2/2
            clock+=dg*max(0.,64-t)/32
            phase+=256*(z(64)-2*z(32))
            fire=p1/6 if armed else 0.
            if armed:p0,p1=(4*p0+5*p1)/6,p0/3
            armed|=(r['who']=='0')
            w=float(r['weight'])*(fire+(p0+p1 if r['grant']=='8' else 0))
            acc=rows[world,route];acc[0]+=w;acc[1]+=w*clock;acc[2]+=w*phase;acc[3]+=w*cmath.exp(1j*phase)
    obs={(r['world'],r['route']):r for r in read(a.bridge/'observations.csv')}
    out=[]
    for key,(mass,clock,phase,z) in sorted(rows.items()):
        r=obs[key];err=max(abs(clock-float(r['normalized_clock'])),abs(phase-float(r['phase'])),
                            abs(z-complex(float(r['real']),float(r['imag']))))
        assert abs(mass-1)<2e-10 and err<2e-10
        out.append(dict(world=key[0],route=key[1],total_mass=mass,normalized_clock=clock,
                        mean_phase=phase,fringe_real=z.real,fringe_imag=z.imag,visibility=abs(z),
                        phase_of_mixture=cmath.phase(z),mean_phasor_error=abs(z-cmath.exp(1j*phase)),held_discrepancy=err))
    write(a.output,out)
if __name__=='__main__':main()
