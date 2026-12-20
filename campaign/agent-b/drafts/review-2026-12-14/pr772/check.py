import mpmath as mp
mp.mp.dps=30
print("1. Selection-stress model: K~Poisson(lam), p(K)=min(1,m/(K+1)), eps = mu n f(lam), lam ~ n^s")
print("   P = n d eps/dn - eps = mu s n lam f'; w = s lam f'/f; cs2 = s[lam f' + s lam(f' + lam f'')]/(f + s lam f')")
def p(k,m): return min(mp.mpf(1),mp.mpf(m)/(k+1))
def moments(lam,m,K=400):
    f=f1=f2=mp.mpf(0)
    for k in range(K):
        w=mp.e**(-lam)*lam**k/mp.factorial(k)
        f+=w*p(k,m); f1+=w*(p(k+1,m)-p(k,m)); f2+=w*(p(k+2,m)-2*p(k+1,m)+p(k,m))
    return f,f1,f2
def wcs(lam,m,s):
    f,f1,f2=moments(lam,m)
    w=s*lam*f1/f
    cs=s*(lam*f1+s*lam*(f1+lam*f2))/(f+s*lam*f1)
    return w,cs
m,lam=4,8
for s,lab in [(1,"s=1"),(-1,"s=-1"),(mp.mpf(-1)/4,"s=-1/m"),(0,"s=0")]:
    w,cs=wcs(lam,m,s); print("   m=4 lam=8 %-7s w=%s cs2=%s"%(lab,mp.nstr(w,4),mp.nstr(cs,4)))
print("2. Scan: is -1/m <= s <= 0 necessary and sufficient for 0<=cs2<=1 and |w|<=1 over lam in (0,200]?")
lams=[mp.mpf(x)/10 for x in range(1,10)]+list(range(1,60))+[80,120,200]
for m in (1,2,3,4,6):
    def ok(s):
        for L in lams:
            w,cs=wcs(mp.mpf(L),m,s)
            if not (cs>=-1e-20 and cs<=1+1e-20 and abs(w)<=1+1e-20 and 1+w>=-1e-20): return False
        return True
    grid=[mp.mpf(i)/(8*m) for i in range(-16,5)]
    good=[s for s in grid if ok(s)]
    print("   m=%d: passing s on grid step 1/(8m): from %s to %s (claim [-1/m,0] = [%s,0])"%(m,mp.nstr(min(good),4),mp.nstr(max(good),4),mp.nstr(-mp.mpf(1)/m,4)))
print("3. Clock bound: 32 round trips = 63 or 64 independent hops each at most 1/2 -> 2^-63 =",mp.nstr(mp.mpf(2)**-63,4))
