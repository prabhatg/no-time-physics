"""SM counts. 1707.01107v3, eqs. 1-9. Numerical and exact branch checks."""
from math import log, pi, sqrt
from z3 import Real, Solver, Or, unsat

# At fixed Lambda, eliminate Newton coupling. Evaluate the bracket in eq. 7.
def gravity(l):
    f = (5/(6*pi*(1-2*l))+5/(3*pi*(1-2*l)**2)-1/(2*pi*(3-4*l))
         +(11+32*log(1.5))/(12*pi)-(45+4-4*12)/(6*pi))
    G = 2/f
    bracket = (7-3/(2*(3-4*l))+45-4/2-12-5/(2*(1-2*l))-8*log(1.5))
    return G, -4*l-G*bracket/(2*pi)


def assess(G, l):
    d = 3+2*l*(-5+4*l)
    fg = G*5*(1-4*l)/(18*pi*(1-2*l)**2)
    fy = -G*(96+l*(-235+l*(103+56*l)))/(12*pi*d**2)
    flambda = G*(165-8*l*(61+l*(-49+4*l)))/(6*pi*d**2)
    X = 96*pi**2*fg/41
    B = 4*pi**2*(82*fy-fg)/123
    T = B+X/3
    # Eq 2 with g1^2 = (5/3)X and g2 = 0
    b = 6*(T+B-X/4)+8*pi**2*flambda
    c = -3*(T*T+B*B)+3*X*X/16
    quartic = -2*c/(b+sqrt(b*b-48*c))
    print('G Lambda | fg fy fg/82 | X B T lambda4')
    print(' '.join('%.9g' % v for v in (G,l,fg,fy,fg/82,X,B,T,quartic)))
    print('gY(173) for K=1e18,1e19,1e20',
          ' '.join('%.8f' % (1/sqrt(1/X+41/(48*pi**2)*log(k/173)))
                   for k in (1e18,1e19,1e20)))


assess(3.29,-4.51)
lo, hi = -5., -4.
assert gravity(lo)[1]>0>gravity(hi)[1]
for _ in range(60):
    mid = (lo+hi)/2
    if gravity(mid)[1]>0:
        lo = mid
    else:
        hi = mid
assess(gravity(mid)[0],mid)

# Exact sign over all Lambda in [-5,-4], not just a rounded central point.
# With t=-Lambda and G>0 the common denominator 36 pi d²/G
# multiplies fy by -3 n and fg by 10 (1+4t)(3+4t)^2.
t = Real("t")
n = 96+t*(235+t*(103-56*t))
g = 10*(1+4*t)*(3+4*t)**2
s = Solver()
s.add(t>=4,t<=5,Or(g<=0,82*(-3*n)<=g))
result = s.check()
print('failed positivity in [-5,-4]',result)
assert result == unsat


# Independent sharp proper-time projection using 2604.03033, eqs. 33,34,48-53.
# n and d encode only the shift in the gravity beta functions.
from math import exp


def sharp(a, ns, nd, nv):
    def factors(l):
        h = exp(4*l/(3-a))
        u = exp(2*l)
        B = (2*h+2*(7*a-9)/(a-3)*h**a-6*(3*a-2)*u**a-50*u
             +4*(27-7*a)/(a-3)+2*(2*nd+ns-4*nv))/(12*pi)
        C = (2*h+6*u**a+10*u+2*h**a-16+ns-4*nd+2*nv)/(4*pi)
        return 2*B*l+C, B
    lo, hi = -32., 0.
    assert factors(lo)[0]>0>factors(hi)[0]
    for _ in range(60):
        l = (lo+hi)/2
        err,B = factors(l)
        if err>0:
            lo = l
        else:
            hi = l
    G = -2/B
    fg = 3*G*(1+a)/(2*pi)
    fy = -2*G/pi*(3*exp(2*l)+2*a*exp(2*a*l))
    print(ns,nd,nv,a,*('%.9g' % v for v in (G,l,fg,fy)))


print('sharp PT ns nd nv alpha G Lambda fg fy')
for a in (0,1):
    sharp(a,4,22.5,12)
    sharp(a,6,24,13)
