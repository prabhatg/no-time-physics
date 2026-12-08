from common import load,read,write
from wordmath import chain,frames,product,conjugate
import math,cmath,sys
def run(out):
    fit=read('T48_measured_calibration.csv')[0]; theta=float(fit['mixing_angle']);delta=float(fit['phase_per_front'])
    lut=frames();rows=[]
    for name,u,v in load()['setups']:
        for pol in load()['polarizations']:
            def overlap(q):return complex(q[0], -q[3] if pol=='plus_z' else 0.)
            hold=overlap(product(conjugate(chain(v)),chain(u)))
            reset=math.prod(overlap(product(conjugate(lut[b]),lut[a])) for a,b in zip(u,v))
            for g in load()['gauges']:
                for mode,gamma in [('retained',hold),('reset',reset)]:
                    for phase in load()['analyzers']:
                        phi=phase*math.pi/2;contrast=math.sin(2*theta)**2
                        prob=.5*contrast*(1-(gamma*cmath.exp(-1j*(delta*len(u)+phi))).real)
                        rows.append(dict(case=name,pol=pol,gauge=g,mode=mode,phase=str(phase),A=1-prob,B=prob,visibility=abs(gamma),purity=1-contrast*(1-abs(gamma)**2)/2))
    write(out,'forecast.csv',rows)
if __name__=='__main__':run(sys.argv[1])
