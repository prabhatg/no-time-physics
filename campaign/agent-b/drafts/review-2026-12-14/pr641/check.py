# Agent B checks for LAW-0301 (#641). mpmath only; numerical unless stated.
import mpmath as mp, sympy as sp
mp.mp.dps = 60
a = mp.pi/24
D = mp.sqrt(6)/4
U_ = sp.symbols('u')
hBD = -(2*U_-1)*(U_-1)*(2*U_-3)/sp.Integer(3)

def poch_coeffs(h):
    # write h(u) = sum q_j (u)_j ; returns q list  -> layer polynomial Q(x)=sum q_j x^j
    h = sp.Poly(sp.expand(h), U_); n = h.degree(); q=[0]*(n+1); rem = sp.expand(h.as_expr())
    for j in range(n, -1, -1):
        pj = sp.expand(sp.rf(U_, j)); cj = sp.Poly(rem, U_).coeff_monomial(U_**j) / sp.Poly(pj, U_).coeff_monomial(U_**j)
        q[j] = sp.nsimplify(cj); rem = sp.expand(rem - cj*pj)
    assert rem == 0
    return q

def family(r0, r1=0):
    return sp.expand(hBD*(1 + (sp.Rational(r0) + sp.Rational(r1)*U_)*(U_-1)*(2*U_-3)/2))

def make_series(h, K=160):
    hf = sp.lambdify(U_, h, 'mpmath'); dhf = sp.lambdify(U_, sp.diff(h, U_), 'mpmath')
    B=[]; C=[]
    for k in range(K):
        u = mp.mpf(k+2)/2
        w = 4*mp.pi*mp.gamma(u)/(4*a**u*2**(2*k+1)*mp.factorial(k)*mp.factorial(k+1))
        hu = hf(u); C.append(w*hu/2)
        B.append(w*(dhf(u)/4 + hu*((mp.digamma(u)-mp.log(a))/4 - mp.log(2) - (mp.digamma(k+1)+mp.digamma(k+2))/2)))
    def g(Z):
        Z = mp.mpc(Z); L = mp.log(Z); s = -1; zk = 1
        for k in range(K):
            s += zk*(B[k]+C[k]*L); zk *= Z
        return 4/mp.sqrt(6)*s
    return g, B, C

def g_quad(h, Z):
    q = [mp.mpf(sp.Rational(c).p)/sp.Rational(c).q for c in poch_coeffs(h)]
    Q = lambda x: sum(q[j]*x**j for j in range(len(q)))
    rz = mp.sqrt(mp.mpc(Z))
    f = lambda s: s**2*mp.besselk(1, s*rz)*mp.exp(-a*s**4)*Q(a*s**4)
    I = mp.quad(f, [0, 0.5, 1, 2, 3, 4, 6])
    return 4/mp.sqrt(6)*(-1 + 4*mp.pi/rz*I)

print("== 1. BD kernel: series vs direct quadrature")
gBD, B, C = make_series(hBD)
for Z in [1, 10, 20]:
    s, qd = gBD(Z), g_quad(hBD, Z)
    print(f"Z={Z}: G=-1/g series {mp.nstr(-1/s.real,12)} quad {mp.nstr(-1/qd.real,12)}  lower D+1/Z {mp.nstr(D+mp.mpf(1)/Z,12)}")
b = 4/mp.sqrt(6)*B[2]; c = -4/mp.sqrt(6)*C[2]
print("b c", mp.nstr(b,12), mp.nstr(c,12), " U=exp((b-D)/c)", mp.nstr(mp.exp((b-D)/c),12), " upper mass", mp.nstr(mp.sqrt(mp.exp((b-D)/c)),10))

print("== 2. BD complex zero: series root, checked by quadrature")
z0 = mp.findroot(gBD, mp.mpc(-25.38, 3.795))
print("zero", mp.nstr(z0, 15), " |g_quad(zero)|", mp.nstr(abs(g_quad(hBD, z0)), 3))
om = mp.sqrt(-z0); om = om if om.imag > 0 else -om   # e^{-i w t}: Im w>0 grows
print("growth rate per l_k", mp.nstr(om.imag, 12), " e-fold time / l_k", mp.nstr(1/om.imag, 6))
ellP = mp.mpf('1.616255e-35'); tP = mp.mpf('5.391247e-44')
for r in [1.375, 1.5]:
    print(f"  r={r}: e-fold {mp.nstr(r/om.imag,5)} l = {mp.nstr(r/om.imag*tP,3)} s if l = Planck length")

print("== 3. G_+ Stieltjes check: Im G_+ opposite to Im Z on a grid")
U = mp.exp((b-D)/c)
Gp = lambda Z: D + 1/Z + c*mp.log(1+U/Z)
bad = 0
for x in mp.linspace(-40, 40, 41):
    for y in [0.01, 0.3, 3, 30]:
        if Gp(mp.mpc(x, y)).imag >= 0: bad += 1
print("grid violations", bad, " G_+(10)", mp.nstr(Gp(10), 9))
# IR match: -1/G_+ vs g at small Z
for Z in [mp.mpf('1e-3'), mp.mpf('1e-2')]:
    print(f"  Z={mp.nstr(Z,2)}: (g + 1/G_+)/Z^3 = {mp.nstr((gBD(Z).real + 1/Gp(Z))/Z**3, 6)}  (finite => agree through Z^2 log Z and Z^2)")

print("== 4. Discrete-layer family: h = h_BD(1+(r0+r1 u)(u-1)(2u-3)/2), keeps all IR matching conditions")
def test(r0, r1=0, verbose=False):
    h = family(r0, r1); g, B2, C2 = make_series(h)
    pos = min((g(Z).real*0 + (-1/g(Z).real) - D - 1/mp.mpf(Z)) for Z in [0.5,1,2,4,6,8,10,13,16,20,25,30,36])
    viol = 0
    for x in mp.linspace(-36, 36, 25):
        for y in [0.05, 0.5, 2, 6, 15]:
            gz = g(mp.mpc(x, y))
            if (-1/gz).imag >= 0: viol += 1
    return pos, viol, h
for r0 in ['-1','-1/2','-1/4','0','1/4','1/2','1','2','4']:
    pos, viol, h = test(r0)
    print(f"r0={r0:>5}: min_Z [G-(D+1/Z)] = {mp.nstr(pos,6):>12}   Stieltjes grid violations {viol}/125   layers Q={poch_coeffs(h)}")

print("== 5. Spectral density on the timelike cut, rho(s) = -Im G(-s+i0)/pi (must be >=0 for Kallen-Lehmann)")
for r0 in ['0', '2']:
    g, _, _ = make_series(family(r0))
    neg = []
    for s in mp.linspace(0.25, 36, 144):
        rho = -(-1/g(mp.mpc(-s, mp.mpf('1e-30')))).imag/mp.pi
        if rho < 0: neg.append(float(s))
    print(f"r0={r0}: rho<0 on {len(neg)}/144 grid points; first negative s = {neg[0] if neg else None}, last = {neg[-1] if neg else None}")
    try:
        z = mp.findroot(g, mp.mpc(-25.38, 3.795))
        om = mp.sqrt(-z); om = om if om.imag > 0 else -om
        print(f"   off-axis zero near BD seed: {mp.nstr(z,10)}, growth {mp.nstr(om.imag,6)}/l_k")
    except Exception as e:
        print("   no zero found from BD seed:", type(e).__name__)
rhoP = lambda s: c if s < U else 0
print("G_+ spectral density: c =", mp.nstr(c,9), "on 0<s<U, zero beyond; plus unit massless atom")
