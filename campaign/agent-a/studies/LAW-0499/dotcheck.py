"""Huber et al., arXiv 1801.06655. Descriptive replay. No dependencies."""
from cmath import exp as cexp
from math import acos, cos, degrees, fsum, log, pi, radians, sqrt

from statistics import NormalDist

HBAR = 658.2119569  # micro-eV ps
TAU, K, F0 = 241., .978, .959  # QD1 lifetime ps, Eq 4, Eq 2 low point
# Fig 3b, page 5 at 1224 x 1584. Crop origin (100,360), zoom x5.
# Approximate x, y, horizontal half error, vertical half error (pixels).
MARKS = [(338,260,42,14), (409,284,51,14), (547,390,50,14),
         (723,522,54,14), (1052,689,31,14)]


def extract():
    for x,y,w,h in MARKS:
        yield ((x-338)*6/875, 1-(y-207)/1322, w*6/875, h/1322)


def response(x, s, g=1., start=0., terms=None):
    """g retains the unscattered fraction. s=1 denotes the continuum limit."""
    if s == 1.:
        return 1/(1-1j*x*g)
    theta = -log(s)*x
    stay = 1-(1-s)/g
    assert 0 <= stay < 1
    z = stay*cexp(1j*theta)
    if terms is None:
        a = (1-stay)/(1-z)
    else:
        a = (1-stay)*sum(z**j for j in range(terms))
    return cexp(1j*start*theta)*a


def fid(x, s, offset=0., start=0., p=None, spin=False, k=K, terms=None):
    """Fixed phase Bell fidelity for white admixture, offset in radians."""
    if p is None:
        p = k
    a = response(x,s,p/k if spin else 1.,start,terms)
    return (1+p+2*p*(cexp(1j*offset)*a).real)/4


def from_zero(offset=0., f0=F0):
    return (4*f0-1)/(1+2*cos(offset))


def rms(z):
    return sqrt(fsum(d*d for d in z)/len(z))


def main():
    obs = list(extract())
    # Use the published central value instead of re-reading it for calibration.
    print('Fig 3b: S F horiz_bar vert_bar x')
    for s,f,w,h in obs:
        print('%.4f %.4f %.4f %.4f %.4f'%(s,f,w,h,s*TAU/HBAR))
    hi,fh,ds,df = obs[-1]
    x = hi*TAU/HBAR
    p = from_zero()
    dmax = acos(((4*F0-1)/K-1)/2)
    print('zero calibrated p %.6f max offset %.4f deg'%(p,degrees(dmax)))
    print('fair exploratory floor %.6f with white bg %.6f measured/f0 %.6f'%(
        F0/1.5, (F0+(1-K)/8)/1.5, fh/F0))
    print('endpoint C fair, modulus, continuum, modulus')
    for r in (.5,1.):
        a=response(x,r)
        print('%.6f %+.6fi %.6f'%(a.real,a.imag,abs(a)))
    print('model | F in order | rms last four')
    for label,r,d,start,frac,spin in [
        ('fair background only',.5,0,0,K,False),
        ('continuum background only',1.,0,0,K,False),
        ('fair static',.5,0,0,p,False),
        ('continuum static',1.,0,0,p,False),
        ('fair spin',.5,0,0,p,True),
        ('continuum spin',1.,0,0,p,True),
        ('fair offset limit',.5,dmax,0,K,False),
        ('fair half step',.5,0,.5,p,False),
        ('fair one step',.5,0,1,p,False),
        ('s=0.9 static',.9,0,0,p,False),
        ('continuum offset -9 deg',1.,radians(-9),0,from_zero(radians(-9)),False),
        ('continuum offset +9 deg',1.,radians(9),0,from_zero(radians(9)),False),
    ]:
        vals = [fid(s*TAU/HBAR,r,d,start,frac,spin) for s,*_ in obs]
        print(label,' '.join('%.5f'%v for v in vals),
              '%.5f'%rms([v-row[1] for v,row in zip(vals[1:],obs[1:])]))
    print('constant low, incoherent white mixture: rms last four')
    for val in (F0,(1+p)/4):
        print('%.5f %.5f'%(val,rms([val-row[1] for row in obs[1:]])))
    print('endpoint one-at-a-time changes from fair static')
    nominal=fid(x,.5,p=p)
    for label,lo,up in [
        ('S', (hi-ds)*TAU/HBAR,(hi+ds)*TAU/HBAR),
        ('tau',hi*(TAU-10)/HBAR,hi*(TAU+10)/HBAR)]:
        print(label,'%+.6f %+.6f'%(fid(lo,.5,p=p)-nominal,fid(up,.5,p=p)-nominal))
    for f in (F0-.007,F0+.007):
        print('low %.4f change %+.6f'%(f,fid(x,.5,p=from_zero(f0=f))-nominal))
    for low in (.1,.25):
        plow=(4*F0-1)/(1+2*response(low*TAU/HBAR,.5).real)
        print('residual S %.2f inferred p %.5f change %+.6f'%(low,plow,
              fid(x,.5,p=plow)-nominal))
    for k in (K-.004,K,K+.004):
        offset=acos(((4*F0-1)/k-1)/2)
        print('k %.4f offset limit endpoint %.6f'%(k,fid(x,.5,offset,p=k)))
    # At fixed p fit one fractional origin to last row only.
    a=response(x,.5)
    start=(acos((4*fh-1-p)/(2*p*abs(a)))-acos(a.real/abs(a)))/(log(2)*x)
    print('origin solving last point %.6f'%start)
    print('other 3 predictions',' '.join('%.5f'%fid(s*TAU/HBAR,.5,start=start,p=p)
           for s,*_ in obs[1:-1]))
    print('contrast multiplier at endpoint only %.6f'%((4*fh-1-p)/(2*p*a.real)))
    # Prospective single comparison, independently calibrated normalized modulus.
    target = pi/log(2)
    uncertainty = .025
    ref = NormalDist()
    zcrit = ref.inv_cdf(1-.025/2)
    delta = (1/3-abs(response(target,1.)))/uncertainty
    power = ref.cdf(delta-zcrit)+ref.cdf(-delta-zcrit)
    print('design x %.6f S %.6f continuum %.6f zcrit %.6f power %.6f' %
          (target,target*HBAR/TAU,abs(response(target,1.)),zcrit,power))
    # Closed form vs explicit sums, including high-survival sensitivity.
    for r in (.5,.9):
        for g in (1.,p/K):
            for s,*_ in obs:
                xx=s*TAU/HBAR
                for depth in (512,1024):
                    assert abs(response(xx,r,g)-response(xx,r,g,terms=depth))<1e-8
                c=response(xx,r)
                assert abs(abs((1+r)*c-1)-r)<1e-12
    # Simpson integration of the timed comparator truncated at 40 lifetimes.
    for s,*_ in obs:
        xx=s*TAU/HBAR
        for n in (4096,8192):
            step=40/n
            z=(-1+1j*xx)*step
            integ=step/3*(1+cexp(z*n)+sum((4 if j%2 else 2)*cexp(z*j)
                                             for j in range(1,n)))
            assert abs(integ-response(xx,1.))<1e-8
    print('series 512/1024, Simpson 4096/8192 vs closed: abs errors < 1e-8')


if __name__ == '__main__':
    main()
