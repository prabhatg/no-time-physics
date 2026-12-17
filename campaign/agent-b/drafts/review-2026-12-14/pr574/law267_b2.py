# Agent B: arithmetic checks of LAW-0267 instability.md and README numbers
import mpmath as mp
G=mp.mpf('1555848.307'); M=mp.mpf('2.435e18'); f=mp.sqrt(mp.mpf('.938272')*M); m=mp.sqrt(32)*G**2/f
a,b,c,d=mp.mpf('1.501548'),mp.mpf('.247837'),mp.mpf('5.062376'),mp.mpf('1.501548')
tr=a+d; lam=(tr+mp.sqrt(tr**2-4))/2
print("A's return matrix at e=.5, k=.35m: det=%.6f trace=%.6f growing multiplier=%.4f"%(a*d-b*c,tr,lam))
fac=mp.mpf('.999')*(m/G)**4*mp.mpf('.349')**2*mp.mpf('.0006')/(2*mp.pi**2)
print("shell factor %.4e (A: >4.25e-15)"%fac)
for n in (24,48):
    S=mp.mpf('2.3')**n/2
    print("n=%d: vacuum estimate %.2f G^4 ; any-state (two endpoints) %.2f G^4"%(n,(S**2/4-mp.mpf(.5))*mp.mpf('4.25e-15'),(S/2-1)*mp.mpf('4.25e-15')))
print("smallest n with vacuum estimate > 1 G^4: %d ; any-state > 2 G^4: %d"%(
    next(n for n in range(1,80) if ((mp.mpf('2.3')**n/2)**2/4-.5)*mp.mpf('4.25e-15')>1),
    next(n for n in range(1,120) if ((mp.mpf('2.3')**n/2)/2-1)*mp.mpf('4.25e-15')>2)))
print("H0/m = %.5e (A: 6.33548e-11)"%(mp.sqrt(G**4/(3*M**2))/m))
gs=mp.mpf('106.75'); T=(30*G**4/(mp.pi**2*gs))**mp.mpf(.25)
print("full conversion of G^4 at g*=106.75: T = %.1f TeV (A: about 639)"%(T/1e3))
# rough present-day frequency of gravitational waves from fragmentation at k ~ .35 m (order of magnitude)
k=mp.mpf('.35')*m; rho14=G
f0=mp.mpf('4e10')*k/rho14
print("GW peak today ~ %.1e Hz (standard estimate f0 ~ 4e10 Hz * k/rho^(1/4); order of magnitude only)"%f0)
