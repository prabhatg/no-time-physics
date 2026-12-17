from heavy.rate import *
from scipy.special import roots_laguerre
from functools import lru_cache
def F(a):
    if a<.01:return sum(a**j/j for j in range(3,12))
    return -np.log1p(-a)-a-a*a/2
def per(T,p,m,al,reg=0):
    # Massive target Compton and gluon conversion inverse rates.
    z=np.sqrt((m/T)**2+reg*4*pi*al/3);b=2*(p/T)/z**2;u=4/b
    k=al*m*m*T*T/(8*pi*pi*p*f2)
    def c(t):
        a=t*b/(1+t*b)
        return 8*F(a)*np.exp(-.5*(t+z*z/t))
    def g(t):
        return 16*np.arccosh(np.sqrt(t/u))*np.exp(-t/2)
    def integrate(f,a):
        return quad(f,a,a+110+z,epsabs=1e-55,epsrel=3e-8)[0] if a<230 else 0.
    return k*np.array([integrate(c,0),integrate(g,u)])
def ratio(T,p):
    return (4*per(T,p,30000,alpha(T))+3*per(T,p,100000,alpha(T)))/H(T)
EW=(1.5*.033+.5*.010)/4
def L(T):return EW*T*1100**2/(2*pi*pi*f2)*components(1100/T).sum()
def light(T):
    # below threshold only, local hard windows, aq + ag into qqbar and gg
    U=alpha(T)**3/(4*pi*pi*f2)
    a=2*np.log(3)
    return U*T**3*1.202056903/pi**2*(54*(a-.75)/6+16*(6/24+3*(a-2*.5+11/96)/8))
def critical(l,g):
    f=lambda t:(gamma(t)+l*L(t)+g*light(t))/H(t)-1
    return brentq(f,2400,6500)
def say(tag,*x):print(tag,*['%.8g'%a for a in x])
if __name__=='__main__':
    x,w=roots_laguerre(128)
    print('T_GeV thermal_ratio integrated_absorption L_ratio local_hard_QCD_ratio')
    for T in [537000,190000,30000,10000,5000,3000,1100,500]:
        est=gamma(T)/H(T)
        test=np.array([ratio(T,t*T) for t in x if t<60])
        avg=((w*x*x)[:len(test)]@test).sum()/2
        say('thermal',T,est,avg,L(T)/H(T),light(T)/H(T))
        if T>=3000:assert abs(avg/est-1)<.01,(avg,est)
    for l,g in [(0,0),(1,0),(1,1),(1,3)]:
        t=critical(l,g)
        say('EW_lightmult_TD_gs_Neff',l,g,t,gstar(t)[1],4/7*(10.75/gstar(t)[1])**(4/3))
    print('T p/T Compton/H pair/H difference/H')
    for T in [537000,190000,30000,10000,5000]:
        for r in [4529.66/537000,4529.66/190000,4529.66/T,.1,1,3]:
            a=ratio(T,T*r)
            say('resolved',T,r,*a,a.sum()*(-np.expm1(-r)))
