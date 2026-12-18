"""Response of a calibrated stellar template to vacuum-dependent growth."""
import numpy as np
from scipy.special import hyp2f1,erfc,roots_legendre,betainc,expit
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
import likelihood as lk
R=lk.R
b=3/52
waist=np.log(2)/2
def logL(o):
    return np.log((1+R)*o/(1-o))
ref=np.exp(logL(.7))
def growth(t,L):
    f=np.tanh(b*t*np.sqrt(L))**2
    return np.cbrt(f/L)*hyp2f1(1/3,5/6,11/6,f)
def fraction(t,L,A):
    return erfc(A/(np.sqrt(2)*growth(t,L)))
def calibrate(nu):
    A=nu*growth(3,ref)
    h=.00001
    dlog=(np.log(fraction(3+h,ref,A))-np.log(fraction(3-h,ref,A)))/(2*h)
    tau=1/(2/3+dlog)
    rate=lambda t:t*t*np.exp(-t/tau)*fraction(t,ref,A)
    assert rate(3)>rate(2.99) and rate(3)>rate(3.01)
    N=quad(rate,0,np.inf,epsabs=1e-12)[0]
    return A,tau,N
def prior(A,tau,moving,fine):
    step=.025 if fine else .05
    lim=26 if fine else 23
    v=np.arange(-lim,lim+step/2,step)
    L=np.exp(v[:,None])
    x,w=roots_legendre(128 if fine else 80)
    end=64 if fine else 52
    split=np.minimum(waist/(b*tau*np.sqrt(L)),end)
    raw=np.zeros_like(v)
    for left,right in [(0.,split),(split,end)]:
        q=left+(1+x)/2*(right-left)
        u=q*tau*b*np.sqrt(L)
        F=betainc(1/3,1/3,np.minimum(-np.expm1(-2*u),np.exp(-2*u)))**3
        Y=fraction(q*tau,L if moving else ref,A)
        raw+=np.sqrt(L[:,0])*(((right-left)/2*q**2*np.exp(-q)*F*Y)@w)
    # Smooth p(ln L), including dL. Overall tau^3 times common normalization cancels.
    f=CubicSpline(v,raw)
    c=f.antiderivative()
    norm=c(v[-1])
    med=brentq(lambda l:c(l)/norm-.5,-lim,lim)
    return f,norm,np.array([expit(med-np.log1p(R)),(c(logL(.75))-c(logL(.65)))/norm,np.exp(med)])
def data(fine):
    result=[]
    x,w=roots_legendre(920 if fine else 540)
    y=(x+1)/2
    E,D,*_=lk.solve(y/(1+R),0*y,True)
    for a,d,lo,hi in [(.15,.50,20,40),(.10,.60,15,45)]:
        lf=np.exp(lk.loss(E,D,6,2,lo,hi))
        m=a+(d-a)*y
        z=m*(1+R)
        e,r,*_=lk.solve(m,0*m,True)
        lb=np.exp(lk.loss(e,r,6,2,lo,hi))
        U=w@lb/2
        result.append((y,w/2,lf/U,z,w*(d-a)*(1+R)/2,lb/U))
    return result
def evaluate(model,boxes):
    f,norm,stats=model
    out=list(stats)
    def density(y):
        return f(logL(1-y))/(norm*y*(1-y))
    for y,w,lf,z,v,lb in boxes:
        p=density(z)
        mass=v@p
        out.extend([mass,np.log(v@(p*lb)/mass),np.log(w@(density(y)*lf))])
    return np.array(out)
def run(fine):
    boxes=data(fine)
    results={}
    for nu in [0,.5,1,2]:
        A,tau,N=calibrate(nu)
        if fine:print('nu A tau refHeat',nu,*['%.7f'%a for a in [A,tau,N]])
        for moving in [False,True]:
            if not moving and nu==0:continue
            tag=str(nu)+(' varying' if moving else ' frozen')
            results[tag]=evaluate(prior(A,tau,moving,fine),boxes)
            if nu==1 and moving:
                for a,label in [(A,'time2'),(A*2**(2/3),'both')]:
                    results[label]=evaluate(prior(a,tau*2,True,fine),boxes)
    return results
if __name__=='__main__':
    coarse=run(False)
    fine=run(True)
    print('nu mode omega50 window L50 [mass lnZboxed lnZfull] primary then wide')
    errs=[]
    for k,a in fine.items():
        print(k,*['%.7f'%v for v in a])
        errs.append(np.abs(a-coarse[k]))
    d=np.max(errs,axis=0)
    print('refinement',*['%.2e'%x for x in d])
    assert max(d[[0,1,2,3,6]])<.001 and max(d)<.002
    assert max(abs(fine['0 varying'][[0,1,5]]-[.9290126,.0673397,-1.433673]))<.001
    assert abs(4*fine['both'][2]/fine['1 varying'][2]-1)<.001
    # Cross-check integral identity for the dust growth mode via Heath's quadrature.
    for L in [.01,ref,10,200]:
        for t in [.1,3.,15.]:
            a=np.cbrt(np.sinh(b*np.sqrt(L)*t)**2/L)
            H=lambda x:np.sqrt(x**-3+L)
            D=2.5*H(a)*quad(lambda x:1/(x*H(x))**3,0,a,epsabs=1e-14,epsrel=1e-10,limit=200)[0]
            assert abs(growth(t,L)/D-1)<1e-7
    print('growth integral cross-check passed')
