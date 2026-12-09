"""Stationary ray search, timestamps from path actions and quantized focal plane."""
from math import copysign
from statistics import mean
def acquire(d,c):
    w=c['w']; b=d['deflection']; k=d['sheet']
    source=(1-w*k)*c['mid']
    def stationary(theta):
        # First variation of Fermat action on each side of isothermal cusp.
        return theta-source-w*(copysign(b,theta)+k*theta)
    def bracket(a,z):
        assert stationary(a)<0<stationary(z)
        for _ in range(72):
            m=(a+z)/2
            if stationary(m)>0:z=m
            else:a=m
        return (a+z)/2
    rays={'+':bracket(1.e-12,10),'-':bracket(-10,-1.e-12)}
    def delay(theta):
        # Lens potential accumulates the integral of the (constant+linear) deflection.
        n=256
        width=theta/n
        potential=sum(width*(copysign(b,theta)+k*(j+.5)*width) for j in range(n))
        return d['delay_constant']/w*(.5*(theta-source)**2-w*potential)
    issued=[]
    for gate,mask in zip(d['emissions'],c['masks']):
        hit={sgn:{'tick':round((gate+delay(rays[sgn]))/d['time_pitch']),
                  'pixel':round(rays[sgn]/d['angle_pitch'])} for sgn in mask}
        issued.append({'issuance':gate,'hits':hit})
    both=[x['hits'] for x in issued if len(x['hits'])==2]
    return issued,[mean(x['-']['tick']-x['+']['tick'] for x in both)*d['time_pitch'],
                   mean(x['+']['pixel']-x['-']['pixel'] for x in both)*d['angle_pitch']]
