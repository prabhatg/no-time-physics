import cmath
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad_vec
from scipy.optimize import brentq
from counter import CFG,GATE,distribution,generator,plot,rates,require,save


def measure(n,d,length,u):
    flight=2*length/u
    remain=d-flight
    if remain<=0:
        return 0.,0j,0.
    om=CFG['echo_omega']
    transient=generator(n)[:n,:n]
    coeff=transient+1j*om*np.eye(n)
    integrated=np.linalg.solve(coeff,expm(coeff*remain)-np.eye(n))
    signal=GATE*rates(n-1)[0]*integrated[-1,0]*cmath.exp(1j*om*flight)
    def flux(t):
        return GATE*rates(n-1)[0]*expm(t*transient)[-1,0]*cmath.exp(1j*om*(flight+t))
    direct=quad_vec(flux,0.,remain,epsabs=1e-13)[0]
    return GATE*distribution(n,remain)[-1],signal,abs(signal-direct)


def run():
    n=4
    rows=[]
    for length in (0,1,2,3):
        for d in (12,20,40):
            fast,xf,errf=measure(n,d,length,1.)
            slow,xs,errs=measure(n,d,length,.5)
            valid=(fast>0 and slow>0)
            naive=corrected=''
            if valid:
                naive=cmath.phase(xs/xf)/(2*CFG['echo_omega'])
                def infer(accept):
                    return brentq(lambda t: distribution(n,t)[-1]-accept/GATE,0,d+1,xtol=1e-13)
                corrected=(infer(fast)-infer(slow))/2
            rows.append(dict(n=n,length=length,deadline=d,fast_pass_per_launch=fast,slow_pass_per_launch=slow,
                fast_x=xf.real,fast_y=xf.imag,slow_x=xs.real,slow_y=xs.imag,range_valid=int(valid),
                phase_range=naive,phase_bias=naive-length if valid else '',cdf_range=corrected,
                corrected_error=corrected-length if valid else '',integral_residual=max(errf,errs)))
    save(rows)
    sel=[r for r in rows if r['length']==2]
    plot([r['deadline'] for r in sel],{'Phase ratio':[r['phase_range'] for r in sel],
        'Acceptance inversion':[r['cdf_range'] for r in sel],'Fixture':[2]*3},'Deadline (inverse attempt rate)',
        'Inferred length (calibrated units)','A common local clock gives unequal selected waits')
    require(max(r['integral_residual'] for r in rows)<1e-10 and max(abs(r['corrected_error']) for r in rows if r['range_valid'])<1e-8,'clock flux and inversion')
    require(abs(sel[0]['phase_bias'])>.1 and not next(r['range_valid'] for r in rows if r['length']==3 and r['deadline']==12),'held deadline and silent control')


if __name__=='__main__':
    run()
