from math import pi,sqrt,sin,exp,atan
from scipy.integrate import solve_ivp
M=5.4*.938272; P=.025; F=.092*5.4; hbar=6.582119569e-25
C=3.893794e-28/(1.782662e-24*M)
print('m D, naive, pi0 lifetime, pi+ to e lifetime, scaled EM m+, mu lifetime')
t0=64*pi**3*F**2*137**2*hbar/P**3
def charged(p,m):
    return hbar*8*pi/((1.16638e-5*.974)**2*2*F**2*p*m**2*(1-(m/p)**2)**2)
plus=sqrt(P**2+5.4**2*(.13957**2-.13498**2))
print(*['%.9g'%x for x in (M,C*4*pi/P**2,t0,charged(P,.000511),plus,charged(plus,.10566))])
def sig(v,a,L,tol,g):
    R=.5;k=M*v/(2*299792.458)
    # variable-phase with free scattering length a matched at R
    ini=pi/2 if a is None else -atan(k*a)
    def ode(r,y):
        return [M*g*g*P**2*exp(-P*r)/(16*pi*F**2*r*k)*sin(k*r+y[0])**2]
    s=solve_ivp(ode,[R,L/P],[ini],method='DOP853',atol=tol,rtol=tol,max_step=.25/P)
    assert s.success
    return C*2*pi*(sin(s.y[0,-1])/k)**2
print('v k/P a GeV^-1 sigma bare and with OPE cm^2/g')
for v in [30,1000,1450,1900]:
    for a in [0,5,-5,40,-40,None]:
        r=sig(v,a,28,1e-11,1.27)
        assert abs(r-sig(v,a,36,1e-12,1.27))<1e-6
        print(v, '%.8g'%(M*v/(2*299792.458*P)),a,'%.8g'%sig(v,a,28,1e-11,0),'%.8g'%r)
