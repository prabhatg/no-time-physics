import numpy as np
from itertools import combinations
from math import acosh,exp,pi,log,sqrt
def ratio(m):return exp(-4*acosh(1+m*m/2))
m=.1
r=ratio(m)
def logdet(hol):
    n=hol.shape[0]
    P=np.roll(np.eye(4),1,axis=0)
    S=np.kron(P,np.eye(n,dtype=complex))
    S[:n,-n:]=hol
    K=(2+m*m)*np.eye(4*n)-S-S.conj().T
    assert np.linalg.eigvalsh(K)[0]>0
    return np.linalg.slogdet(K)[1]
def action(hol):
    n=hol.shape[0]
    return 2*(np.linalg.slogdet(np.eye(n)-r*hol)[1]-n*log(1-r))
for n in range(2,6):
    neutral=logdet(np.eye(n))
    for idx in range(11):
        theta=(np.arange(n)-(n-1)/2)*2*pi*idx/11
        U=np.diag(np.exp(1j*theta))
        assert abs(logdet(U)-neutral-action(U))<1e-10
    print('corner determinants',n,'pass')
for key,diag in [('unit',[1]*3),('embedded',[-1,-1,1]),('center',[np.exp(2j*pi/3)]*3)]:
    tr=sum(diag)
    print(key,'F %.9f %+.9fi Adj %.9f cost %.9f'%(tr.real/3,tr.imag/3,(abs(tr)**2-1)/8,action(np.diag(diag))))
for mass in [.4,.2,.1,.05,.01]:
    u=ratio(mass)
    print('m %.3f r %.10f SU3 F %.10f Adj %.10f gaps %.10f %.10f curvature %.10f'%(mass,u,u/3,u*u/8,-log(u/3),-log(u*u/8),u/(1-u)**2))
def integrate(n,M,power=1):
    grid=np.exp(2j*pi*np.arange(M)/M)
    out=np.zeros(5)
    zeta=np.meshgrid(*([grid]*(n-2)),indexing='ij')
    for u in grid:
        z=[u,*zeta]
        z.append(np.conj(np.prod(np.broadcast_arrays(*z),axis=0)))
        tr=sum(z)
        tr2=sum(v*v for v in z)
        prob=1.
        for a,b in combinations(z,2):prob=prob*abs(a-b)**2
        for a in z:prob=prob/abs(1-r*a)**(2*power)
        readings=[1,tr/n,(abs(tr)**2-1)/(n*n-1),(tr*tr+tr2)/(n*(n+1)),(tr*tr-tr2)/(n*(n-1))]
        out+=np.array([np.sum(prob*np.real(val)) for val in readings])
    return out[1:]/out[0]
print('n M F Adj Sym2 Alt2')
for n in (2,3,4):
    ref=np.array([r,r*r,r*r,1.] if n==2 else [r/n,r*r/(n*n-1),2*r*r/(n*(n+1)),r/n if n==3 else 0])
    for M in (64,128):
        result=integrate(n,M)
        print(n,M,' '.join('%.11f'%(0 if abs(x)<1e-12 else x) for x in result))
        if M==128: assert max(abs(result-ref))<1e-8
x=integrate(4,128,2)
print('two fields SU4',' '.join('%.11f'%v for v in x))
assert x[3]>.01
