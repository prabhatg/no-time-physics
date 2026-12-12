"""Engineered finite-duration pulse including a timing ensemble and path tags."""
import numpy as np
from membrane import T,construct,expm_multiply
from numpy.polynomial.legendre import leggauss
import csv

b=28
H=construct(b)
initial=np.zeros((2,2*b+1,2,2,5,5))
for j in range(5):initial[:,b+j,:,:,0,j]=1/np.sqrt(8)
start=initial.reshape(-1,5)
U=expm_multiply(-1j*H,start,start=0,stop=T[-1],num=len(T))
y=U.reshape(len(T),2,2*b+1,2,2,5,5)
def gram(r):
    return U.conj().transpose(0,2,1)@r.reshape(U.shape)
q=y.copy()
q[:,:,:,:,:,[0,1,3,4]]=0
ops=np.stack([gram(r) for r in [np.flip(y,3),np.flip(y,4),q,np.flip(q,3)]])
D=start
powers=[]
for r in range(7):
    powers.append(start.T@D)
    D=H@D
powers=np.array(powers)
def pulse(sign,jitter):
    links=np.array([np.sqrt(35)/3,3/np.sqrt(2),3/np.sqrt(2),sign*np.sqrt(35)/3])
    h=np.diag([10/3,8/3,6,8/3,10/3])+np.diag(links,1)+np.diag(links,-1)
    e,u=np.linalg.eigh(h)
    assert max(abs(e-[0,1,4,5,8]))<1e-12
    t,w=leggauss(24)
    z=u@(u[0,:,None]*np.exp(-1j*np.outer(e,(1+t*jitter)*np.pi/2)))
    R=(z*(w/2))@z.conj().T
    goal=np.array([1,0,0,0,1j*sign])/np.sqrt(2)
    fidelity=(goal.conj()@R@goal).real
    if jitter==0:assert 1-fidelity<1e-12
    moments=np.einsum('mij,ji->m',powers,R).real
    print('sign jitter fidelity intermediate occupation work (end switch) moments',sign,jitter,fidelity,R.diagonal().real[1:4].sum(),moments[1]-10/3,moments)
    return R,moments
def read(R):
    z=np.einsum('mtij,ji->tm',ops,R).real
    z[:,3]-=z[:,2]*z[:,0]
    return z
with open('pulse.csv','w') as f:
    out=csv.writer(f,lineterminator="\n")
    out.writerow(['jitter','tag','sign','T','XA','XB','site2','connected'])
    for jt in [0,.05]:
        a,m=pulse(1,jt)
        c,n=pulse(-1,jt)
        print('moments discrepancy',abs(m-n))
        if jt==0:
            assert max(abs(m-n))<1e-9
            assert abs(read((a+c)/2)-read(np.diag([.5,0,0,0,.5]))).max()<1e-9
        for tag in [0,1]:
            def apply(r):return read(np.diag(r.diagonal()) if tag else r)
            z,v=apply(a),apply(c)
            for sign,vals in [(1,z),(-1,v)]:
                for t,row in zip(T,vals):out.writerow([jt,tag,sign,t,*row])
            diff=abs(z-v).max(0)
            print('jitter tag peak',jt,tag,diff)
            if tag:assert max(diff)<1e-9
            elif jt==0:main=diff
            else:print('fraction',diff/main)
