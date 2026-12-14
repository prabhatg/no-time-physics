"""Classical feedback of both winding phases on a neutral source."""
import numpy as np
from selection import U,d
from vacuum import L,D,pi
H=(U*np.sqrt([0,d['d21'][0],d['d31'][0]]))@U.conj().T
fx=np.exp(-pi*L/6);fy=np.exp(-pi/(6*L))
C=H.trace().real/3
B=(H[0,0].real-C)/fy*(1+4*pi*pi*L)
P=(2*H[1,0]+H[2,1])/(3*fx)*(1+4*pi*pi/L)
Q=2*(H[1,0]-H[2,1])/(3*fx*fy)*(1+4*pi*pi*(L+1/L))
axis=np.array(D['axes'])[:,0]
def solve(n,eta,q,descend=0):
    p,s,_=axis*q*[1,np.sqrt(2),np.sqrt(2)]
    R=L*np.exp(s)
    x,y=np.indices((n,n))*2*pi/n
    k=np.fft.fftfreq(n)*n
    m,r=np.meshgrid(k,k,indexing='ij')
    lap=4*pi*pi*np.exp(p)*(m*m/R+r*r*R)
    inverse=1/np.where(lap==0,1,lap);inverse[0,0]=0
    def convolve(a,h):
        return np.fft.ifft2(np.fft.fft2(a)*h).real
    u=np.zeros_like(x);v=np.zeros_like(y)
    def terms(u,v):
        z=np.exp(1j*(x+u));c=np.cos(y+v)
        j=C+B*c+2*(z*(P+Q*c)).real
        psi=convolve(j,1/(1+lap))
        a=-2*eta*psi*(z*(P+Q*c)).imag
        b=-eta*psi*(B+2*(z*Q).real)*np.sin(y+v)
        return a,b,psi,j
    for step in range(500):
        a,b,psi,j=terms(u,v)
        err=max(abs(convolve(u,lap)-a).max(),abs(convolve(v,lap)-b).max(),abs(convolve(psi,1+lap)-j).max())
        if err<2.e-10:break
        u=convolve(a,inverse);v=convolve(b,inverse)
    print('grid feedback q iter residual max u,v',n,eta,q,step,err,abs(u).max(),abs(v).max())
    if err>=1.e-7:
        from scipy.optimize import root
        def fun(Y):
            u,v=Y.reshape(2,n,n)
            a,b,_,_=terms(u,v)
            return np.array([u-convolve(a,inverse),v-convolve(b,inverse)]).ravel()
        sol=root(fun,np.zeros(2*n*n),method='krylov',options=dict(fatol=1.e-13,maxiter=100))
        u,v=sol.x.reshape(2,n,n)
        a,b,psi,j=terms(u,v)
        err=max(abs(convolve(u,lap)-a).max(),abs(convolve(v,lap)-b).max(),abs(convolve(psi,1+lap)-j).max())
        print('Newton recovery',sol.success,sol.nit,err,abs(u).max(),abs(v).max())
    assert err<1e-7
    if descend:
        from scipy.optimize import minimize
        def E(Y):
            h,k=convolve(Y.reshape(2,n,n),np.sqrt(inverse))
            a,b,psi,j=terms(h,k)
            return .5*(Y@Y-eta*np.sum(psi*j)),Y-convolve(np.array([a,b]),np.sqrt(inverse)).ravel()
        def scale(v):return convolve(v,np.sqrt(lap)).ravel()
        init=scale(np.array([u,v]))
        axis_v=descend/np.sqrt(2)*(scale(np.array([np.sin(x),np.sin(y)])))
        m0=minimize(E,init+.1*axis_v,method='L-BFGS-B',jac=True,options=dict(ftol=1e-15,gtol=1.e-11,maxiter=300))
        uv=convolve(m0.x.reshape(2,n,n),np.sqrt(inverse))
        sol=root(fun,uv.ravel(),method='krylov',options=dict(fatol=1.e-13,maxiter=100))
        u,v=sol.x.reshape(2,n,n)
        a,b,psi,j=terms(u,v)
        err=max(abs(convolve(u,lap)-a).max(),abs(convolve(v,lap)-b).max(),abs(convolve(psi,1+lap)-j).max())
        print('descend',descend,'dE', (E(scale(np.array([u,v])))[0]-E(init)[0])/n**2,
              'max residual',err,'mean',a.mean(),b.mean(),'amplitudes',abs(u).max(),abs(v).max())
    assert err<1e-7
    if q==0:
        # Second variation with the mediator minimized, precondition by the gradient norm.
        from scipy.sparse.linalg import LinearOperator,eigsh
        z=np.exp(1j*(x+u));c=np.cos(y+v);s=np.sin(y+v)
        A=-2*(z*(P+Q*c)).imag;Bv=-s*(B+2*(z*Q).real)
        A2=-2*(z*(P+Q*c)).real;B2=-c*(B+2*(z*Q).real);AB=2*s*(z*Q).imag
        def negative(Y):
            h,k=convolve(Y.reshape(2,n,n),np.sqrt(inverse))
            w=convolve(A*h+Bv*k,1/(1+lap))
            return eta*convolve(np.array([A*w+psi*(A2*h+AB*k),Bv*w+psi*(AB*h+B2*k)]),np.sqrt(inverse)).ravel()
        op=LinearOperator((2*n*n,2*n*n),negative,dtype=float)
        vec=np.random.default_rng(99).normal(size=2*n*n)
        top=eigsh(op,k=1,which="LA",tol=1.e-10,v0=vec,return_eigenvectors=False)[0] if eta else 0.
        print('minimum stiffness in gradient norm',1-top)
    F=np.fft.fft2(psi)/n**2*np.exp(-pi*(R*m*m+r*r/R)/6+p/2)
    A=np.zeros((3,3),complex)
    for j in range(3):
        a=F*np.exp(2j*pi*r*(j+m/2)/3)
        for l in range(3): A[l,j]=a[(m+j-l)%3==0].sum()
    assert abs(A-A.conj().T).max()<1e-10
    return A
def obs(M):
    t,u=np.linalg.eigh(M.conj().T@M)
    return np.r_[abs(u[0,2])**2,abs(u[0,1])**2/(1-abs(u[0,2])**2),t[1:]-t[0],t[0]]
if __name__=='__main__':
    print('sources',C,B,P,Q,'target',obs(H))
    for eta in (0,.1,1):
        A,M=[solve(n,eta,0.) for n in (32,64)]
        print('grids and fitted residual',abs(A-M).max(),abs(M-H).max(),'observables',obs(M))
        if eta==0:assert abs(M-H).max()<1.e-10
        for q in [.002,.001]:
            a,b=solve(64,eta,q),solve(64,eta,-q)
            print('direct slope',(obs(a)-obs(b))/(2*q),'paired curvature',2*(obs(.5*(a+b))-obs(M))/q**2)

    for sign in [-1,1]:
        for n in (32,64,128):
            M=solve(n,1,0.,sign)
            print('descent result',sign,n,obs(M))
