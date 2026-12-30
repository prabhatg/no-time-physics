"""Overstreet et al., Science 375 (2022) Figs. 1,2. Independent SI approximation."""
from math import sqrt,hypot,asinh,pi,fsum,erfc
G=6.67430e-11
hbar=6.62607015e-34/(2*pi)
m=1.44316e-25 # 87Rb, kg
g=9.81; T=.82; B=.24
M=1.25; Ri=.068; Ro=.078; H=.030
D=.25 # peak matter path split in m
den=H*(Ro**2-Ri**2)/2
A=-G*M*m/hbar/den
def ant(x,r):
    return .5*(x*hypot(x,r)+r*r*asinh(x/r))
def V(x):
    b=x+H/2; a=x-H/2
    return A*((ant(b,Ro)-ant(a,Ro))-(ant(b,Ri)-ant(a,Ri)))
def grad(x):
    b=x+H/2; a=x-H/2
    return A*(hypot(b,Ro)-hypot(a,Ro)-hypot(b,Ri)+hypot(a,Ri))
def pair(x,d):
    return V(x+d/2)-V(x-d/2)
def calc(Rx,n=128,D=D,offset=0.):
    def f(i,sign):
        t=i*T/n
        d=D*(1-t/T)
        elapsed=sign*t
        top=Rx-.5*g*(elapsed-offset)**2 + D/(2*T)*(elapsed-t)
        mid=top-d/2
        def one(u):
            a=u+d/2; b=u-d/2
            return pair(u,d),d*(grad(a)+grad(b))/2,13/2*(pair(a,d/13)+pair(b,d/13)),grad(a)-grad(b)
        p=one(mid); q=one(mid-B)
        wt=(1 if i==0 or i==n else 4 if i%2 else 2)*T/(3*n)
        return [wt*(x-y) for x,y in zip(p,q)] + [wt*p[3]]
    total,mp,finite,slope,upper=[fsum(x) for x in zip(*(f(i,side) for side in (-1,1) for i in range(n+1)))]
    return total,mp,total-mp,total-finite,slope,upper
if __name__=='__main__':
    # Fig. 2C values quoted in text, in radians
    print('Rx a total midpoint residual residual4 dtotal/dRx dupper/dRx')
    for R,y,sig in [(.04,-.125,.024),(.09,-.182,.028)]:
        print('data',R,y,sig,'z',y/sig,'2sided',erfc(abs(y/sig)/sqrt(2)))
        for a in (0.,.1,.2,.3):
            coarse=calc(R,2048,offset=a)
            fine=calc(R,4096,offset=a)
            assert max(abs(x-y) for x,y in zip(coarse,fine))<1e-8
            print(R,a,*['%.7f'%x for x in fine])
            if a==0.:
                print('pull ignoring model error',(y-fine[3])/sig,'recoil',hbar*abs(fine[5]),'loss at 1 micron',.5*(fine[5]*1e-6)**2)
