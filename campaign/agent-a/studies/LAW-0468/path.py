"""Follow downhill from the saddle, test each straight segment for excess energy."""
from stationary import *
from scipy.optimize import minimize
def trace(q,h,L):
    C=state(q,'C',h,L)
    B=state(q,'B',h,L)
    r,u,z,w,E=C
    D=lap(len(r),h)
    def fg(y):
        u,z=np.split(y,2)
        w=q/(4*pi*h*(u@u))
        a,b,*_=V(u,z,r)
        return energy(u,z,h,q),4*pi*h*np.r_[D@u+a-w*w*u,D@z+b]
    _,v=eigh(Hessian(C).toarray(),subset_by_index=[0,0])
    v=v[:,0]*np.sign(v[len(u)])
    p=np.r_[u,z]+.1*v
    points=[C]
    def save(y):
        u,z=np.split(y.copy(),2)
        points.append((r,u,z,0.,fg(y)[0]))
    save(p)
    res=minimize(fg,p,jac=True,method='L-BFGS-B',callback=save,options=dict(maxiter=3500,ftol=1e-13,maxls=80))
    points.append(B)
    def seg(a,b):
        x,t=a[1:3]
        def at(s):
            u=x+s*(b[1]-x)
            z=t+s*(b[2]-t)
            return (u@u)/(C[1]@C[1])*(energy(u,z,h,q)-E)
        D=Chebyshev.interpolate(lambda t:np.array([at(s) for s in t]),8,domain=(0,1))
        return max([at(0),at(1)]+[at(t.real) for t in D.deriv().roots() if abs(t.imag)<1e-6 and 0<t.real<1])
    out(q,h,'C to B excess straight',seg(C,B),'relaxed path passes',max(seg(a,b) for a,b in zip(points,points[1:]))<1e-7,'reaches B',abs(res.fun-B[-1])<1.e-4)
if __name__=='__main__':
    trace(10000,.1,32)
