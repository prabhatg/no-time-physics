"""Galerkin quantum cosmology with an even optical mode and conjugate flux states."""
import numpy as np
import csv
from membrane import T,X
from numpy.polynomial.legendre import leggauss
from functools import reduce
def k(*args):return reduce(np.kron,args)
def evolve(m,b,d=0,case='full'):
    l=np.arange(-b,b+1)
    t,w=leggauss(96)
    length=np.sqrt(2)-1
    x=1+(t+1)*length/2
    phi=np.cos(np.pi*np.outer((t+1)/2,np.arange(m)))
    phi[:,1:]*=2**.5
    if case=='fixed':x[:]=1
    def g(p):return phi.T@((w/2*x**p)[:,None]*phi)
    edges=np.ones(2*b)
    if case=='cut':edges[l[:-1]%4==3]=0
    if case=='locked':edges*=0
    wall=.42*np.diag((l%4!=0)*1.)-.38*(np.diag(edges,1)+np.diag(edges,-1))
    kin=-3/16*np.diag((np.arange(m)*np.pi/length)**2)
    kin+=0.0
    opt=np.array([[2,-np.sqrt(2),0],[-np.sqrt(2),2,-1],[0,-1,1]])
    G,R,A,F=np.eye(m),np.eye(len(l)),np.eye(2),np.eye(3)
    E=np.diag([0.,1.])
    H=k(kin,R,A,F)+k(g(2),np.diag(l/4+.125+d),A,F)+k(g(4/3),wall,A,F)
    H+=k(G,R,.53*E,F)+k(g(-2/3),R,.7*k(A,opt)+k(.32*X,np.diag([1,0,0])))
    start=np.zeros((m,len(l),2,3,3),complex)
    start[0,b,:,0,:]=[.5,.5,np.sqrt(.5)]
    start[0,b+4,:,0,:]=[.5j,-.5j,0]
    branches=[]
    for B in [0,1]:
        if B:
            H+=k(G,R,.83*A,F)+k(g(-2),R,.22*E,F)+k(g(-2/3),R,.24*A,np.diag([1,0,0]))
        e,U=np.linalg.eigh(H)
        coef=U.T@start.reshape(len(H),3)
        assert abs(abs(coef[:,0])**2-abs(coef[:,1])**2).max()<1e-12
        y=U@(np.exp(-1j*np.outer(e,T))[:,:,None]*coef[:,None,:]).reshape(len(H),-1)
        branches.append(y.reshape(m,len(l),2,3,len(T),3))
    a=np.stack(branches)/np.sqrt(2)
    def avg(r):return r.real.sum((0,1,2,3,4))
    p=abs(a)**2
    assert abs(avg(p)-1).max()<1e-10
    xa=a.conj()*np.flip(a,3)
    xa0=avg(xa)
    site=avg(p[:,:,:,:,2:])/2
    return np.stack([xa0,avg(a.conj()*np.flip(a,0)),site,avg(xa[:,:,:,:,2:])/2-xa0*site],-1)
if __name__=='__main__':
    with open('cavity.csv','w') as f:
        out=csv.writer(f,lineterminator="\n")
        out.writerow(['modes','limit','offset','case','T','state','XA','XB','site2','connected'])
        for m,b,d,c in [(4,18,0,z) for z in ['cut','locked','fixed','full']]+[(8,18,0,'full'),(8,24,0,'full'),(8,18,.25,'full'),(12,18,0,'full')]:
            r=evolve(m,b,d,c)
            for i,t in enumerate(T):
                for j,n in enumerate(['i','-i','sharp']):out.writerow([m,b,d,c,t,n,*r[i,j]])
            print(m,b,d,c,'max conjugate diff',np.max(abs(r[:,0]-r[:,1]),0),flush=True)
            if m==8 and b==18 and d==0:ref=r
            elif m>=8:print('change vs 8,18,0 full',abs(r-ref).max(), 'sharp',np.max(abs(r[:,2]-ref[:,2]),0))
