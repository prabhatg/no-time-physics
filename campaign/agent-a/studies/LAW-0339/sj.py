"""Contact comparison, distance and transport for the same smearing."""
import numpy as np
from itertools import product
from scipy.linalg import block_diag,hadamard
from records import D,arr,Q
from scaling import logz
def state(D):
    G=np.linalg.inv(D);H=(G+G.conj().T)/2;A=1j*(G-G.conj().T)
    eig,U=np.linalg.eigh(A)
    Y=(U*(abs(eig)/2))@U.conj().T
    F=H+1j*Y
    return np.linalg.det(F),Y,F
def transport(L,b,U,m):
    l=2*L+2;p=[0];d=len(U[0])
    for j in range(3):
        z=list(range(1+(2-j)*l,1+(3-j)*l))
        if b[j]:z[L],z[L+1]=z[L+1],z[L]
        p+=z
    p+=[len(p)]
    A=arr(D(p,m));M=np.kron(A,np.eye(d,dtype=complex))
    for j in range(len(p)-1):
        M[-d:,j*d:j*d+d]=A[-1,j]*(U[(j-1)//l] if j else sum(U)/3)
    return M,A
def main(out):
    t=np.exp(2j*np.pi/3);B=list(product((0,1),repeat=3));sign=np.array([1 if sum(b)%2 else -1 for b in B])
    I=np.eye(2);Z=1j*np.diag([1,-1]);X=1j*np.array([[0,1],[1,0]])
    groups={'flat':[np.ones((1,1))]*3,'flux':[np.array([[z]]) for z in (1,t,t*t)],'su2':[I,Z,X]}
    for m in (Q(1,16),Q(0),Q(1,15),Q(1,4)):
        block=[*range(8,-1,-1),11,10,9,*range(20,11,-1)]
        for n in (21,43,50,80):
            k=(n-1)//21
            p=block if n==21 else [t+n-1-21*(i+1) for i in range(k) for t in block]+list(range(n-2-21*k,-1,-1))+[n-1]
            A=arr(D(p,m));z,Y,F=state(A)
            assert abs(z)>=1-1e-8
            print('pole',m,n,'%.9g %.9g'%(abs(z),np.angle(z)),'nullity without contact',n-np.linalg.matrix_rank(F-np.eye(n),tol=1e-9))
        for a,b in [('025413','134052'),('410352','315024'),('50476213','46072513'),('56104732','52607413')]:
            z,w=[state(arr(D(list(map(int,p)),m)))[0] for p in [a,b]]
            h=z/w
            print('pair',m,a,'abs phase vis %.10g %.10g %.10g'%(abs(h),np.angle(h),2*abs(h)/(1+abs(h)**2)))
        for L in (0,1,2,4):
            rows=[];outcomes=[]
            for b in B:
                zlist=[]
                for name,U in groups.items():
                    M,A=transport(L,b,U,m)
                    z,Y,F=state(M)
                    d=len(U[0]);n=len(A)
                    W=block_diag(*[(np.linalg.matrix_power(X,i%2)@np.linalg.matrix_power(Z,i%3) if d==2 else np.array([[t**(i%3)]])) for i in range(n)])
                    zz=state(W@M@W.conj().T)[0]
                    assert abs(z-zz)<1e-8*max(1,abs(z))
                    zlist.append(z)
                    if name=='flat':
                        g=np.eye(n)[0]-np.eye(n)[-1]
                        var=(g@Y@g).real
                        res=1/sum(1/(2*L+3-2*j) for j in b)
                        if L==0 and sum(b)==0:factor=res/var
                        err=var*factor/res-1
                        rank0=n-np.linalg.matrix_rank(F-np.eye(n),tol=1e-9)
                        denom=.5+float(str(m).split('/')[0])/(int(str(m).split('/')[-1]) if '/' in str(m) else 1)
                        K=-denom*(A+A.T)/2
                        damp=(-denom+.5j)**n/np.linalg.det(K+.5j*np.eye(n))
                        graph=res/np.prod([4*(2*L+1) if j else (2*L+3) for j in b])
                        port=np.exp(logz(np.eye(n)-A)[0])
                        action=2*n+4*denom*(A.sum()-n)
                row=[zlist[0],damp,graph,zlist[1],zlist[2]]
                rows.append(row);outcomes.append(np.exp(1j*action)*np.array(row))
                print(m,L,''.join(map(str,b)),rank0,' '.join('%.11g'%x for x in [res,var,err,action,port.real,port.imag]+[x for w in row for x in (w.real,w.imag)]),file=out)
            T=np.array(rows)
            odd=np.prod(T**sign[:,None],axis=0)
            print('contrast',m,L,*['%.8g/%.8g'%(abs(q),np.angle(q)) for q in odd])
            print('gaps flux SU2','%.8g %.8g'%(max(abs(T[:,3]-T[:,0])),max(abs(T[:,4]-T[:,0]**2))))
            if L==0 and m==Q(1,16):
                for name,y in zip(['SJ','damp','tree','flux','su2'],np.array(outcomes).T):
                    y=y/np.linalg.norm(y)
                    e,o=[sum(y[sign==k]) for k in (-1,1)]
                    H=hadamard(8)/np.sqrt(8)
                    for tag in [0,.5,1]:
                        rho=tag*np.outer(y,y.conj())+(1-tag)*np.diag(abs(y)**2)
                        assert min(np.linalg.eigvalsh(rho))>-1e-10
                        p=np.diag(H@rho@H.T).real
                        assert min(p)>-1e-10 and abs(sum(p)-1)<1e-10
                        print('mixer',name,tag,'parityCross/8 %.8g'%(2*tag*(e*o.conjugate()).real/8),'p',*['%.8g'%x for x in p])
if __name__=='__main__':
    with open('sj.dat','w') as out:main(out)
