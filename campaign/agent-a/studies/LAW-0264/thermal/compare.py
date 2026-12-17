from heat import run,pi,g,B
from math import exp
print('tag N D2 ML pL cL phase fine mc Tpeak Apeak Tend traceV err Delta shift gate')
def test(p,**kw):
    d,s=run('DDQLN',mc=45000,Nmass=10000,Zmass=10000000,h=p,**kw)
    S=(4/3)*(g*B)**(1/4)*exp(-3*s)
    print('entropy_visible_per_G3 dilution_relative_to_prompt %.9g %.9g'%(S,exp(3*s)),flush=True)
    return d,s
for p in (0,1,2):
    q=test(p)
    if p==2:
        v=test(p,fine=1)
        assert max(abs(a-b) for a,b in zip(v,q))<1.e-5
        test(p,phase=.1)
        test(p,phase=10.)
        test(p,c=.5)
