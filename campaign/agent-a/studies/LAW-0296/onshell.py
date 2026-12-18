"""Full one-loop on-shell lattice energy differences. Numerical, not intervals."""
from scipy.special import i0e,i1e,roots_legendre
from numpy import pi,sqrt,exp,cos,sum,log,expm1,arange,maximum
import numpy as np
e2=4*pi/137
def compute(m,p,N,L):
    # Gauss-Legendre for x=u², composite Gauss for log Schwinger t.
    u,wu=roots_legendre(N)
    u=(u+1)/2
    x=(u*u)[:,None]
    s=x*(1-x)
    z,wz=roots_legendre(12)
    t=exp((arange(-32,L,2)[:,None]+z+1).ravel())[None,:]
    weight=(wu*u)[:,None]*np.tile(wz,(L+32)//2)[None,:]*t*t
    I=i0e(2*t)
    Z=i1e(2*t)/(2*t)
    def kernels(W,mass,ferm):
        w=W
        v=-W-(mass/2 if ferm else 0)
        a=sqrt(1-2*s*w); b=sqrt(1-2*s*v)
        # 2(1-R)=2sw+4s² w²/(1+R)²
        delta=mass*(x*x if ferm else 1)+4*s*s*((w/(1+a))**2+(v/(1+b))**2)
        assert delta.min()>0
        y=2*t*a; z=2*t*b
        A=i0e(y); B=i0e(z)
        if not ferm:return 32*exp(-delta*t)*A*B*I*Z
        C=w*(1-(1-x)*w)/a
        D=v*(1-(1-x)*v)/b
        return exp(-delta*t)*I**2*(2*mass*A*B-4*(C*i1e(y)*B+D*i1e(z)*A))
    W=2*np.sin(p/2)**2
    vals=[]
    for ferm in (True,False):
        val=sum(weight*(kernels(W,m*m,ferm)-kernels(0,m*m,ferm)))
        vals.append(val/(4*W*(W+(m*m/2 if ferm else 0))))
    f,g=vals
    return np.array([f,g,2*e2*(f-g)])
for m in (.1,.03):
    for N,L in [(24,24),(48,32),(96,40),(160,50)]:
        r,q=[compute(m,p,N,L) for p in (.3,.6)]
        res=(q[2]-r[2])/2
        print('m N L',m,N,L,'F1 G1 r1 F2 G2 r2 residual',*('%.10f'%a for a in (*r,*q,res)))
        if N==160:
            assert max(abs(np.r_[r,q]-last))<1e-7 and abs(res)>1e-5
        last=np.r_[r,q]
# Near the origin compare log slope in the hierarchy p~m << 1
for m in (.02,.01,.005):
    r=compute(m,2*m,112,44)
    print('p=2m',m,*('%.7f'%v for v in r[:2]))
    if m<.02:
        print('slope F and G',*('%.6f'%v for v in ((r-old)*8*pi*pi/log(2))[:2]))
    old=r
for p in (.025,.0125,.00625):
    r=compute(p*p,p,144,58)
    print('m=p²',p,*('%.8f'%v for v in r[:2]))
    if p<.025: print('slope F G',*('%.6f'%v for v in ((r-old)*8*pi*pi/log(2))[:2]))
    old=r
