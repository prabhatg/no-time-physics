from util import *
import numpy as np
from fractions import Fraction
def run(out):
    o=float(next(r['omega'] for r in rows(ROOT/'T50_lines.csv') if r['material']=='A'));K=float(Fraction(rows(ROOT/'G113_wire.csv')[0]['K']))
    cfg=casefile();data=[]
    for c in cfg['cases']:
        lo=o/K**c['hops']; ramp=c['ramp'];N=cfg['slices'];h=c['quarter']*math.pi/(2*lo)
        mids=[o+(lo-o)*(j+.5)/N for j in range(N)] if ramp else []
        sched=[(w,ramp/N) for w in mids]+[(lo,h)]+[(w,ramp/N) for w in mids[::-1]]
        sigma=np.diag([1/(2*o),o/2])
        for w,dt in sched:
            v=math.sin(w*dt);u=math.cos(w*dt);M=np.array([[u,v/w],[-w*v,u]])
            sigma=M@sigma@M.T
        vx=2*o*sigma[0,0];vp=2*sigma[1,1]/o
        n=(vp+vx-2)/4
        data.append(dict(case=c['name'],number=float(n),vacuum=float(1/math.sqrt(1+n)),x_noise=float(vx),p_noise=float(vp),work=float(o*n)))
    save(out,'forecast.csv',data)
if __name__=='__main__':run(sys.argv[1])
