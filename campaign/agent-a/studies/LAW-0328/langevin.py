"""One constrained radial mode. Fixed slice data, then retarded signals."""
from source import *
from scipy.stats import sem
from scipy.constants import G as Newton,hbar
from scipy.integrate import quad
rng=np.random.default_rng(32804)
# Last column before the 60 bin totals is local packet pressure variance.
var=np.loadtxt('noise3000.dat')[:,9].mean()
N=4096
raw=rng.normal(0,np.sqrt(var),N)
X=raw/np.sqrt(var)
print('packet variance and conversion to central fractional pressure',var,.025/np.sqrt(var))
u=.6
f,a,A,B,I,m=fields(u)
p=a*(1+X);grad=-alpha*u*(1+X)
def balance(p,g):return p+u/2*(g+(1+p)*A*(1+3*p))
p0=balance(a,-alpha*u)
delta=1.5*u*A*a*a
exact=balance(p,grad)
lin=p0+X*(a+u/2*(-alpha*u+(4+6*a)*A*a))
residual=exact-lin
assert abs(residual-delta*X**2).max()<1e-14
assert abs(residual.mean()-delta)<5*sem(residual)
print('delta mean se linear mean shift SE negative fraction',delta,residual.mean(),sem(residual),lin.mean()-p0,sem(lin),np.mean(p<0))
# Solve d log N /du=A+B+BX on a regular radial grid from surface
U=np.linspace(1,0,101)
F=iv(lambda u,y:np.array([sum(fields(u)[2:4]),fields(u)[3]]),[np.log(np.sqrt(1-C)),0])(U)
assert abs(F[1]+fields(U)[4]).max()<1e-10
assert abs(np.exp(F[0])-fields(U)[5]).max()<1e-10
central=np.exp(F[0,-1]+X*F[1,-1])
T=1/np.log(1/np.exp(-2*central))
assert max(abs(T*central-.5))<1e-12
print('T*N, mean T times mean N, lapse SD',np.mean(T*central),T.mean()*central.mean(),central.std(ddof=1))
# Synthetic log-frequency differences, specified Gaussian calibration noise
sd=.003
y=X*F[1,-1]+rng.normal(0,sd,N)
def dev(v):return N*np.log(v)+y@y/v
v0=sd**2;v1=v0+F[1,-1]**2
print('AIC mean fixedNoise fittedNoise coherentEqualMarginal',dev(v0),dev(v1),dev(max(y@y/N,v0))+2,dev(v1))
np.savetxt('stochastic.dat',np.c_[X,residual,central,y],fmt='%.13g')
# Bell states and commuting stress measurements
P=np.eye(2)[::-1];J=np.eye(2)
q=(np.kron(P,J)+np.kron(J,P))/2
for sign in (1,-1):
    psi=np.array([0,1,sign,0])/np.sqrt(2)
    r=a*(np.eye(4)-q)
    z=psi@r@r@psi-(psi@r@psi)**2
    assert abs(z-a*a*(1+sign)/2)<1e-12
    print('sign pressureVariance noiseCorrection SDlogN commonMode angularShift',sign,z,1.5*u*A*z,fields(0)[4]*np.sqrt(max(0,z))/a,sign*u*a*B)
# Retarded local records on an oriented chain. An instantaneous shortcut
# copies the remote intervention into a differential, gauge-invariant reading.
for bit in [0,1]:
    record=np.zeros((12,9))
    record[0,0]=bit
    for t in range(1,12):
        record[t,1:]=record[t-1,:-1]
    assert max(record[:8,8])==0 and record[8,8]==bit
    print('bit before arrival, at arrival, shortcut ratio',bit,record[7,8],record[8,8],np.exp(-bit*I))
# Equal masses and parallel, collinear displacement superpositions
M=1e-14;L=450e-6;d=200e-6;t=2.
j=np.arange(2)
phase=Newton*M*M*t/hbar/(L+(j[:,None]-j)*d)
Y=np.exp(1j*phase)/2
phi=phase.trace()-phase[0,1]-phase[1,0]
con=2*abs(np.linalg.det(Y))
assert abs(con-abs(np.sin(phi/2)))<1e-13
print('path phase concurrence ideal CHSH',phi,con,2*np.sqrt(1+con**2))
