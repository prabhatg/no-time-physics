from latent import *
import latent
def modified(R):
    global ok
    ok=(R.sum(0)+R.sum(1))>0
    yield from fit(R)
latent.fit=modified
b=[]
for rep in range(72,120):
    a=test(rep)
    a[:,2]*=ok[a[:,:2].astype(int)].all(1)
    a[:,4:]=np.minimum(a[:,4:],1)
    b.append(a)
    print(rep,int(sum(a[:,2])),flush=True)
b=np.vstack(b)
score(b)
use=b[:,2]>0
rel2=(b[:,-1]/b[:,3]-1)**2*use
P=rel2.reshape(-1,64).sum(1)
Q=use.reshape(-1,64).sum(1)
ix=np.random.default_rng(187).integers(0,48,size=(5000,48))
print('bootstrap marginal 2.5%,50%,97.5%')
print('return',np.percentile(Q[ix].mean(1)/64,[2.5,50,97.5]))
print('RMS',np.percentile(np.sqrt(P[ix].sum(1)/Q[ix].sum(1)),[2.5,50,97.5]))
np.savetxt(sys.argv[2],b,fmt='%.9g')
