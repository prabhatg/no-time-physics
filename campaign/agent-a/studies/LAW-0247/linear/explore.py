"""Independent DOP853 response in Y rather than ψ. Calibration is shared."""
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.integrate import solve_ivp
r=np.loadtxt('../curve.csv',delimiter=',',skiprows=1)
e=34.50342350519143
b=(3*(2.435e27)**2*(.00543157422)**2/(4*e*170**4*1e36))**.5
a=b*(170/10000)**2
target=np.array([9.34352946794e-7,-3.65332766e-9])
for step in [.04,.01]:
    def evolve(l,r,z,F):
        sol=solve_ivp(lambda x,y:[y[1],F(x)-y[0]-1.5*y[1]/x],(l,r),z,
            rtol=1e-12,atol=1e-18,max_step=step,method="DOP853",dense_output=True)
        assert sol.success
        return sol.sol
    for col in [1,3]:
        f=CubicHermiteSpline(r[:,0],r[:,col],r[:,col+1])
        def g(x):return f(.5*np.log(b/x))/(4*e*x*x)
        sol=evolve(a,b,[0,0],g)
        def R(x):
            y,v=sol(x)
            q=1+3/(16*x*x)
            return x**.75*np.hypot(y-g(x)/q,(v+.75*y/x)/q**.5)
        gap=np.linalg.norm(sol(b)-target)/2.739456e-9
        print('step column Rsplit Rend disk_units',step,col,R(.625),R(b),gap)
        if col==1: assert R(b)>118e-6
    # Physical force jumps at each of the three switch points.
    z=[0,0]
    F=2e-5
    for l,h,w in zip([a,4,6,8],[4,6,8,b],[.2999268284866312,.3170482012206499,.38302497029271887,0]):
        z=evolve(l,h,z,lambda x:F)(h)
        F-=(2e-5-.5869782958233656/(4*e*b*b))*w
    print('step_endpoint',*z)
    assert np.linalg.norm(z-target)<1e-15
