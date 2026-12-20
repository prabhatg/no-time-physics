import mpmath as mp
mp.mp.dps=40
pi=mp.pi; al=pi/24; j=1/(2*pi*mp.sqrt(6)); c=mp.sqrt(6)/(2*pi); g=mp.euler
C=3*g/2-1-mp.log(4)-mp.log(al)/2
def w(n): return pi*mp.gamma(mp.mpf(n+2)/2)/(2*al**(mp.mpf(n+2)/2)*4**n*mp.factorial(n)*mp.factorial(n+1))
def F(y,N=40):
    s=0
    for n in range(N):
        s+=w(n)*y**n*(mp.log(y)/2+(mp.digamma(mp.mpf(n+2)/2)-mp.log(al))/4-mp.log(2)-(mp.digamma(n+1)+mp.digamma(n+2))/2)
    return 1+j*y*s
print("== 1. Massive link pole: solve z + F(eta z) = 0 near A's z0")
print(" w0 =",mp.nstr(w(0),12),"(A: 12); 6j = c:",mp.nstr(6*j-c,5))
for eta in [mp.mpf('1e-9'),mp.mpf('1e-12')]:
    z0=-1+c*eta*(mp.log(eta)+C+1j*pi)
    z=mp.findroot(lambda z:z+F(eta*z),z0)
    print(" eta=%s: root %s, A's z0 %s, |diff|/eta = %s"%(mp.nstr(eta,3),mp.nstr(z,14),mp.nstr(z0,14),mp.nstr(abs(z-z0)/eta,4)))
print("== 2. Growth rate: s = m^2 z, q = sqrt(s); Re q = (pi c/2) eta m = (sqrt6/4) m^3 l^2")
l=mp.mpf('5.387516667e-36'); cl=mp.mpf(299792458); hbarc=mp.mpf('1.973269804e-16')  # GeV m
age=mp.mpf('4.35e17')
for name,GeV in [("electron",'0.000510999'),("muon",'0.105658'),("proton",'0.938272'),("W boson",'80.37'),("top quark",'172.6')]:
    m=mp.mpf(GeV)/hbarc  # 1/m
    rate=mp.sqrt(6)/4*m**3*l**2*cl  # 1/s
    print(" %-9s growth %s /s, e-folding %s s, e-folds in cosmic age %s"%(name,mp.nstr(rate,3),mp.nstr(1/rate,3),mp.nstr(rate*age,3)))
print("== 3. Hidden excitation mass sqrt(6) hbar c / l_k")
for lk in ['1e-25','1e-19']:
    print(" l_k=%s m: %s GeV"%(lk,mp.nstr(mp.sqrt(6)*hbarc/mp.mpf(lk),4)))
print("== 4. Z_Y = 6/(3+M): 2 at M=0, 1.5 at M=1")
print("== 5. K positivity: Schur complement 6 - lambda^2 <b,T^-1 b> with int dmu/t")
a=mp.mpf(1)
mu=lambda f: mp.quad(lambda a: f(2*a)*a**2*(3-a)**2*mp.e**(-a)/3*2,[0,3,mp.inf])
print(" int dmu =",mp.nstr(mu(lambda t:1),12)," int dmu/t =",mp.nstr(mu(lambda t:1/t),12)," int dmu/t^2 =",mp.nstr(mu(lambda t:1/t**2),12))
for M in [0,1]:
    A=1+M; print(" M=%d: Schur complement 6 - (6/A)*1 = %s (>= 0, zero only at M=0)"%(M,mp.nstr(6-6/mp.mpf(A),6)))
