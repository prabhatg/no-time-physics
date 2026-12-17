"""Dependence of the earlier short kinetic pulse on the strong pressure."""
from scipy.optimize import brentq
from pressure import *
from scipy.integrate import solve_ivp
R=Response(model,mfit)
r,F,p,v,k,s=R.f
y=p
for j in range(6):y=p+k*(1+F+y)**.25
target=R.evolve(np.array([[y],[v]]),True,.04)
target[0]+=R.i[1]
C=np.array([[0,0],[0,.20],[0,-.10],[1,.30],[1,.4],[-1,.30]])
H=fluid(C)
start=move(R,H,np.tile(target,(1,len(C))),True)
density=H.at(xmax)[0]*1e16*R.unit
valid=[]
for c,d,z,err in zip(C,density,start.T,errors(H).T):
    def func(x,y):
        Y,V=y
        b=d*np.exp(6*x)
        h=hub(b,Y,V)
        return [-V/h,3*V+(Y+2*b)/h]
    I=solve_ivp(func,(0,.03),z,rtol=1e-13,atol=1e-17,method='DOP853',dense_output=True)
    if z[1]>=0:
        out('no initial negative V',*c,*z,err[3])
        continue
    L=brentq(lambda x:I.sol(x)[1],0,.03,xtol=1.e-16)
    y=I.sol(L)[0]
    W=np.array([solve_ivp(func,(L*t,0),[y,0],rtol=1e-13,atol=1e-17,method='DOP853').y[:,-1] for t in [.999,1,1.001]]).T
    ans=screen(R,fluid(np.tile(c,(3,1))),W)
    out('s q u_min error L Ystart cold_minus nominal plus',*c,err[3],max(err[:3]),L,y,*ans[3])
    assert abs(ans[3,1]-1)<.001
