"""Offline neutral meson check. Run python3 mesoncheck.py, standard library only."""
import cmath
from math import cos, sin, log, exp, hypot, sqrt, erfc, acos, pi
from statistics import NormalDist

# Inputs and units tabulated in meson-audit.md. Use native data scales.
OBS = [
    ('CLEO00', 'chi', .198, .013, .014),
    ('ARGUS94', 'r', .194, .062, .054),
    ('CLEO93', 'chi', .149, .023, .022),
    ('ARGUS92', 'r', .206, .070, 0.),
]
DM, D_DM = .5050, hypot(.0021, .0010)
TAU, D_TAU = 1.507, hypot(.010, .008)
X, DX = DM*TAU, hypot(TAU*D_DM, DM*D_TAU)
CRIT = NormalDist().inv_cdf(1-.025/(2*len(OBS)))
L = log(2.)


def model(x, fair=True):
    """Return chi and its derivative with respect to x."""
    d, dd = (5-4*cos(L*x), 4*L*sin(L*x)) if fair else (1+x*x, 2*x)
    return (1-1/d)/2, dd/(2*d*d)


def native(x, scale, fair):
    p, dp = model(x, fair)
    if scale == 'r':
        return p/(1-p), dp/(1-p)**2
    return p, dp


def power(distance):
    return NormalDist().cdf(-CRIT-distance) + NormalDist().cdf(distance-CRIT)


def compare():
    print('x %.9f dx %.9f dx_max %.9f cutoff %.8f' %
          (X, DX, TAU*D_DM+DM*D_TAU, CRIT))
    for fair in (True, False):
        p, dp = model(X, fair)
        print('fair', fair, 'chi %.9f propagated %.9f' % (p, dp*DX))
    for name, scale, value, stat, syst in OBS:
        sd = hypot(stat,syst)
        (f,df),(c,dc) = (native(X,scale,k) for k in (True,False))
        ef,ec = hypot(sd,df*DX),hypot(sd,dc*DX)
        zf,zc = (value-f)/ef,(value-c)/ec
        p2 = erfc(abs(zf)/sqrt(2))
        lr = ec/ef*exp((zc*zc-zf*zf)/2)
        print('%s %s fair %.8f cont %.8f zFair %+.6f zCont %+.6f pFair %.6f LRfair/cont %.6f power %.6f' %
              (name,scale,f,c,zf,zc,p2,lr,power((c-f)/ef)))
        assert p2 > .025/len(OBS)
    chi, dchi = model(X)
    cont = model(X,False)[0]
    lim = (cont-chi)/(CRIT+NormalDist().inv_cdf(.80))
    print('80pct power target total chi error %.9f, x-induced error %.9f' % (lim,dchi*DX))
    print('if dx=0, ideal pure count target %.0f' % (cont*(1-cont)/lim**2))
    print('max external covariance sensitivity zCLEO %.6f' %
          ((.198-chi)/hypot(hypot(.013,.014),dchi*(TAU*D_DM+DM*D_TAU))))
    # Belle II alternative, unknown systematic correlation, report maximum error.
    xb = .516*1.499
    dxb = sqrt((.013*.516)**2+(.008*1.499)**2-2*.29*.013*.516*.008*1.499
               +(.008*.516+.005*1.499)**2)
    print('BelleII x %.9f max error %.9f chiFair %.9f chiCont %.9f' %
          (xb,dxb,model(xb)[0],model(xb,False)[0]))


def controls():
    # Explicit double sum tests normalization, sign and count-index cancellation.
    theta = L*X
    c = .5/(1-.5*cmath.exp(1j*theta))
    chi = model(X)[0]
    for n in (40,70):
        v = sum(2.**(-i-j-2)*cos((i-j)*theta) for i in range(n) for j in range(n))
        print('N=%d double-sum abs error %.6g' % (n,abs(v-abs(c)**2)))
        assert abs(v-abs(c)**2) < 1.e-10
    assert abs(chi-(1-abs(c)**2)/2) < 1.e-14
    even = (1-(c*c).real)/2
    print('odd %.9f even %.9f flavor-mixture %.9f' % (chi,even,(1-c.real**2)/2))
    print('to reach CLEO00: residual visibility %.6f relative mixed efficiency %.6f C-even fraction %.6f' %
          ((1-2*.198)/(1-2*chi),(.198/.802)/(chi/(1-chi)),(.198-chi)/(even-chi)))
    print('required theta %.9f vs calibrated %.9f' % (acos((5-1/(1-2*.198))/4),theta))
    # Normalized geometric and exponential envelope extensions with two widths.
    y = .02
    sh,sl = exp(-L*(1-y)),exp(-L*(1+y))
    g = (1-sh)*(1-sl)/.25
    print('y=.02 chi shifts geometric %.9g exponential %.9g' %
          ((1-g)*abs(c)**2/2,y*y/(2*(1+X*X))))
    # Stress for charge-summed CP asymmetry.
    r = chi/(1-chi)
    a = .10
    ra = r/sqrt(1-a*a)
    print('a=.10 charge-summed delta chi %.9g' % (ra/(1+ra)-chi))
    # Prospective pure odd Bs design only, no data score.
    xs = 26.99
    print('Bs ideal fair %.9f continuum %.9f, continuum minus fair upper ceiling %.9f' %
          (model(xs)[0],model(xs,False)[0],model(xs,False)[0]-4/9))
    delta = (model(xs,False)[0]-4/9)/(CRIT+NormalDist().inv_cdf(.80))
    print('Bs target precision %.9f ideal count scale %.0f' % (delta,.25/delta**2))


if __name__ == '__main__':
    compare()
    controls()
