"""B check of the four-event electric moments and fan/record visibilities."""
import mpmath as mp
mp.mp.dps=30
k=mp.mpf(1)/2; th=mp.pi/4
def P(x,y,z):return k*(-mp.sin(y)+18*mp.sin(z)+9*mp.sin(x+z-y))
# torus averages over y,z at fixed x, by exact trapezoid on a 64x64 grid (trig polynomial)
def avg(f,x,n=64):
    s=0
    for i in range(n):
        for j in range(n):s+=f(x,2*mp.pi*i/n,2*mp.pi*j/n)
    return s/n**2
for x in (mp.mpf('0.3'),mp.mpf('1.1')):
    m1=avg(lambda a,b,c:P(a,b,c),x);m2=avg(lambda a,b,c:P(a,b,c)**2,x);m3=avg(lambda a,b,c:P(a,b,c)**3,x)
    print('x',x,'m1',mp.nstr(m1,8),'m2',mp.nstr(m2,12),'(203k^2=',203*k**2,') m3/sin x',mp.nstr(m3/mp.sin(x),12),'(-243k^3=',-243*k**3,')')
# mean of e^{ix}: J1(2k sin 2th) e^{i delta}; check by direct flux sum: coefficients i^n J_n(k) e^{-i n delta - 2 i th n^2}
for delta in (mp.pi/2,-mp.pi/2):
    a=lambda n:(1j)**n*mp.besselj(n,k)*mp.exp(-1j*n*delta-2j*th*n**2)
    mean=mp.fsum(mp.conj(a(n+1))*a(n) for n in range(-40,40))
    m3=-243*k**3*mp.im(mean)
    print('delta',mp.nstr(delta,5),'<e^{ix}>',mp.nstr(mean,12),' J1(2k sin2th)=',mp.nstr(mp.besselj(1,2*k*mp.sin(2*th)),12),' third moment',mp.nstr(m3,12))
# U(1) fan loop W_q=|<psi|e^{iq phi}|psi>|^2, psi_n=i^n J_n(k) e^{-i th n^2}
def Wq(q):
    b=lambda n:(1j)**n*mp.besselj(n,k)*mp.exp(-1j*th*n**2)
    c=mp.fsum(mp.conj(b(n+q))*b(n) for n in range(-40,40))
    return abs(c)**2
for q in (1,2,4):
    W=Wq(q);V=6*W/(4+6*W)
    print('q',q,'W',mp.nstr(W,12),'Graf J_q(2k sin q th)^2',mp.nstr(mp.besselj(q,2*k*mp.sin(q*th))**2,12),'visibility',mp.nstr(V,10))
