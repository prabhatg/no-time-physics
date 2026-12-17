import numpy as np
from pathlib import Path
import sys
root=Path(sys.argv[1])
A=np.loadtxt(root/'rows')
assert A.shape==(256,153)
assert np.all(A[:,0]==np.arange(256)//128) and np.all(A[:,1]==np.arange(256)%128)
w=np.exp(A[:,2]-max(A[:,2]));w/=sum(w)
def fmt(r):
    return ' '.join('%.9g'%v for v in r)
def lag(z):
    return np.corrcoef(z[:-1],z[1:])[0,1]
def jack(z,w,n):
    x=z*w[:,None]
    v=(x.sum(0)-x.reshape(-1,n,z.shape[1]).sum(1))/(1-w.reshape(-1,n).sum(1)[:,None])
    return v.std(0)*np.sqrt(len(v)-1)
print('effective weights max coldshare',fmt([1/(w@w),w.max(),w[:128].sum()]))
obs=np.vstack([np.loadtxt(root/f'{h}.obs')[::3] for h in [0,1]])
for h in range(2):
    sl=slice(h*128,h*128+128)
    z=obs[sl]
    print(h,'accept P defect moves(pre+sample) maxwind lag1 P logdet gauge0',fmt([*z[:,1:4].mean(0),z[-1,4],np.max(abs(z[:,6::2])),lag(z[:,2]),lag(A[sl,2]),lag(A[sl,3])]))
    print('h',fmt(z[:,5::2].mean(0)),'err',fmt(jack(z[:,5::2],np.ones(128)/128,16)))
print('weighted h',fmt(w@obs[:,5::2]),'err',fmt(jack(obs[:,5::2],w,16)))
def score(name,X,pred,offset):
    mu=w@X
    left=w[:128]@X[:128]/sum(w[:128])
    right=w[128:]@X[128:]/sum(w[128:])
    sigma=np.stack([jack(X,w,n) for n in [16,32]])
    hi=np.maximum(*sigma)
    print(name,'t measured error16 error32 cold hot pure prediction discrepancy')
    for j,m in enumerate(mu):
        print(j+offset,fmt([m,*sigma[:,j],left[j],right[j],X[:,j].mean(),pred[j],(m-pred[j])/hi[j]]))
    for label,sl in [('early',slice(0,5-offset)),('other',slice(5-offset,-1)),('mid',slice(-1,None))]:
        diff=abs(mu-pred)/hi
        j=np.arange(len(mu))[sl][np.argmax(diff[sl])]
        print('peak',name,label,j+offset,'%.4f'%diff[j])
    return mu,sigma
parts=Path('poles.log').read_text().split('shell ')[1:]
gauge=A[:,3:81].reshape(256,2,13,3)
D=np.array([[1.,0,0],[0,1.,0],[0,0,1],[-.82,1.,0],[.82**2,-1.64,1.]])
for i,part in enumerate(parts):
    v=np.array([list(map(float,r.split()[4:])) for r in part.splitlines()[2:]])
    E,a,b,mass=v.T
    K=np.cosh(np.outer(12-np.arange(13),E))/np.sinh(12*E)*mass*np.tanh(6*E)
    pred=K@np.stack([a*a,a*b,b*b],axis=1)@D.T
    records=gauge[:,i//2]@D.T
    for j,k in enumerate(['AA','AB','BB','Ares','resres']):
        score('G%d%d'%(i//2,i%2)+k,records[:,:,j],pred[:,j],0)
weights=[
    ([.24,.461,.462],[.003126632201,.251765382151,.165672374732]),
    ([.19,.318,.319,.335],[.002426941835,.001280566086,.011093792044,.233349419470]),
    ([.118,.212,.271],[.000904644170,.001866522162,.166968286663])]
matter=A[:,81:].reshape(256,2,3,12)
for j,(x,g) in enumerate(weights):
    t=np.arange(1,13)[:,None]
    x=np.array(x)
    pred=((x**t+x**(24-t))/(1+x**24))@(np.array(g)*(1+x**12)/(x+x**11))
    score('C%d'%j,matter[:,:,j].mean(1),pred,1)
    d=matter[:,0,j]-matter[:,1,j]
    print('reflection difference max',j,'%.5f'%max(abs(w@d)/np.maximum(jack(d,w,16),jack(d,w,32))))
