from ensemble import *
from scipy.linalg import logm
from fractions import Fraction as F
# Classical hidden variables, opposite signs of a coupling with the same separate spectra.
for sign in [1,-1]:
    joints=[(x,y,F(5+3*sign*x*y,20)) for x,y in product((1,-1),repeat=2)]
    avg=lambda fn:sum(p*fn(x,y) for x,y,p in joints)
    a=lambda x:F(2+x,3)
    ratio=avg(lambda x,y:a(x)*a(y))/(avg(lambda x,y:a(x))*avg(lambda x,y:a(y)))
    print('classical sign, ratio and conditional zero work',sign,ratio,avg(lambda x,y:a(x)*int(y==1))/avg(lambda x,y:a(x)))
# Noncommuting hidden Hamiltonian. Local X conjugation on untouched spin proves single-source equivalence.
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
I=np.eye(2);C=np.log(3)*(I-Z)/4
records=[]
def atoms(H,G):
    e,u,p,z=eig(H);f,v,r,t=eig(G)
    P=(v.T@u)**2*p
    w=f[:,None]-e
    return np.array([np.sum(P*w**j) for j in range(5)])
for s in (1,-1):
    R=(np.eye(4)+.4*np.kron(X,X)+s*.4*np.kron(Y,Y).real)/4
    H=-.5*logm(R).real
    A=H+np.kron(C,I);B=H+np.kron(I,C);D=A+B-H
    z=[eig(h)[3] for h in (H,A,B,D)]
    records.append((H,A,B,atoms(H,A),atoms(H,B)))
    print('quantum sign, diagonal probabilities, ratio, conditional mean work',s,fmt([*R.diagonal(),np.exp(z[3]+z[0]-z[1]-z[2]),atoms(A,D)[1]]))
for i,Q in [(1,np.kron(I,X)),(2,np.kron(X,I))]:
    assert all(np.allclose(Q@records[0][k]@Q,records[1][k]) for k in [0,i])
    assert np.allclose(records[0][i+2],records[1][i+2])
# Equal forward/reverse trials for the Bennett score. Delta-method covariance from the discrete population.
def uncertainty(H,G):
    e,u,p,z=eig(H);f,v,r,t=eig(G)
    T=(v.T@u)**2
    fw=T*p;rv=T*r[:,None]
    x=2*(f[:,None]-e)+t-z
    a=expit(-x);b=expit(x)
    mean=(fw*a).sum()
    assert abs(mean-(rv*b).sum())<1e-10
    slope=((fw+rv)*a*b).sum()
    var=((fw*(a-mean)**2).sum()+(rv*(b-mean)**2).sum())/slope**2
    return np.array([t-z,switch(H,G)[2],var])
for q in (1,-1):
    w=W[ref]
    a,b=[uncertainty(chain(w,[s,0,0]),chain(w,[s,0,q])) for s in [0,1]]
    d=b[0]-a[0]
    print('right switch',q,'logcontrast forward N per each of 2, bidirectional N per each of 4',fmt([d,*((a[1:]+b[1:])*25/d**2)]))
# Same stationary weights, different bath mobility. Scalar cycle work can be matched with no geometry dependence.
for m in (1,2,4):
    U=np.loadtxt('mobile.dat');V=U[(U[:,3]==m)&(U[:,4]==1)]
    p=V[:,5]
    L=V[:,6]
    F=-L/2
    # Thermal classical source with a single energy equal to conditional free energy copies the entire geometry law
    assert max(abs(softmax(np.log(P0)-2*F)-p))<1e-10
    mean=P0@V[:,7]
    assert max(abs(softmax(np.log(P0)-2*mean)-P0))<1e-10
    print('mass, fixed mean, mean-matched count shift zero, physical shift',m,fmt([mean,(p-P0)@counts[:,1]]))
