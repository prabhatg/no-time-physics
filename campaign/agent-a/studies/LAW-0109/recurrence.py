"""Post-primary static design. Change the generator speed once per new apparatus."""
import ring,report
import numpy as np
from ring import h,d,root,add
from math import pi
old=ring.T
def design(q):
    gap=root(10,.95)-root(10,add(4,add(2,0,.02),4*(1-root(4,.95))))
    a=-d*(gap+q*d/10)/2
    return 2*pi*h/abs(a)
def settings():
    return [('narrow',old,1.),('integer',design(1.),1.),('revival',design(.75),.75),('minus',design(.75)*.995,.75),
        ('plus',design(.75)*1.005,.75),('unseen',design(.75),np.sqrt(2))]
def fix(t):
    ring.T=report.T=t
def run():
    f,w=ring.sheet('follow','name L N power active C negativity first middle end packet original ground common avg common_avg partial full phase Xre Xim Yre Yim purity tag max_deficit energy sigma floor_shift sigma_motion')
    g,v=ring.sheet('follow_state','name L N power active '+' '.join('rho'+str(i)+t for i in range(16) for t in ['re','im']))
    for name,t,q in settings():
        fix(t)
        E=ring.mass(.02,10,q,0)
        print(name,t,q,-(E[3]-E[2]-E[1]+E[0])*t/(2*h))
        cfg=(name,2**26,.02,10,q,1,'flip',33,40,16)
        ring.compute(cfg)
        report.evaluate(cfg,w,v)
    f.close();g.close()
if __name__=='__main__':run()
