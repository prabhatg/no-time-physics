from shared import *
from scipy.sparse import csr_matrix
import csv
def scatter(rows,weights,n):
    out=np.zeros((n,)+weights.shape[1:],dtype=weights.dtype)
    np.add.at(out,rows,weights)
    return out

def heights(R):
    # Topological order suffices. Successive deletion of all current minima.
    H=np.zeros(len(R),int)
    while True:
        m=H==0
        if not m.any(): return H
        H[m & ~R[m,:].any(0)]=H.max()+1

def affine(P,i,j,n,d,dout,h):
    # Optimistic coordinate-supplied valence construction; upper bound on available rows
    S=np.ones((2,1,1),complex) if d==2 else np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    s=d//2
    row=[];q=[];wave=[]
    ids=np.argsort(j)
    js=j[ids]
    for e in np.flatnonzero(np.bincount(j,minlength=n)>=d+1):
        start,end=np.searchsorted(js,[e,e+1])
        v=i[ids[start:end]]
        D=P[e]-P[v]
        A=np.column_stack((np.ones(len(v)),D))
        B=np.linalg.pinv(A)
        if abs(B@A-np.eye(d+1)).max()>1e-8:continue
        C=B[0,:,None,None]*S[0]+h[e]*np.einsum('ai,abc->ibc',B[1:],S)
        assert np.max(abs(np.einsum('iab,ij->jab',C,A)-np.concatenate([S[:1],h[e]*S])))<1e-8
        peak=np.linalg.norm(C.transpose(1,0,2).reshape(s,-1),2)**2
        # Split each input event equally between all destinations on the gauge connection.
        # Each receive row has norm ≤ 1, extendable by vacuum ports.
        q.append(1/(peak*dout[v].max()))
        row.append(peak)
        unit=np.zeros(s,complex);unit[0]=1
        if d==4:unit=np.ones(2)/np.sqrt(2)
        rhs=np.einsum('iab,b,i->a',C,unit,np.exp(1j*(D[:,0]-D[:,1])))
        wave.append((np.linalg.norm(unit-rhs)**2,h[e]**2))
    if not row: return [0,0.,0.,-1.]
    return [len(row),sum(q)/sum(dout>0),sum(np.array(row)>1)/len(row),.5*np.sqrt(sum(x for x,y in wave)/sum(y for x,y in wave))]

def solve(d,n,r):
    rng=np.random.default_rng([190,d,n,r])
    P,R=get(d,n,r)
    H=heights(R)
    i,j=np.nonzero(R & (H[:,None]+1==H))
    di=np.bincount(j,minlength=n);do=np.bincount(i,minlength=n)
    active=di>0; send=do>0
    assert np.array_equal(~active,H==1)
    q=(~active).astype(float)
    for lev in range(1,H.max()):
        at=H[i]==lev
        np.add.at(q,j[at],q[i[at]]/do[i[at]])
    assert min(q)>0 and abs(sum(q[~send])-sum(~active))<1e-7
    f=q[i]/do[i]
    recv=f/q[j]
    assert abs(scatter(j,recv,n)-active).max()<1e-12
    W=np.sqrt(recv/do[i])
    T=csr_matrix((W,(j,i)),shape=(n,n))
    star=csr_matrix((1/np.sqrt(di[j]*do[i]),(j,i)),shape=(n,n))
    A=csr_matrix((recv,(j,i)),shape=(n,n))
    assert abs((T@np.sqrt(q)-np.sqrt(q))[active]).max()<1e-10
    assert abs((T.T@np.sqrt(q)-np.sqrt(q))[send]).max()<1e-10
    # Explicit real passive couplers. Embed random mode in good input, use vacuum ancillas.
    def house(k):
        u=k.copy();u[0]-=1
        return np.eye(len(k))-2*np.outer(u,u)/(u@u) if u@u>0 else np.eye(len(k))
    for v in [do,di]:
        ok=np.argmax(v)
        k=(1/np.sqrt(do[i[i==ok]])) if v is do else np.sqrt(recv[j==ok])
        F=house(k)
        assert np.max(abs(F[:,0]-k))<1e-10 and np.max(abs(F.T@F-np.eye(len(k))))<1e-10
    theta=np.exp(1j*strength/2*(P[i,0]*P[j,1]-P[i,1]*P[j,0]))
    z=np.exp(2j*np.pi*rng.random(n))
    a=(rng.normal(size=n)+1j*rng.normal(size=n))*(~active)
    a/=np.linalg.norm(a)
    def pulse(field,input):
        x=input.copy()
        residual=0.
        for lev in range(1,H.max()):
            at=H[i]==lev
            out=H==lev+1
            y=x[i[at]]/np.sqrt(do[i[at]])*field[at]
            np.add.at(x,j[at],np.sqrt(recv[at])*y)
            loss=np.vdot(y,y).real-np.vdot(x[out],x[out]).real
            assert loss>-1e-12
            residual+=loss
        assert abs(np.linalg.norm(x[~send])**2+residual-np.linalg.norm(input)**2)<1e-10
        return x,residual
    x,loss=pulse(theta,a)
    flat,_=pulse(np.ones(len(i)),a)
    w,_=pulse(theta*z[j]*z[i].conj(),a*z)
    assert max(abs(w-z*x))<1e-9
    unit=np.zeros(n,complex);unit[~active]=1/np.sqrt(sum(~active))
    out,leak=pulse(theta,unit)
    assert pulse(np.ones(len(i)),unit)[1]<1e-10
    # small-sample full CAR
    if n==128 and r==0:
        G=csr_matrix((W*theta,(j,i)),shape=(n,n)).toarray()
        I=np.eye(n);K=np.linalg.inv(I-G)
        C=K+K.conj().T-I
        assert np.linalg.eigvalsh(C)[0]>-1e-10 and abs(C-(K@(I-G@G.conj().T)@K.conj().T)).max()<1e-10
        assert abs(K[~(R.T|np.eye(n,dtype=bool))]).max()<1e-10
    rho=(volume(d)/n)**(1/d)
    delta=P[i]-P[j]
    dt=P-A@P
    target=np.zeros(n);target[active]=1
    h=dt[:,0]*active
    qsum=sum(q[active])
    def err(v):
        return np.sqrt(np.sum(abs(v[active])**2*q[active])/qsum)
    b=[]
    for y in [-.7,0.,.7]:
        B=P.copy()
        B[:,0]=np.cosh(y)*P[:,0]-np.sinh(y)*P[:,1]
        B[:,1]=np.cosh(y)*P[:,1]-np.sinh(y)*P[:,0]
        assert np.array_equal(R,relation(B))
        dp=B-A@B
        b.append(np.sum(q[active]*dp[active,1])/np.sum(q[active]*dp[active,0]))
    def rays(f):
        return [f(u,sgn) for u in range(1,d) for sgn in ([1] if d==2 else [1,-1])]
    def wave(axis,sgn,k):
        v=np.exp(1j*k*(sgn*P[:,axis]-P[:,0]))
        return err(v-A@v)/(2*k*err(h))
    def rms(v):return np.sqrt(np.mean(np.square(v)))
    values={}
    for k in [1,2]:
        values['right'+str(k)]=rms(rays(lambda a,s:wave(a,s,k)))
        values['wrong'+str(k)]=rms(rays(lambda a,s:wave(a,-s,k)))
    def alias(axis,sgn,b):
        v=np.exp(1j*b*np.pi/rho*P[:,axis])
        return err(v-A@v)
    aliasval=min(min(rays(lambda a,s:alias(a,s,b))) for b in np.linspace(.6,1.4,17))
    aff=rms(rays(lambda a,s:err(h-s*dt[:,a])/err(h)))
    coord=affine(P,i,j,n,d,do,h)
    return dict(d=d,n=n,r=r,layers=H.max(),source=sum(~active),exit=sum(~send),edge=len(i),spare=len(i)-sum(send),sink=len(i)-sum(active),
          loss=loss,coherentLoss=leak,charge=np.linalg.norm(x-flat)/np.linalg.norm(flat),
          gauge=max(abs(w-z*x)),constant=err(target-A@np.ones(n)),star=np.sqrt(np.mean((star@np.ones(n)-1)[active]**2)),
          step=err(h),speedMinus=b[0],speed=b[1],speedPlus=b[2],affine=aff,**values,alias=aliasval,exactRows=coord[0],survival=coord[1],badRows=coord[2],exactWave=coord[3])
rows=[]
for d in D:
    for n in (*Ns,2048):
        a=[solve(d,n,r) for r in (reps if n!=2048 else range(4))]
        rows.extend(a)
        print('d N',d,n,' '.join(key+' %.6g'%np.median([row[key] for row in a]) for key in list(a[0])[3:]),flush=True)
        print('passes',sum(all(row['right'+str(k)]<.01 and abs(row['wrong'+str(k)]-1)<.01 for k in (1,2)) for row in a),'aliases',sum(row['alias']<.1 for row in a),'rephase_max %.2g'%max(row['gauge'] for row in a))
with open('walk.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0])
    w.writeheader()
    for row in rows:w.writerow({k:'%.12g'%v for k,v in row.items()})
