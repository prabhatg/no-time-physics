"""Exploratory exact finite drive of 0511 C at p=0, x polarization. One spin sector."""
import numpy as np
from scipy.linalg import eigh, schur, polar
from math import pi,sin,cos,sqrt
T=np.eye(2)
G=np.array([[0,-1j],[1j,0]])
X=np.array([[0.,1.],[1.,0.]])
r=.05
def model(p,middle=False):
    H=np.zeros((37,2,37,2),complex)
    H[0,:,0,:]=np.diag([.5,-.5])
    J=np.zeros_like(H)
    i=1
    for s in (-1,1):
        for j,U in enumerate([G]*3+[X*sin(p)-G*cos(p),-G,-G]):
            for k in range(i,i+3):
                H[k,:,k,:]=s*T
            for k,l,A in [(0,i,T),(i,i+1,U if middle else T),(i+1,i+2,T),(i+2,0,s*(T if middle else U))]:
                H[k,:,l,:]=H[l,:,k,:]=r*A
            if j==3:
                k,l,c=(i,i+1,1) if middle else (0,i+2,s)
                J[k,:,l,:]=J[l,:,k,:]=r*c*(X*cos(p)+G*sin(p))
            i+=3
    return H.reshape(74,74),J.reshape(74,74)
def transform(p):
    A=np.eye(74,dtype=complex).reshape(37,2,37,2)
    for i in (1,19):
        for j,U in enumerate([G]*3+[X*sin(p)-G*cos(p),-G,-G]):
            for k in [i+3*j+1,i+3*j+2]:
                A[k,:,k,:]=U
    return A.reshape(74,74)
for p in [.07,.75,-1.5]:
    L=transform(p)
    assert np.max(abs(L@model(p)[0]@L-model(p,True)[0]))<1.e-13
E,V=eigh(model(0)[0])
freq=E[37]-E[36]
j=abs(np.vdot(V[:,37],model(0)[1]@V[:,36]))
print('carrier %.10g end J %.10g'%(freq,j))
def experiment(moved,amp,offset,K):
    w=freq+amp*j*offset
    T=2*pi/w
    n=round(pi/(j*amp*T))
    H,J=model(0,moved)
    vals,v=eigh(H)
    J0=abs(np.vdot(v[:,37],J@v[:,36]))
    assert np.max(abs(vals-E))<1e-12
    U=np.eye(len(H),dtype=complex)
    for i in range(K):
        M=model(amp*sin(2*pi*(i+.5)/K),moved)[0]
        d,R=eigh(M,driver='evd')
        U=(R*np.exp(-1j*d*T/K))@(R.conj().T@U)
    assert np.linalg.norm(U.conj().T@U-np.eye(74))<1.e-11
    # Polar correction removes roundoff before 10^7 periods.
    L,R=schur(polar(U)[0],output='complex')
    final=R@(np.exp(1j*n*np.angle(np.diag(L)))*(R.conj().T@v[:,36]))
    P=abs(v.conj().T@final)**2
    assert abs(sum(P)-1)<1e-10
    leak=P[:36].sum()+P[38:].sum()
    work=(vals-vals[36])@P
    print(int(moved),'amp',amp,'offset',offset,'steps',K,'cycles',n,'J %.8g P %.7f leak %.7f work %.7f'%(J0,P[37],leak,work))
    return P[37]
for moved in [False,True]:
    for amp in [.0005,.005]:
        p=[experiment(moved,amp,0,k) for k in [64,128,256]]
        assert abs(p[2]-p[1])<.0004
        if amp==.0005:
            for det in (-1,1):
                experiment(moved,amp,det,128)
