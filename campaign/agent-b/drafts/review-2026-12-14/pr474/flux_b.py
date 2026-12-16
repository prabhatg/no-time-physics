# Agent B: re-derive the LAW-0219 magnetic bounds from the stated inequalities (worst corners of the aperture).
import itertools, math
M3,M4,M5 = .04555698748,.03611542728,.03006122197      # tower moments (LAW-0215, checked in #467)
b=40; eta=math.asinh(.01); gmax=math.cosh(eta)
delta=(40*.01*1.01**2/4)**2/2
L3 = min((b*g)**2*T**4/(2*2880)-(b*g2)**4*T2**8/(24*3225600)-delta
         for T in (.99,1.01) for T2 in (.99,1.01) for g in (1,gmax) for g2 in (1,gmax))
print('L3 lower bound (independent worst corners)', round(L3,6), ' A: > .22547')
res=[]
for T in (.99,1.0,1.01):
    a3=M4*T**2/8; H=M5*T**4/(192*(1-T**2/48))
    Gmin=M3-a3; Gmax=M3-a3+H
    D40=min((a3*L3-2*H-M3*delta/3)/G for G in (Gmin,Gmax))
    D240=max(2*(a3+H)/G for G in (Gmin,Gmax))
    res.append((T,D40,D40-D240/36))
for T,d,c in res: print(' T=%.2f  resolved D(40) >= %.5f   contrast D(40)-D(240)/36 >= %.5f'%(T,d,c))
print('min resolved D(40) %.5f (A: >= .0140), min contrast %.5f (A: >= .00770)'%(min(r[1] for r in res),min(r[2] for r in res)))
print('with +-.001 reading errors the contrast loses at most .001*(1+1/36) = %.5f'%(.001*(1+1/36)))
# harmonic inequality 1-cos(6x) <= 36(1-cos x)
xs=[i*1e-4 for i in range(1,200000)]
# 1-cos6x = 2 sin^2(3x) = 2 sin^2(6*(x/2)) <= 2*36 sin^2(x/2) = 36(1-cos x), since |sin(n t)| <= n|sin t|
print('1-cos6x <= 36(1-cos x) on grid (sin^2 form, no cancellation):', all(2*math.sin(3*x)**2 <= 72*math.sin(x/2)**2*(1+1e-12) for x in xs))
print('SU(3) diag(e^{ip},e^{-ip},1) real trace/3 = (1+2cos p)/3, field transfer 2/3: d/d(cos) =', 2/3)
