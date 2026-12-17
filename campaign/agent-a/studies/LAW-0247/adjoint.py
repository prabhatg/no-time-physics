"""Reverse sensitivity of the two signed hot residuals to f=(rho-3P)/T^4."""
from thermal import *
def response(m):
    R=Response(model,m)
    _,F,p,v,k,_=R.i
    H=History()
    X=H.f.x
    # Vary all interior values. Enforce the same initial slope at the match.
    b=CubicSpline(X,np.eye(len(X))[:,1:],bc_type=((1,np.zeros(len(X)-1)),'not-a-knot'))
    ib=b.antiderivative()
    def rhs(x,z,dual=False):
        y,w=z
        e,f,D=(a.item() for a in H.at(x))
        C=R.unit*(170*np.exp(x))**4
        h=hub(e*C,y,w)
        g=np.array([-w/h,(y-C*f)/h+3*w])
        if not dual:return D*g
        disc=2*(1+y)*h+w
        hZ=np.array([y/2-h*h,-h])/disc
        gh=np.array([w,C*f-y])/h**2
        J=D*(np.array([[0,-1/h],[1/h,3]])+np.outer(gh,hZ))
        df=b(x)
        de=3*ib(x)+df
        dD=(4*df+b(x,1)-(D-1)*(4*de-df))/(4*e-f)
        P=np.outer(g,dD)+D*np.outer(gh,C*de/disc)
        P[1]-=D*C*df/h
        return J,P
    def solve(fun,span,init):
        sol=solve_ivp(fun,span,init,rtol=2.e-11,atol=3e-17,dense_output=True,method='DOP853',max_step=.008)
        assert sol.success
        return sol
    z=solve(rhs,(xmax,0),[0,0])
    def dual(x,y):
        J,P=rhs(x,z.sol(x),True)
        W=y.reshape(2,-1)[:,:2]
        return np.c_[-W@J,-W@P].ravel()
    a=solve(dual,(0,xmax),np.c_[np.eye(2),np.zeros((2,len(X)-1))].ravel())
    K=a.y[:,-1].reshape(2,-1)[:,2:]/k
    q=(z.y[:,-1]-[F+p,v])/k
    return q,K,X[1:],R
def main():
    for m in [mfit,20]:
        q,K,x,R=response(m)
        out('m quadratures',m,*q)
        d=np.loadtxt('curve.csv',delimiter=',',skiprows=2)
        rival=d[:,3]-d[:,1]
        out('linear residual for 246 rival',*(q+K@rival))
        scale=eos(x)[:,1]*eos(x)[:,2]*smooth(x/.12)
        L=K*scale
        for low,hi in zip([170,350,700,1400,2800,5600],[350,700,1400,2800,5600,11000]):
            sel=(170*np.exp(x)>=low)&(170*np.exp(x)<hi)
            out('bin sum Y V absY absV',low,hi,*L[:,sel].sum(1),*abs(L[:,sel]).sum(1))
        for loc in [1.1,2.35,3.6]:
            delta=np.exp(-((x-loc)/.25)**2)*scale
            h=1.e-4
            def fun(u,c,width):return samples(u,c*0,width)+np.pad(c[:,:1]*delta,((0,0),(1,0)))
            H=History([[h,0],[-h,0]],fun=fun)
            end=move(R,H,np.zeros((2,2)),step=.006)
            diff=(end[:,0]-end[:,1])/(2*h*R.i[4])
            out('logT adjoint FD',loc,*(K@delta),*diff)
            assert np.linalg.norm(K@delta-diff)<.001*max(np.linalg.norm(diff),1)
if __name__=='__main__':main()
