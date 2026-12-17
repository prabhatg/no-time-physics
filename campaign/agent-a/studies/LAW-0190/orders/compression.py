import numpy as np,csv
from field import get,volume,intervals,smeared,extend,straight,inverse
n=512;e=.125;rho=n/volume(4);a=4*np.sqrt(e*rho/6)
rows=[]
for r in range(12):
    X,R=get(4,n,r)
    h=intervals(R);L=R&(h==0)
    U,_=straight(X)
    K=inverse(smeared(4,e,n)[h]*R*extend(L,U),a,rho)
    C=1j*(K.conj().T-K)
    w,V=np.linalg.eigh(C)
    ix=np.argsort(-abs(w));w=w[ix];V=V[:,ix]
    off=~(R|R.T|np.eye(n,dtype=bool))
    z=np.linalg.norm(C)
    for k in (106,318,512):
        if k<n:assert abs(w[k-1])-abs(w[k])>1e-10
        T=(V[:,:k]*w[:k])@V[:,:k].conj().T
        loss=abs(T[L]/C[L]-1)
        vals=[np.linalg.norm(T[off])/z,np.linalg.norm(T.diagonal())/z,np.sqrt(np.mean(loss**2)),loss.max()]
        if k==n:assert max(vals)<1e-10
        rows.append([r,k,*vals])
with open('compression.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('r rank space diagonal edgeRMS edgeMax'.split())
    for row in rows:out.writerow(['%.10g'%x for x in row])
for k in (106,318,512):
    y=np.array([z[2:] for z in rows if z[1]==k])
    print('rank',k,'mean leakage diagonal edgeRMS maximum edge',*['%.7g'%m for m in (*y[:,:3].mean(0),y[:,3].max())])
