"""Local finite updates, direct frequency solve, absorbing walk and negative controls."""
import numpy as np
from numpy.linalg import inv,norm
from scipy.linalg import eigvalsh
I=np.eye(6)
h=.2
pairs=[(1,2),(2,5),(3,5),(1,5)]
v=np.array([0,-1,1,0,-1,1.])
def response(A,M,D,w):
    return inv(A-4*np.sin(w*h/2)**2/h**2*M-1j*np.sin(w*h)/h*D)
def moment(A,M,D):
    # Delta impulse at step zero. Remove only the identified lossless eigenspace.
    X=np.zeros_like(A); Y=X.copy()
    mi=inv(M/h**2+D/(2*h))
    r=mi@(2*M/h**2-A); t=mi@(-M/h**2+D/(2*h))
    P=I-np.outer(v,v)@M/4
    impulse=P@mi/h
    K=np.outer(v,v)/12;B=np.zeros_like(A)
    for n in range(1,60001):
        Z=r@X+t@Y
        if n==1:Z+=impulse
        Y,X=X,Z
        K+=h*(P@X); B+=n*h*h*(P@X)
    return K,B
def show(B):
    return ' '.join('%.9g'%(B[i,j]/B[1,2]) for i,j in pairs)
for change in [False,True]:
    A=np.outer(I[0],I[0]);M=I.copy()
    for i,j in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(1,4)]:
        A+=(4 if change and i==1 and j==4 else 1)*np.outer(I[i]-I[j],I[i]-I[j])
    if change: M[3,3]=7
    K=inv(A)
    W=np.diag(1/np.diag(A))
    P=I-W@A
    visit=np.zeros_like(A)
    for n in range(2000):visit=W+P@visit
    assert norm(K-visit)<1e-11 and h*h*max(eigvalsh(A,M))<4
    assert np.allclose(A@v,3*M@v)
    print('changed',change,'DC',*(K[i,j] for i,j in pairs))
    for two in (False,True):
        D=np.diag([1.,0,0,float(two),0,0])
        B=K@D@K
        print('two',two,'slope products / control',show(B))
        w=1e-5
        H=response(A,M,D,w)
        prod=K*np.angle(H)/w
        err=np.max(np.abs(prod/B-1))
        print('finite frequency within 1e-5',err<1e-5)
        assert err<1e-5
        if not two:
            assert np.allclose(B,1)
            assert np.max(abs(prod-1))<1e-5
            kt,bt=moment(A,M,D)
            print('projected impulse DC and slope pass',norm(K-kt)<1e-8,norm(B-bt)<1e-7)
            assert norm(K-kt)<1e-8 and norm(B-bt)<1e-7
        else:assert max(abs(B[i,j]/B[1,2]-1) for i,j in pairs)>.05
        for w in (.01,.005,.0025):
            z=response(A,M,D,w)
            U=z@(I[3]-I[5]); V=z@(I[3]+I[5])
            ratio=(np.vdot(U,D@U)/np.vdot(V,D@V)).real
            print('omega',w,'Pdiff/Psum %.8g'%ratio,'scaled %.8g'%(ratio if two else ratio/w**4))
        target=(49/872 if change else 25/461) if two else (16 if change else 1)
        assert abs((ratio if two else ratio/w**4)/target-1)<.002
    D=np.diag([1.,0,0,0,0,0])
    edge=I[1]-I[4]
    print('edge drain',show(K@(D+5*np.outer(edge,edge))@K))
    assert np.allclose(K@(D+A@A)@K,1+I)
    # Mechanical energy of a freely ringing network with a nonzero drive history
    Y=I[1];X=I[1]
    def E(X,Y):return .5*((X-Y)@M@(X-Y)/h**2+X@A@Y)
    initial=E(X,Y);heat=0
    for n in range(2000):
        Z=np.linalg.solve(M/h**2+D/(2*h),(2*M/h**2-A)@X+(-M/h**2+D/(2*h))@Y)
        u=(Z-Y)/(2*h);heat+=h*u@D@u
        Y,X=X,Z
    print('remaining and exported energy %.8g %.8g'%(E(X,Y),heat))
    assert abs(E(X,Y)+heat-initial)<1e-9
