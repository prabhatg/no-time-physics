"""Estimate a mean bound on two source protocols. Impulse coefficients are exploratory."""
import numpy as np,sys
from flint import arb as Real,ctx
ctx.prec=128
from pathlib import Path
base=Path(sys.argv[1])
def certify(a,b,c,T=12):
    c=Real(c)/100
    def verify(lo,hi):
        t=Real((lo+hi)/2,(hi-lo)/2);x=(-t).exp()
        k1=(x+x**(T-1))/(1+x**T);k2=(x**2+x**(T-2))/(1+x**T)
        gap=(T*t/2).tanh()*t.sin()+c-a*k1+b*k2
        if gap>0:return 1
        assert hi-lo>1e-7
        m=(lo+hi)/2
        return verify(lo,m)+verify(m,hi)
    assert 2*a*Real(-8).exp()<c-1
    return verify(0,8)
A=np.array([np.loadtxt(base/f'8-12-{i}.magnet').reshape(-1,4,7) for i in [0,1]])
def stats(x):
    errors=[]
    for k in (16,32,64):
        w=x.reshape(-1,k).mean(1)
        errors.append(np.std(w,ddof=1)/np.sqrt(len(w)))
    return x.mean(),max(errors)
if __name__=="__main__":
    print('ray, polarisation, start, C0 C1 C2, C0 error, expLower err lower3, impulseLower err lower3')
    for r,(a,b,c) in enumerate([(8,10,108),(26,84,129)]):
        print('certified',a,b,c,certify(a,b,c))
        for j in range(2):
            for h,W in zip(['cold','hot','both'],[A[0],A[1],np.vstack(A)]):
                z,u,v=W[:,2*r+j,:3].T
                key=r,j,h
                d,e=stats(2*(u-v));m,n=stats(2*(a*u-b*v-c*z/100))
                print(*key,*['%.8g'%val for val in [z.mean(),u.mean(),v.mean(),stats(z)[1],d,e,d-3*e,m,n,m-3*n]])
