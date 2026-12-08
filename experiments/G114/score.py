from util import *
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from fractions import Fraction
def run(out):
    cfg=casefile(); k=float(Fraction(rows(ROOT/'G113_wire.csv')[0]['K']));v0=(k**(2*cfg['reference_hops'])-1)/(k**(2*cfg['reference_hops'])+1)
    p0=v0/math.sqrt(1-v0*v0); gamma0=math.hypot(1,p0); X=cfg['base_range']
    fs=rows(ROOT/'forecast.csv'); values=[];work=[]; mimics=[];tests=[]
    for a in cfg['alpha']:
        def rhs(t,y):
            x,p,tau=y;g=math.hypot(1,p);return [p/g,a,1/g]
        sol=solve_ivp(rhs,(X,X+100),[X,p0,0],dense_output=True,rtol=3e-13,atol=2e-14,max_step=.25)
        for i,u in enumerate(cfg['pings']):
            t=brentq(lambda h:h-sol.sol(h)[0]-u,X,X+100,xtol=1e-13)
            x,p,tau=sol.sol(t); returned=t+x; g=math.hypot(1,p)
            vals=dict(accel=a,nonce=i,send=u,proper=float(tau),returned=float(returned));values.append(vals)
            w=a*(x-X); imp=a*(t-X)
            work.append(dict(accel=a,nonce=i,energy_change=g-gamma0,external_work=w,momentum_change=p-p0,impulse=imp))
            tests.extend([(f'{a},{i} work balance',abs(g-gamma0-w),'<=',1e-9),(f'{a},{i} impulse balance',abs(p-p0-imp),'<=',1e-9)])
            expected=next(r for r in fs if float(r['accel'])==a and int(r['nonce'])==i)
            if a>0:
                thit=X+u/(1-v0); xhit=X+v0*(thit-X)
                wait=float(expected['programmed_wait']);tout=thit+gamma0*wait;xout=xhit+p0*wait
                mimics.append(dict(nonce=i,home_received=tout+xout,mirror_proper_wait=wait,accelerated_proper_wait=0))
                tests.append((f'{i} matched nonce',abs(tout+xout-returned),'<=',2e-9))
                tests.append((f'{i} causal delayed mirror',wait,'>=',0))
            tests.extend([(f'{a},{i} '+m,abs(float(expected[m])-vals[m]),'<=',2e-9) for m in ('proper','returned')])
    late=[r for r in values if r['send']==4];v=[r['returned'] for r in late]
    tests.extend([('positive case residual',v[1]-v[0],'>=',1),('negative case residual',v[0]-v[2],'>=',1)])
    save(out,'observations.csv',values);save(out,'transponder.csv',mimics);save(out,'drive.csv',work);check(out,tests)
    plot(out,'Matched reference velocity, diverging echo readings','Excess return ticks relative to coasting, final ping',[(f"proper acceleration {r['accel']}",r['returned']-v[0]) for r in late])
if __name__=='__main__':run(sys.argv[1])
