"""Propagate the entire Gibbs ensemble. No transition filter in evolution."""
from cells import *
from scipy.integrate import solve_ivp
key='U4'
T,V,M,O=cell(key)
g=.1
def H(x):
    return sum(np.kron(A,B) for A,B in [(T/(1+x)+V*(1+x)+M,np.eye(len(T))),(np.eye(len(T)),T/(1-x)+V*(1-x)+M),(g*O,O)])
E,U=eigh(H(0))
rho=(U*gibbs(E))@U.T
def ramp(h,t,eps):
    def step(X,a,b):
        def f(s,y):
            op=H(a+(b-a)*s/t)
            Y=y.reshape(op.shape)
            return (-1j*(op@Y-Y@op)).ravel()
        y=solve_ivp(f,(0,t),X.astype(complex).ravel(),method='DOP853',rtol=eps,atol=eps*1e-2)
        assert y.success
        return y.y[:,-1].reshape(X.shape)
    out=step(rho,0,h);back=step(out,h,0)
    assert np.linalg.norm(np.linalg.eigvalsh(back)-np.linalg.eigvalsh(rho))<1e-9
    def value(x,Y):
        return 2*((np.trace(H(x)@Y)-np.trace(H(0)@rho)).real+2*support(key)*x*x/(1-x*x))/h**2
    assert abs(np.trace(back)-1)<1e-10
    return np.array([value(h,out),value(0,back)])
for h in [.002,.001]:
    u,v=[ramp(h,10,e) for e in [1e-10,2e-12]]
    print('h work cycle',h,*v,'solver difference',np.max(abs(u-v)))
    assert max(abs(u-v))<1e-6
    assert max(abs(v-[.207496087672,.018064521509]))<.001
