"""Charged scale and two-loop gauge gates. No oscillation likelihood here."""
from flow import *
from scipy.special import ndtr,ndtri
from scipy.stats import qmc
from scipy.optimize import least_squares
# Antusch et al. 2510.01312 table 2; u,d,s,c,b,t, CKM, e,mu,tau
raw=np.array([[4.39,3.90,3.37],[.97,.87,.75],[1.93,1.72,1.50],[2.22,1.98,1.71],
 [.961,.844,.719],[.6462,.5838,.5138],[.22706,.22706,.22707],[4.486,4.560,4.650],
 [3.96,4.03,4.11],[1.139]*3,[2.8681,2.8508,2.7978],[6.0421,6.0056,5.8939],[1.0264,1.0201,1.0012]])
err=np.array([[.10,.09,.08],[.01]*3,[.03,.02,.02],[.04,.04,.03],[.008,.007,.006],
 [.0047,.0048,.0048],[.00082]*3,[.044,.045,.046],[.09]*3,[.023]*3,[.0039,.0054,.0072],
 [.0083,.0113,.0152],[.0014,.0019,.0026]])
units=10.**np.array([-6,-5,-4,-3,-2,0,0,-2,-3,0,-6,-4,-2])
def interp(M):
    assert 1e7<=M<=1e12
    return [units*np.array([np.interp(np.log10(M),[7,9,12],v) for v in data]) for data in (raw,err)]
def ckm(x):
    a,b,c,d=x[6:10]
    def R(i,j,t,p=0):
        q=np.eye(3,dtype=complex)
        q[i,i]=q[j,j]=np.cos(t)
        q[i,j]=np.sin(t)*np.exp(-1j*p)
        q[j,i]=-q[i,j].conjugate()
        return q
    return R(1,2,b)@R(0,2,c,d)@R(0,1,a)
