# Small-share tail of the envelope: stop after the C_L peak (no kinetic boundary needed here).
import mpmath as mp, sys
sys.path.insert(0,'.')
from law233_b import bg, mats, p
mp.mp.dps=30
for k in ['1e-4','1e-5']:
    k=mp.mpf(k); yR=mp.mpf(1)+mp.mpf('1e-6'); yL=mp.mpf(1)+mp.mpf('1e-10'); best=(-9,0,0); kinok=True; prev=None
    while yR<20:
        s=bg(yR,k,yL); yL=s['yL']; dK,mK,dS,mg=mats(s)
        if prev is not None and (dS*prev<0 or dK<=0 or mK<=0): kinok=False; break
        prev=dS
        if s['CL']>best[0]: best=(s['CL'],s['Ep'],mp.sqrt(s['x']/3))
        elif s['CL']<best[0]-mp.mpf('0.05'): break
        yR*=mp.mpf('1.003')
    print("e_L/e_R=%s  max C_L=%.5f at E/p=%.1f  H_hub/m=%.3f  stable through peak: %s"%(mp.nstr(k,3),best[0],best[1],best[2],kinok))
