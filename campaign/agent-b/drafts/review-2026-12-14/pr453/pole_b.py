# Independent check of the scattering/pole numbers in LAW-0209 scattering.md
from mpmath import mp, mpf, sqrt, log, digamma, euler, findroot
mp.dps = 30
def m_neg(s):
    k = sqrt(s)
    return -k - 2*(log(2*k) + digamma(1-1/k) + 2*euler)
print("m(-1.01) =", mp.nstr(m_neg(mpf('1.01')), 14), "(A: 399.4255807975)")
def bind(levels, b=385):
    # levels: list of (weight, t); root of m(-s) = b + 10(1+s) E[(t-4)/(t+s)], s>1
    f = lambda s: m_neg(s) - b - 10*(1+s)*sum(w*(t-4)/(t+s) for w,t in levels)
    lo, hi = mpf('1.0000001'), mpf('1.5')
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid) > 0: lo = mid
        else: hi = mid
    return (lo+hi)/2
for t,A in [(9,'1.0101108352'),(16,'1.0100061445'),(64,'1.0098979483'),(10000,'1.0098604138')]:
    s = bind([(1,t)]); print(f"t={t}: binding/B0 = {mp.nstr(s,11)}  (A: {A})  {'miss' if s>1.01 else 'pass'}")
mix=[(mpf(24)/55,9),(mpf(31)/55,64)]
print("mean y at E=2: single 16 ->", mp.nstr(mpf(12)/14,12), " mixture ->", mp.nstr(sum(w*mpf(t-4)/(t-2) for w,t in mix),12))
s = bind(mix); print("mixture binding/B0 =", mp.nstr(s,11), "(A: 1.0099897255)")
