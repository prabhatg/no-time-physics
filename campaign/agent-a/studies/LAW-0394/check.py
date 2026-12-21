"""Independent floating evaluation, arm orientations, offset and error sensitivity."""
import numpy as np
from scipy.linalg import solve_banded
from scipy.stats import chi2,norm
from scipy.optimize import brentq
M=np.loadtxt('holo.csv',delimiter=',')
f=M[:,0];sd=np.sqrt(M[:,-1]);y=M[:,3]/sd
L=39.06;d=.91;tp=5.391247e-44
x=2*np.pi*f*1e6*L/299792458
C=np.array([np.r_[0,.0287*(np.diff(f)<.005)],np.ones_like(f),np.r_[.0287*(np.diff(f)<.005),0]])
def solve(t):return solve_banded((1,1),C,t)
raw=y@solve(y)
print('raw chi2, nominal p %.9g %.7g'%(raw,chi2.sf(raw,len(y))))
def fit(t):
    t=t/sd
    w=solve(t)
    mu=w@y/(w@t);se=(w@t)**(-.5)
    def hi(k):
        return brentq(lambda v:(v-mu)/np.hypot(k*se,.1*v)-norm.ppf(.95),0,10)
    print('m se upper upper_rescaled %.8g %.8g %.8g %.8g'%(mu,se,hi(1),hi(np.sqrt(raw/len(y)))))
fit(L**2*tp/np.sqrt(np.pi)*np.sinc(x/np.pi)**2*(1-d/L))
u,w=np.polynomial.legendre.leggauss(26);u=(u+1)/2;w=w/2;v=w*np.cos(x[:,None]*(1-u))
cs=1/np.sqrt(3)
for label,D in [('coincident',np.zeros(2)),('opposite',np.array([1,-1])),('nominal',np.ones(2))]:
    b=0
    for i in range(2):
        for j in range(2):
            r=np.linalg.norm(D*d/(np.sqrt(2)*L)+u[:,None,None]*np.eye(2)[i]-u[None,:,None]*np.eye(2)[j],axis=-1)
            b+=(-1)**(i+j)*np.einsum('fi,fij,fj->f',v,np.sinc(x[:,None,None]/(np.pi*cs)*r),v)/(8*np.pi**2*cs)
    print(label,'peak kernel %.7g'%b.max())
    for ir in [1,x*x/(1+x*x)]:fit(L**2*tp*np.sqrt(8*np.pi)*b*ir)
