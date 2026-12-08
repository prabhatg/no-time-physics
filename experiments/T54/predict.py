from base import *
import cmath
import numpy as np
def run(out):
    par=config();bench=read('T52_A_bench.csv')[0];cs=math.sqrt(float(bench['remaining']));sn=math.copysign(math.sqrt(float(bench['emitted'])),-float(bench['relative_y']))
    event=next(r for r in read('T52_emissions.csv') if r['branch']=='AB_11');e=float(event['emission_energy']);k=float(event['source_kinetic']);rows=[]
    for r in par['returns']:
        for j,phase in enumerate(par['phases']):
            for state in par['states']:
                if state=='coherent':
                    g=r*cmath.exp(1j*phase); matrix=np.array([[cs,-1j*sn],[-1j*g*sn,g*cs]])
                else:matrix=np.array([[cs**2,sn**2],[r*r*sn**2,r*r*cs**2]])
                def at(n):
                    v=np.linalg.matrix_power(matrix,n)@np.array([1,0])
                    return abs(v)**2 if state=='coherent' else v
                for n in par['contacts']:
                    src,mem=at(n);old=sum(at(n-1));esc=1-src-mem
                    p=(1-r*r)*sn*sn;fresh=1-(1-p)**n-n*p*(1-p)**(n-1)
                    rows+=record(f'{r}/{j}/{state}/{n}',source=src,stored=mem,total_escape=esc,last_bin=old-src-mem,
                                 double_count=0,fresh_multiple=fresh,photon_energy=e*(1-src),kinetic_deposit=k*(1-src))
    write(out,'forecast.csv',rows)
if __name__=='__main__':run(sys.argv[1])
