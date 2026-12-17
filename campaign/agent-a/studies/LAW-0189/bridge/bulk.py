import numpy as np,shared
from scipy.sparse import csr_matrix
w=np.loadtxt('witness.txt',skiprows=1,dtype=int)
assert len(w)==36 and sum(w[:,3]==10)==35 and max(w[:,3])==11
print('witness past counts 10:35 11:1')
def scan(n,r):
    P,R=shared.get(4,n,r)
    h=(shared.volume(4)/n)**.25
    k=R.sum(0)
    if n<=512:
        j,q=w[(w[:,0]==n)&(w[:,1]==r)][0,2:4]
        assert k[j]==q
    S=np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    js=[];ids=[];values=[];rat=[]
    for j in np.where(k>=min(40,n//8))[0]:
        i=np.where(R[:,j])[0]
        A=np.column_stack([np.ones(len(i)),P[i]-P[j]])
        B=np.linalg.pinv(A)
        assert abs(B@A-np.eye(5)).max()<1e-9
        v=h*np.einsum('ai,abc->ibc',B[1:],S)-B[0,:,None,None]*S[0]
        delta=P[j,0]-np.linalg.norm(P[j,1:])
        bound=2*h/(delta*np.sqrt(len(i)))
        assert np.linalg.norm(v.transpose(1,0,2).reshape(2,-1),2)>=bound-1e-9
        rat.append((j,bound))
        js.append(2*j+np.tile([0,0,1,1],len(i)))
        ids.append(2*np.repeat(i,4)+np.tile([0,1,0,1],len(i)))
        values.append(v.flatten())
    if not js:return
    L=csr_matrix((np.concatenate(values),(np.concatenate(js),np.concatenate(ids))),shape=(2*n,2*n))
    u=np.random.default_rng([n,r,189]).normal(size=2*n)
    for K in [40,80,n//8]:
        if k.max()<K:continue
        C=L[np.repeat(k>=K,2)]
        row=np.sqrt(np.asarray(C.multiply(C.conj()).sum(1)).real.max())
        b=max(t for j,t in rat if k[j]>=K)
        g=C.conjugate().T
        x=u
        for _ in range(40):
            y=g@(C@x)
            x=y/np.linalg.norm(y)
        low=np.linalg.norm(C@x)
        yield K,int((k>=K).sum()),row,b,low
for n in (128,256,512,1024,2048):
    data=[list(scan(n,r)) for r in range(12 if n<=512 else 4)]
    for K in (40,80,n//8):
        a=np.array([z for hist in data for z in hist if z[0]==K])
        if not len(a):continue
        print('N',n,'K',K,'samples',len(a),'rows',int(a[:,1].sum()),'maxRow %.5f nullBound %.5f operatorLB %.5f..%.5f'%(
            a[:,2].max(),a[:,3].max(),a[:,4].min(),a[:,4].max()),'fail',int(sum(a[:,4]>1+1e-5)),flush=True)
