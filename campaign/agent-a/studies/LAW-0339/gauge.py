"""Transported final-site statistic, using both the block Gaussian and an independent covariance calculation."""
from records import D,arr
from itertools import product
import numpy as np
from scipy.linalg import eigvalsh,block_diag
w=np.exp(2j*np.pi/3)
I=np.eye(3,dtype=complex);Z=np.diag([1,w,w*w]);X=np.roll(I,1,axis=0)
def operators(L,b,U,mean):
    r=2*L+2;n=3*r+2;d=len(U[0])
    p=[0]
    for j in range(3):
        x=list(range(1+(2-j)*r,1+(3-j)*r))
        if b[j]:x[L],x[L+1]=x[L+1],x[L]
        p+=x
    p+=[n-1]
    M=np.kron(arr(D(p)),np.eye(d,dtype=complex))
    for j in range(n-1):
        M[-d:,j*d:j*d+d]=M[-d,j*d]*(U[(j-1)//r] if j else sum(U)/3*mean)
    return M
def test(M,d):
    A=M[:-d,:-d];H=-M[-d:,:-d]
    G=H@np.linalg.inv(A)
    T=G@G.conj().T/2
    e=np.linalg.eigvalsh(T)
    work=5*e.sum()/4
    z=1/np.prod(1+(.625-.5j)*e)
    # doubled real Gaussian, bra connected, ket isolated at the last event
    def real(B):return np.block([[B.real,-B.imag],[B.imag,B.real]])
    P=real(M);Q=real(block_diag(A,np.eye(d)))
    R=(P.T@P+Q.T@Q)/2;J=(P+P.T-Q-Q.T)/4
    zz=np.exp(-.5*(np.linalg.slogdet(R)[1]+np.log(1+1j*eigvalsh(J,R)).sum()))
    assert abs(z-zz)<1e-9
    return work,z
with open('gauge.dat','w') as f:
    for d,groups in [(3,[[I,Z,Z.conj()],[I,Z,X]]),(1,[[np.array([[j]]) for j in row] for row in ([1,1,1],[1,w,w*w])])]:
        for L,mean in product([0,1,2],[0,1]):
            gaps=[]
            for b in product([0,1],repeat=3):
                row=[]
                for j,U in enumerate(groups):
                    M=operators(L,b,U,mean)
                    J,z=test(M,d)
                    # simultaneous local basis change, including noncommuting frames
                    B=block_diag(*[(np.linalg.matrix_power(X,k%3)@np.linalg.matrix_power(Z,k%2) if d==3 else np.array([[w**(k%3)]])) for k in range(len(M)//d)])
                    JJ,zz=test(B@M@B.conj().T,d)
                    assert abs(J-JJ)+abs(z-zz)<1e-9
                    row.append((J,z))
                    print(d,L,mean,''.join(map(str,b)),j,'%.11g %.11g %.11g'%(J,z.real,z.imag),file=f)
                if d==3:assert abs(row[0][0]-row[1][0])<1e-9
                gaps.append(abs(abs(row[0][1])-abs(row[1][1])))
                if sum(b)==0:print('000',d,L,mean,*['%.9g %.9g'%(J,abs(z)) for J,z in row])
            print('max visibility gap',d,L,mean,'%.10g'%max(gaps))
