"""Agent B, LAW-0208 review. Independent recomputation of the k = 5 lightest-mass ceilings (A: 53.96918 GeV exact induction,
127.66833 GeV with 99% induced), written from the stated inputs in budget.md only (not A's code).
Rows (a = 4 m^2, tower units, M_P = sqrt(B/2pi) = 1.22089e19 GeV):
  old tower (a,s,d) = (2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0): T = [(s-2d)b^5+5d b^3]/30, J = [(s-2d)b^3+6d b]/3;
  visible e, mu, tau (r = 1) and u,d,s,c,b,t (x3 colour, r = 4/9 or 1/9, masses .35,.35,.35,1.5,4.8,173 GeV), each a Dirac with
  two neutral complex partners: T = b^3/6, J = 2 r b (1 - b^2/3);   k new all-charged unit groups at M: T = b^3/6, J = 2 b.
Budget sum Int T dt <= B' = B - 1/3 (photon + neutral massless stress), charge z = sum Int J/t dt, optimal filter = full interval
[a, U] where J/(tT) = g. Ceiling: largest M with z = target, target Z = 4 pi 137.036 (exact) or .99 Z.
Integration in s = log(t/a) so that the 10^-45 electron thresholds are resolved. NUMERICAL (mpmath, 30 digits)."""
import mpmath as mp
mp.mp.dps=25
B=8*mp.log(2)/3; Bp=B-mp.mpf(1)/3; MPt=mp.sqrt(B/(2*mp.pi)); GeV=MPt/mp.mpf('1.22089e19')
Z=4*mp.pi*mp.mpf('137.036')
me=mp.mpf('0.51099895069e-3'); mmu=me*mp.mpf('206.7682830'); mtau=me*mp.mpf('3477.23')
tower=[(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)]
def oldTJ(s,d): return (lambda b:((s-2*d)*b**5+5*d*b**3)/30, lambda b:((s-2*d)*b**3+6*d*b)/3)
def neuTJ(r): return (lambda b:b**3/6, lambda b:2*r*b*(1-b*b/3))
def chTJ(r): return (lambda b:b**3/6, lambda b:2*r*b)
visible=[(me,1,1),(mmu,1,1),(mtau,1,1)]+[(mp.mpf(v),mp.mpf(w)/9,3) for v,w in [('.35',4),('.35',1),('.35',1),('1.5',4),('4.8',1),('173',4)]]
def rows(k,M):
    R=[(mp.mpf(a),n,)+oldTJ(s,d) for a,s,d,n in [(a,s,d,1) for a,s,d in tower]]
    R+=[(4*(m*GeV)**2,n)+neuTJ(r) for m,r,n in visible]
    R+=[(4*(M*GeV)**2,k)+chTJ(1)]
    return R
def endpoint(a,T,J,g):
    f=lambda s: J(mp.sqrt(-mp.expm1(-s)))/(a*mp.e**s*T(mp.sqrt(-mp.expm1(-s))))-g
    lo,hi=mp.log(mp.mpf('1e-28')),mp.log(mp.mpf(400))   # bisection in log s: f > 0 below the endpoint, < 0 above
    for _ in range(110):
        m=(lo+hi)/2
        if f(mp.e**m)>0: lo=m
        else: hi=m
    return mp.e**((lo+hi)/2)
def alloc(R,g):
    st=ch=0
    for a,n,T,J in R:
        S=endpoint(a,T,J,g); pts=[S*j/6 for j in range(7)]
        b=lambda s: mp.sqrt(-mp.expm1(-s))
        st+=n*mp.quad(lambda s: T(b(s))*a*mp.e**s,pts); ch+=n*mp.quad(lambda s: J(b(s)),pts)
    return st,ch
def z(k,M):
    R=rows(k,M)
    g=mp.findroot(lambda g: alloc(R,g)[0]-Bp,(mp.mpf(1),mp.mpf(128)),solver='bisect',tol=1e-22)
    return g,alloc(R,g)[1]
for k,frac,guess in [(5,1,'53.97'),(5,mp.mpf('.99'),'127.67')]:
    f=lambda L: z(k,mp.e**L)[1]-frac*Z
    L=mp.findroot(f,(mp.log(mp.mpf(guess))-mp.mpf('.01'),mp.log(mp.mpf(guess))+mp.mpf('.01')),solver='secant',tol=1e-18)
    g,zz=z(k,mp.e**L)
    print("k=%d, target %s Z: ceiling M = %s GeV, multiplier g = %s, z/Z at root = %s"%(k,mp.nstr(frac,3),mp.nstr(mp.e**L,9),mp.nstr(g,12),mp.nstr(zz/Z,12)))
