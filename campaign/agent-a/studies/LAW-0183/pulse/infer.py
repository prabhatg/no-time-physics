from pathlib import Path
from scipy.optimize import linprog
import numpy as np
lines=Path('../trace/score.log').read_text().splitlines()
M=np.loadtxt('t12.dat')
A=np.loadtxt('../trace/anchors.dat')
s=np.exp(A[:,0]-max(A[:,0]));s/=s.sum()
assert np.max(abs(A[:,1:]-M[:,::3]))<1e-9
D=np.array([[1,0,0],[0,1,0],[0,0,1],[-.82,1,0],[.82**2,-1.64,1.]])
def boxes(i):
    Y=(M[:,i*21:i*21+21].reshape(256,7,3)@D.T).reshape(256,-1)
    def err(n):
        y=s[:,None]*Y
        v=(y.sum(0)-y.reshape(-1,n,35).sum(1))/(1-s.reshape(-1,n).sum(1)[:,None])
        return v.std(0)*np.sqrt(len(v)-1)
    new=[]
    for name in ['AA','AB','BB','Ares','resres']:
        j=next(k for k,l in enumerate(lines) if l.startswith('G%d0%s '%(i,name)))
        new.append(np.array([list(map(float,l.split()[1:4])) for l in lines[j+1:j+14]]))
    m,a,b=np.stack(new,axis=1).reshape(-1,3).T
    return np.r_[m,s@Y],np.r_[np.maximum(a,b),np.maximum(err(16),err(32))]
def solve(i,e0,M,S,cap=2.99):
    spec=[(e,a,b) for e in [e0,*[e for e in np.arange(.4,2.5,.025) if e>e0+.005],3,4,4.71239,6,7.854,10]
          for a,b in [(0,1),(1,0),*[(1,u) for u in [.4,.66,.74,.77,.79,.80,.81,.82,.83,.84,.86,.88,.93,1.2]]]]
    if nuisance:spec.extend([(e,0.,1.) for e in [.015,.1,.2,.4,.6,.85,1.]])
    E,a,b=np.array(spec).T
    F=np.stack([a*a,a*b,b*b],1)@D.T
    def kernel(t):
        return np.cosh(np.outer(np.arange(t+1),E)[::-1])/np.sinh(t*E)
    k=np.vstack([kernel(12),kernel(6)])
    B=(k[:,None,:]*F.T[None,:,:]).reshape(-1,len(a))[:len(M)]
    V=2*a*a*np.sin(E)
    low=(E==e0)*B[0]
    Z=np.vstack([B/S[:,None],-B/S[:,None],-low,.1*B[0]-low])
    rhs=np.r_[M/S+cap,cap-M/S,-.1*M[0],0]
    for sign in [1,-1]:
        sol=linprog(sign*V,Z,rhs,method='highs')
        if not sol.success:
            print(i,len(M),e0,'no grid solution')
            return
        w=np.maximum(sol.x,0)
        d=max(abs(B@w-M)/S)
        assert d<cap+.0001 and low@w>=.09999*max(B[0]@w,M[0])
        print('star %d size %d low %.10g fraction %.8g max %.8g pulse %.10g'%(i,len(M),e0,low@w/(B[0]@w),d,V@w))
        for j in np.where(w>1e-12)[0]:
            print('mode %.15g %.6g %.6g %.15g'%(*spec[j],w[j]))
for nuisance in [False,True]:
 print("B-only lower modes allowed",nuisance)
 for i in range(2):
     E=-np.log([.462,.335,.271])
     lock=np.sqrt(E[i+1]**2-E[0]**2)
     m,sigma=boxes(i)
     for n in [65,100]:
         for e in [.15,lock,1.24*lock,2*np.arcsinh(np.sqrt(i+1)/2)]:
             solve(i,e,m[:n],sigma[:n])
