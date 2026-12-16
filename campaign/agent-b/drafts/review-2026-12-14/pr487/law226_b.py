# Agent B independent checks of LAW-0226 (#487). Written from the README formulas, not from A's scripts.
from mpmath import mp, mpf, log, pi, sin, cos, exp, sqrt, quad, asin, expint, e as E_, factorial, nsum, inf, mpc, fabs
import sympy as sp
mp.dps = 30
print("== 1. Angular counterexample (R=4, d=.05a, chi=pi/3, g=1/2, B=E/2) ==")
R, d = mpf(4), mpf('0.05')
L = log(R); fourGEp = (pi/3)/L          # chi = 4 G E p L
lam = mpf(1)/2*mpf('1.5')*fourGEp        # lambda = 4 g G Q p with Q = 1.5E
c = lam*L/2
print("lambda", lam, " c", c, " pi/8", pi/8, " sin c", sin(c))
def ld(r):
    return log(r) if r >= d else log(d) - mpf(1)/2 + r**2/(2*d**2)
def ring_mean(r):
    f = lambda ph: exp(-1j*lam*ld(abs(R - r*exp(1j*ph))))
    if r == R:
        phd = 2*asin(d/(2*R))       # |R-R e^{i ph}| = d here
        pts = [-pi, -phd, 0, phd, pi]
    else:
        pts = [-pi, 0, pi]
    return quad(f, pts, maxdegree=10)/(2*pi)
def block(r):
    return [exp(-1j*lam*log(r))/sqrt(2), ring_mean(r)/sqrt(2)]
v1, v4 = block(mpf(1)), block(R)
h = (abs(v4[1])**2 - abs(v1[1])**2)
z = v4[0]*v4[1].conjugate() - v1[0]*v1[1].conjugate()
first = abs(v4[0])**2 - abs(v1[0])**2
D = (sqrt(h**2 + 4*abs(z)**2) + abs(h))/2
print("first diagonal", first, " h", h, " |z|", abs(z))
print("trace distance D", D, " exceeds .389:", D > mpf('0.389'), " exceeds sin(pi/8):", D > sin(pi/8))
print("D minus A's allowances .004346+.002267 =", D - mpf('0.004346') - mpf('0.002267'))
# R=2 control
R = mpf(2); L = log(R); fourGEp = (pi/3)/L; lam = mpf(1)/2*mpf('1.5')*fourGEp; c = lam*L/2
v1, v2 = block(mpf(1)), block(R)
h = abs(v2[1])**2 - abs(v1[1])**2; z = v2[0]*v2[1].conjugate() - v1[0]*v1[1].conjugate()
print("R=2 control D", (sqrt(h**2+4*abs(z)**2)+abs(h))/2, " vs sin(pi/8)", sin(pi/8))

print("== 2. Bound A and B at R=2, N=8 without offset terms ==")
N = 8; A = pi**2/(12*N**2)
b = sqrt(c**2 + lam**2*A)
print("A", A, " bound A floor (sigma=0)", sin(b), " table .40243 (includes offsets)")
J = lam*sqrt(A)
print("bound B floor (J=lam sqrt A)", sin(c) + 2*J**2, " table .41577")
print("full coupling signal sin(pi/6)", sin(pi/6), " table floor .49997")
x = sp.symbols('x')
# tangent inequality cos x >= cos b - (sin b/b)(x^2-b^2)/2 on a grid, b in (0,pi/2]
worst = min(float(mp.cos(xx) - (mp.cos(bb) - mp.sin(bb)/bb*(xx**2-bb**2)/2)) for bb in [mpf(k)/20*pi/2 for k in range(1,21)] for xx in [mpf(j)/50 for j in range(-400,401)])
print("tangent inequality worst slack on grid", worst)

print("== 3. Positive-spectrum obstruction ==")
s = sp.symbols('s', positive=True)
f = 3/((s+1)*(4*s+1)); r = (s+1)/(16*s+1)
expr = sp.factor(sp.together(7436*f*r - 1421*f + 180))
print("7436 f r - 1421 f + 180 =", expr)
p5 = mpf('0.44392331348')
sst = (sqrt(9+48/p5)-5)/8
print("s*", sst, " floor", p5*(1+sst)/(1+16*sst), " (A: .06065760435)")
p99 = mpf('0.99')*p5; s99 = (sqrt(9+48/p99)-5)/8
print("floor at 99%", p99*(1+s99)/(1+16*s99), " vs 1.01*.02969309008 =", mpf('1.01')*mpf('0.02969309008393'))
# five-mass series
S = [64,0,84,0,2]; Dc = [0,64,0,11,0]; xs = [mpf('0.5'),1,2,4,8]
def a(n):
    return (-1)**n*factorial(n)**2*sum((S[i]+(2*n+1)*Dc[i])*xs[i]**(1-n) for i in range(5))/(factorial(2*n+1)*n*(n-1)*(2*n+3))
def Aser(Q, nmax=120): return sum(a(n)*Q**n for n in range(2,nmax))
Bst = 8*log(2)/3
for k, Q in ((mpf('0.5'), mpf('0.25')), (mpf('0.25'), mpf(1)/16)):
    print("p(%s) from series with B=B*" % k, (Aser(4*Q) - 4*Aser(Q))/Bst)

print("== 4. Content row: large-Q limit and B ==")
def J3(t): return quad(lambda tau: exp(-t*tau)/tau**3, [1, inf])
lim = 2*((4*J3(mpf('1e-8')) + J3(mpf('0.224712754'))) - 3*J3(mpf('1e-10')) - 2*1*J3(0))
print("Q A(Q) limit", lim, " (A: -.323763)")
print("B* = 8 ln2/3 =", Bst)

print("== 5. Scale checks ==")
MP = mpf('1.220890e19'); B = mpf('1.848392')
Lam = MP*sqrt(2*pi/B); print("cutoff GeV", Lam, " (A: 2.251e19)")
alpha = 2*pi/(7*log(Lam/mpf('0.2'))); print("alpha_s one loop", alpha, " (A: .01944)")
print("needed c for 69.0% reduction", mpf('0.69')*pi/alpha, " (A: c>=111.5)")
H0 = mpf('67.4e3')/mpf('3.0856775814913673e22'); cl = mpf(299792458)
print("c H0/2pi", cl*H0/(2*pi), " (A: 1.0422e-10)")
print("particles per baryon at 474 eV", mpf('5.364')*mpf('938.272e6')/474, " (A: 1.06e7)")
M = mpf(10)**6; bb = mpf(1)/3; zz = bb*mpf('0.1')
print("offset shift", zz, " sd", sqrt((2-zz**2)/M), " radius", 2*sqrt(2*log(80)/M))
print("four complex scalars vs one two-state neutrino energy density ratio", mpf(8)/(mpf(7)/8*2))

print("== 6. Sensitivity of the counterexample to the contact smoothing d (R=4) ==")
R = mpf(4); L = log(R); lam = mpf(1)/2*mpf('1.5')*(pi/3)/L
for dd in ('0.01','0.05','0.1','0.2','0.5'):
    d = mpf(dd)
    v1, v4 = block(mpf(1)), block(R)
    h = abs(v4[1])**2 - abs(v1[1])**2; z = v4[0]*v4[1].conjugate() - v1[0]*v1[1].conjugate()
    print("d =", dd, " D =", (sqrt(h**2+4*abs(z)**2)+abs(h))/2)

print("== 7. Cosmology crossing and colour loop readouts ==")
from mpmath import ncdf
y = mpf('0.7210138631')
print("P(X(1/2)<0 | X(1)=y) =", ncdf(-y), " crossing", 2*ncdf(-y), " (A: .23545049, .47090099)")
for tr in (mpc(-1,2)/3, mpc(-1,-2)/3, mpc(-1,0)/3):
    print("Im[exp(i pi/3) tr U/3] =", (exp(1j*pi/3)*tr).imag)
