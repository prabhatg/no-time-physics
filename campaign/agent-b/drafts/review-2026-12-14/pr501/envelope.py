# Agent B new result: the stable-trace envelope over all radiation splits.
# For each split e_L/e_R, follow the branch from proportionality to the first long-wavelength
# kinetic boundary (det S0 sign change or K loses positivity) and record the largest C_L reached,
# plus H/m (H^2 = x/3 in units m^2 = 1) at that point, for comparison with the flat Higuchi bound 2H^2 < m^2.
import mpmath as mp, sys
sys.path.insert(0,'.')
from law233_b import bg, mats, p
mp.mp.dps=30
print("e_L/e_R   kinetic E/p   max C_L   E/p at max   H_hub/m at max   2H_L^2/m^2 at max")
for k in ['0.001','0.00867774','0.03','0.1','0.185185185','0.3','0.5','0.75','1','2','5.4']:
    k=mp.mpf(k); yR=mp.mpf(1)+mp.mpf('1e-6'); yL=mp.mpf(1)+mp.mpf('1e-9'); prev=None; best=(-9,0,0,0)
    while yR<12:
        s=bg(yR,k,yL); yL=s['yL']; dK,mK,dS,mg=mats(s)
        if prev is not None and (dS*prev<0 or dK<=0 or mK<=0): break
        if s['CL']>best[0]: best=(s['CL'],s['Ep'],mp.sqrt(s['x']/3),2*s['x']/(3*s['ys'][0]**2))
        prev=dS; yR*=mp.mpf('1.002')
    print("%-9s %11.2f  %8.5f  %10.2f  %13.3f  %14.3f"%(mp.nstr(k,6),s['Ep'],best[0],best[1],best[2],best[3]))
