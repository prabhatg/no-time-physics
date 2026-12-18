"""Independent numerical diagonalization with the original cubic vertex."""
import numpy as np
from scipy.optimize import brentq
A=np.zeros((3,10,10))
for i,j in enumerate((1,4,7)):
    A[i,0,j]=A[i,0,j+1]=A[i,j,j+2]=.5
A=A-A.transpose(0,2,1)
mass=np.diag([4]+[6,2,7]*3)
parent=np.eye(10)[0]
rng=np.random.default_rng(290)
widths=[]
for n in np.vstack((np.eye(3),[1,1,1],[1,1,0],rng.normal(size=(500,3)))):
    n=n/np.linalg.norm(n)
    B=sum(x*a for x,a in zip(n,A))
    def solve(q):
        l,V=np.linalg.eigh(mass-2j*q*B)
        return np.sqrt(l+q*q),V
    q=brentq(lambda p:solve(p)[0][0]+p-2,.5,.6)
    E,V=solve(q)
    v=V[:,0]
    M=[v.conj()@(-4*q*a-1j*q*(B.T@a+a.T@B))@parent for a in A]
    vel=(q+(-1j*v.conj()@B@v).real)/E[0]
    bright=q*np.linalg.norm(M)**2/(16*np.pi*E[0]*(1+vel))
    E,V=solve(.5)
    assert np.max(abs(E[1:3]-1.5))<1e-12
    Mt=[V[:,1:3].conj().T@(-2*a-.5j*(B.T@a+a.T@B))@parent for a in A]
    assert abs(np.linalg.norm(Mt)**2-2)<1e-12
    total=bright+1/(32*np.pi)
    assert .01520<total<.01532
    widths.append(total)
print('directions',len(widths),'min max mean incl special rays',*('%.9f'%x for x in [min(widths),max(widths),np.mean(widths)]))
