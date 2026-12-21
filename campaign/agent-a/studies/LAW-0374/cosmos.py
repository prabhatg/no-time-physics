"""Run with python -B cosmos.py. All inputs fixed decimals for sensitivity tests."""
from flint import arb as A, ctx
ctx.prec = 192
def out(key, *xs):
    print(key, *(x.str(11) if isinstance(x, A) else x for x in xs))
d0, H, Oc, Or = map(A, ('1e-6','1.4377227e-33','.265','.000092'))
Zb, Zc, L = A(10)**10, A(1100), A(2)/9
def roll(d,z):
    return d*A(6).sqrt()*z.log()
assert roll(A(0), Zb) == roll(d0, A(1)) == 0
for label,mean,sig in [('HC_me','1.0078','.0067'),('HC_alpha','1.0005','.0024'),
                       ('TS_me','1.0081','.0046')]:
    out(label+' log endpoints mean +/-2 widths', *( (A(mean)+s*2*A(sig)).log() for s in (-1,1)))
out('TS center requires d at least', A('1.0081').log()/roll(A(1),Zc))
out('Berengut coordinate log endpoints / (7/9)', *( (1+A('.02')+s*A('.04')).log()/(1-L) for s in (-1,1)))
# Dent, Stern & Wetterich Table 3, log responses, eta fixed.
RD = list(map(A, '.94 3.6 1.6 .46 -2.9 17'.split()))
RY = list(map(A, '.36 1.9 2.9 .40 -5.1 -2.7'.split()))
def response(l, v, p):
    u = (2*l, p, v-l, 1-l, 1-l, 1-l)
    return [sum(x*y for x,y in zip(row,u)) for row in (RD, RY)]
assert response(A(1), 1, 0)[0].overlaps(2*RD[0])
for d in (d0,d0/10):
    b, c = roll(d,Zb), roll(d,Zc)
    out('d, log sigma caps BBN, CMB, light ratio BBN, me fractional CMB',d,b,c,(1-L)*b,c.expm1())
    assert c.expm1() < A('.0046') and (1-L)*b < A('.007')
    for tag,l,v,p in [('vev',L,1,0), ('yuk',L,0,0), ('alpha1',L,1,1), ('uni',A(1),1,0)]:
        D,Y = response(l,v,p)
        out(tag+' D Y slopes, projected absolute logs, D / Cooke width, CMB ln B and ln Thomson caps',
            D,Y,abs(D)*b,abs(Y)*b,abs(D)*b*A('2.527')/A('.030'),abs(1+2*p)*c,abs(2*p-2)*c)
        assert abs(D)*b < A('.01') and abs(Y)*b < A('.01')
# Exact radiation transfer. Late matching uses the adiabatic envelope.
nu = A(1)/4
C = 2**nu*(1+nu).gamma()
K = C*(2/A.pi()).sqrt()
R = H*Or.sqrt()
def trans(x):
    return C*x.bessel_j(nu)/x**nu
x = A(10000)
s = C*x.bessel_j(1+nu)/x**nu
r = (trans(x)**2+s**2).sqrt()*x**(3*nu)/K
out('late norm check x=10000',r)
assert abs(r-1) < A('.0001')
for m in (A('1e-20'),A('1e-18')):
    Zo = (m/R).sqrt()
    xb = m/(2*R*Zb**2)
    out('m, H=m at 1+z, x_B, transfer -1',m,Zo,xb,trans(xb)-1)
    assert Zb > Zo > A('1e6') and abs(trans(xb)-1) < A('1e-4')
    for d in (d0,d0/10):
        for frac in (A(1),A('.01')):
            S = d*(6*frac*Oc).sqrt()*H/m
            init = S*(m/(2*R))**(3*nu)/K
            cmb = S*Zc**(6*nu)
            omegaB = (init/d*2*xb)**2/6*(trans(xb)**2+(C*xb.bessel_j(1+nu)/xb**nu)**2)
            out('d f sigma_init sigma_B amp_C amp_0 energy/rad_B',d,frac,init,init*trans(xb),cmb,S,omegaB)
            assert init+S < roll(d,Zb) and cmb+S < roll(d,Zc)
            if frac == 1:
                ref = init
            else:
                assert (10*init).overlaps(ref)
    # Top hat 10^10 s in frozen local amplitude approximation.
    out('period sec, top hat leakage ceiling',2*A.pi()*A('6.582119569e-16')/m,
        2*A('6.582119569e-16')/(m*A('1e10')))
# Illustrative entropy convention, h units, n_h and V arbitrary.
T,nh,V,w = map(A,('2','19','17','3'))
entropy = (2*A.pi()**2/45)*2*T**3*V
per = lambda width: entropy/(nh*V*width)
assert per(w).overlaps(2*per(2*w))
out('entropy/count ratio after doubling window',per(2*w)/per(w))
# Follow-up. Adiabatic local patch and sensitivity to an unsubtracted triplet.
M = A('2.435e27')
A3 = 3*A('173e9')**4/(16*A.pi()**2)
rloc = A('0.4e9')*A('1.973269804e-5')**3
for m in (A('1e-20'),A('1e-18')):
    Sloc = d0*(2*rloc).sqrt()/(M*m)
    out('m local amp sigma, me/Λ3 log amp, |grad sigma| in 1/m for v=1e-3',m,
        Sloc,(1-L)*Sloc,Sloc*m*A('.001')/A('1.973269804e-7'))
    for d in (d0,d0/10):
        for f in (A(1),A('.01')):
            x = 4*d*(6*f*Oc).sqrt()*H/m*(m/(2*R))**(3*nu)/K
            Q = 8*A3*(d/(m*M))**2
            rem = x.expm1()
            ratios = [Q*rem,Q*(rem-x),Q*(rem-x-x*x/2)]
            out('m d f nonlinear force ratios after matching V through orders 2,3,4',m,d,f,*ratios)
            assert ratios[0] > ratios[1] > ratios[2] > 0
            if m < A('1e-19') and f == 1 and d > A('5e-7'):
                assert ratios[1] > 1 and ratios[2] < A('.001')
for m in (A('1e-20'),A('1e-18')):
    Kclock = (A('.046')-1)*(1-L)
    Sloc = d0*(2*rloc).sqrt()/(M*m)
    out('m Yb/Cs log slope and amplitude, acceleration per charge m/s^2',
        m,Kclock,abs(Kclock)*Sloc,Sloc*m*A('.001')*299792458**2/A('1.973269804e-7'))
