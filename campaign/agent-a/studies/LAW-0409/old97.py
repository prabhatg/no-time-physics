import json,numpy as np
from scipy.optimize import root
from scipy.interpolate import CubicSpline
from numpy import pi,exp,sqrt,cos
data=json.load(open('inputs.json'))
c=data['NIST_2022'];d=data['NuFIT_6.0_IC19_NO']
m,dm=c['mu_e'];t,dt=c['tau_e']
e,de=c['me_kg'];p,dp=c['mpPlanck_kg'];a,da=c['alpha']
print('Coulomb/Newton',a*(p/e)**2,'conservative relative 3 sigma linear',3*(da/a+2*(dp/p+de/e)))
print('all |n|<=16 upper, |n|>=17 lower, tau bounds',16*(m+3*dm)+17,17*(m-3*dm)-18,t-3*dt,t+3*dt)
def stripe(l,y):
    h=np.arange(3)/3
    return sqrt(6*l)*sum(exp(-6*pi*l*(h+k-y)**2) for k in range(-6,7))
def fit(m,t):
    def f(z):
        w=stripe(*z)
        return np.log(w[1:]/w[0]/[m,t])
    r=root(f,[2.7,.59],tol=1.e-12)
    assert np.max(abs(f(r.x)))<1.e-10 and r.x[0]>0 and .5<r.x[1]<2/3
    return r.x
l,y=fit(m,t)
print('aspect and stripe',l,y,'normalized masses',stripe(l,y)/stripe(l,y)[0])
edges=[fit(m+i*3*dm,t+j*3*dt) for i in [-1,1] for j in [-1,1]]
print('3 sigma corners',np.min(edges,0),np.max(edges,0))
s12,s13=sqrt(d['s12'][0]),sqrt(d['s13'][0])
c12,c13=sqrt(1-s12**2),sqrt(1-s13**2)
z=np.array([-s12,c12,0])+1j*np.array([-c12*s13,-s12*s13,c13])
U=np.array([[c12*c13,s12*c13,s13],z/sqrt(2),z.conj()/sqrt(2)])
masses=sqrt([0,d['d21'][0],d['d31'][0]])
H=(U*masses)@U.conj().T
def factors(l): return exp(-pi*l/6),exp(-pi/(6*l))
X,Y=factors(l)
C=H.trace().real/3
B=(H[0,0].real-C)/Y
P=(2*H[1,0]+H[2,1])/(3*X)
Q=2*(H[1,0]-H[2,1])/(3*X*Y)
def matrix(l):
    X,Y=factors(l)
    A=np.diag(C+B*Y*cos(2*pi*np.arange(3)/3)).astype(complex)
    for j in range(3):
        k=(j+1)%3
        A[k,j]=X*(P+Q*Y*cos(2*pi*(j+.5)/3))
        A[j,k]=A[k,j].conjugate()
    return A
assert np.max(abs(H-matrix(l)))<1.e-14
print('C B P Q (eV)',C,B,P,Q,'link ratio',abs(H[2,1]/H[1,0]))
# Check projection by independent Fourier sums on an x,y grid.
def psi(x,y):
    return (6*l)**.25*np.stack([sum(exp(2j*pi*(j+3*k)*x-3*pi*l*(y-k-j/3)**2)
                 for k in range(-5,6)) for j in range(3)],axis=-1)
for n in [64,160]:
    ax=np.arange(n)/n
    x1,y1=ax[:,None],ax[None,:]
    f=psi(x1,y1).reshape(-1,3)
    g=cos(2*pi*y1)
    h=C+B*g+2*((P+Q*g)*exp(2j*pi*x1)).real
    chk=f.conj().T@(h.reshape(-1,1)*f)/n**2
    e1=psi(ax,y)
    err=max(np.max(abs(f.conj().T@f/n**2-np.eye(3))),np.max(abs(chk-H)),
            np.max(abs(e1.conj().T@e1/n-np.diag(stripe(l,y)))))
    print('overlap errors',n,err)
    assert err<1.e-11
print('singular masses',np.linalg.svd(chk,compute_uv=False))
for conj in (False,True):
    A=chk.conj() if conj else chk
    _,V=np.linalg.eigh(A)
    J=(V[0,0]*V[1,1]*V[0,1].conj()*V[1,0].conj()).imag
    print('conjugate',conj,'electron probabilities',abs(V[0])**2,'s23sq',abs(V[1,2])**2/(1-abs(V[0,2])**2),
          'J',J,'delta degrees',90 if J>0 else 270)
# LAW-0409 comparison to first ten archived lines, excluding propagation.
assert np.max(abs(abs(V[0])**2-[.67778865,.30026135,.02195]))<1e-8
assert abs(J+.03341828273807507)<1e-12
assert abs(abs(H[2,1]/H[1,0])-3.8164245998100217)<1e-10
