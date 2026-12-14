"""Independent sky, light-travel and matter readouts."""
from kernel import *
def shear(w,n):
    z,b=rule(n);z=z[:,None];phi=pi*np.arange(2*n)/n
    x,y=cos(phi),sin(phi)
    v=sqrt(1-z*z)
    U,V=2*smear(w)*sinc(w*v*x),-2*smear(w)*sinc(w*v*y)
    p=((z*x)**2-y*y)*U+((z*y)**2-x*x)*V
    l=2*z*x*y*(V-U)
    s=((z*x)**2+y*y)*U+((z*y)**2+x*x)*V
    return [b@t.mean(axis=1)/2 for t in [p*p+l*l,s*s]]
def run():
    f,row=table('shear','w n q tensor trace power hPlus fracRe fracIm')
    for n in [24,64]:
        for w in [0.,.4,.6]:
            t,s=shear(w,n)
            for q in (0.,.00001,.25):
                P=m*m*A*A*w**6/2*((1-q)*t+q*s)
                hplus=-(1-q)*8*smear(w)*w*w*m*A/1000
                frac=hplus*exp(.3j*w)*sinc(.3*w)
                row(w,n,q,t,s,P,hplus,frac.real,frac.imag)
    f.close()
    f,row=table('directions','w e case power momentumX meanCos hubMomentumRe hubMomentumIm plusClockA plusClockB delayRe delayIm forwardRe forwardIm backRe backIm')
    g,put=table('pairs','D w plus minus inferred direct')
    mu,b=rule(144)
    # Integrate over each signed half-link explicitly.
    u,d=rule(32);d=d/2;u=(u+1)/2
    for w in (.4,.6):
        I=exp(-1j*w*np.outer(mu,u))@d
        for e in (0.,.2):
            for name,a,c in [('off',0,0),('E',A,0),('H',0,A),('EH+',A,1j*A),('EH-',A,-1j*A)]:
                xp=(1-e)*a+c;xm=-(1+e)*a+c;X=-2*m/hub*c
                B=smear(w)*((1+e)*I*xp-(1-e)*I.conj()*xm)
                flux=m*m*w**6/2*(1-mu**2)**2*abs(B)**2
                P=b@flux/2;J=(mu*b)@flux/2
                hubP=-1j*w*hub*X
                y=(w*abs(xp)*sin(2*pi*u))**2
                dtau=-2*pi/w*(d@(y/(1+sqrt(1-y))))
                delay=2*xp*exp(1j*w)-X*(1+exp(2j*w))
                row(w,e,name,P,J,J/P if P else 0.,hubP.real,hubP.imag,*(gaps*dtau/.0001),delay.real,delay.imag,
                    B[-1].real,B[-1].imag,B[0].real,B[0].imag)
        for dist in (4,5):
            U=2*I.real*smear(w)*(1-mu**2)
            plus,minus=[b@(U**2*abs(1+sgn*exp(1j*w*mu*dist))**2)/2 for sgn in (1,-1)]
            put(dist,w,plus,minus,(plus-minus)/4,realspace(w,dist).imag/w**5)
    f.close();g.close()
if __name__=='__main__':run()
