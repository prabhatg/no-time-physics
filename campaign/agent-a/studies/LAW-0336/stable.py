from tensor import *
from numpy.polynomial import Chebyshev as Cheb
def regular(n,L,d):
    R,raw=table(n,L,d)
    w=Cheb([.5,.5])
    c=pi/24
    out=[]
    errors=[]
    for i in range(d):
        V,U=[Cheb(A[:,i]) for A in raw]
        P,eps=divmod(U,w**2*(1-w)**2)
        A=V+(w*(5-7*w)*P+4*w*w*(1-w)*P.deriv())/(8*c)
        B,e=divmod(A,1-w)
        errors.append([abs(eps.coef).sum(),abs(e.coef).sum()])
        out.append(B)
    hv=ch.chebpts1(d)
    error=abs(ch.chebval(hv,[B(1) for B in out])*pi/c-R(32+32*hv)).max()
    print('boundary residuals',*['%.4g'%v for v in [*np.max(errors,axis=0),error]])
    assert error<1e-6 and np.max(errors)<1e-7
    return out
def regularized(out,N,densities):
    w=Cheb([.5,.5])
    t,a=GL(N)
    T=t[:,None]
    weight=a[:,None]*a*(1-T)*T**3
    z=pi/24*T**4*(1-t*t)**2
    R=np.stack([(B+4*w*B.deriv())(2*t*t-1) for B in out])
    obs=np.array([ch.chebval((q*t)**2/32-1,R).T for q in (0,1,2,4,8)])
    # Chebyshev variable is 2w-1, hence 2w d/dw is 4w d/d(2w-1).
    rows=[]
    for rho in densities:
        x=rho*z
        F=np.exp(-x)*(1-9*x+8*x*x-4*x**3/3)
        result=-4*rho**1.5/np.sqrt(6)*24*np.sum(weight*F*obs,axis=(1,2))
        rows.append(result/np.array([1,-.5,-2,-8,-32]))
    return np.array(rows)
if __name__=='__main__':
    ds=[1,16,256,4096,65536,262144,1048576]
    for j,params in enumerate([(16,14,13,256),(22,19,17,448),(28,22,16,640)]):
        print('resolution',*params)
        K=regular(*params[:3]);A=regularized(K,params[3],ds)
        for r,line in zip(ds,A):print(r,*['%.9g'%v for v in line])
        if j:print('max diff',abs(P-A).max())
        P=A
    np.savetxt('shear.dat',np.column_stack([ds,A]),fmt='%.10g')
