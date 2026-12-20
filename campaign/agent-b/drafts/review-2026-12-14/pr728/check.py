import mpmath as mp
mp.mp.dps=30
print("== 1. Poisson-unbiased Laguerre identity: E[L_N^(1)(x)/(N+1)], N~Poisson(k tau^2), x=m^2/(4k) = 2 J1(m tau)/(m tau)")
for (m,tau,k) in [(1,1,1),(3,2,5),(0.5,4,2),(10,1,30)]:
    lam=k*tau**2; x=mp.mpf(m)**2/(4*k)
    E=mp.nsum(lambda n: mp.e**(-lam)*lam**n/mp.factorial(n)*mp.laguerre(n,1,x)/(n+1),[0,mp.inf])
    t=2*mp.besselj(1,m*tau)/(m*tau)
    print(" m=%s tau=%s kappa=%s: E[h_N] = %s, 2J1/(m tau) = %s"%(m,tau,k,mp.nstr(E,15),mp.nstr(t,15)))
print(" bound |h_n| <= e^(x/2): max over n<=200 at x=2.5:",mp.nstr(max(abs(mp.laguerre(n,1,2.5)/(n+1)) for n in range(201)),6),"vs",mp.nstr(mp.e**1.25,6))
print("== 2. Curvature couplings: BD continuum limit B phi -> box phi - R phi/2 (xi = 1/2); conformal xi = 1/6; gap 1/2 - 1/6 =",mp.mpf(1)/2-mp.mpf(1)/6)
print("== 3. Pulse noise: 1 mm shell at 1 m, D=1: k=1e-3, f=k^2/4, p=f((1+k)^2-1)/4, rel SD = sqrt(3/(2p)-1)")
k=mp.mpf('1e-3'); f=k**2/4; p=f*((1+k)**2-1)/4
print(" rel SD =",mp.nstr(mp.sqrt(3/(2*p)-1),8),"(A: 109,517); queries for 0.001 ~",mp.nstr((mp.sqrt(3/(2*p)-1)/mp.mpf('1e-3'))**2,3))
print("== 4. Site-variance cost (3/4) sum_j d_j over 12 bands, D0=1: (3/4) D_11^2 =",3*4**11//4)
