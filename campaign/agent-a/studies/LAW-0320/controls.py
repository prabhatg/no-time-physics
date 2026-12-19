from common import *
host.rng=np.random.default_rng(320682)
def light_q(A,dt,eta):
    def get(q):
        seq=[]
        for a in A:
            _,L,M,*_=ops(len(a),q,2)
            seq.append((matrix(*coeff(a),q,.02,2),L,M))
        return run(seq,dt,eta)[0]
    return (get(.25)-get(0))/sum(A[-1])
def vertex(a,m,i,r):
    h=a[:-1];w=np.zeros_like(h);w[i:i+r]=h[i:i+r]
    T,L,M,D,_,_,b=opened(len(a))
    v=(np.r_[0,h]+np.r_[h,0])/2
    t=T.copy();t.data=-.5/np.sqrt(v[b]*v[b+1])
    return t+diags(m*M+.5*(D**2@h+(2*D+1)@w)),L,(D+1)@w/sum(w)
rows=[]
for b in (1,4,16):
    for j in range(6):
        s=[host.sample(6,b) for _ in range(3)]
        if any(x[1] is None for x in s):
            print('rejected',b,j);continue
        a=np.array([u[1][0] for u in s])
        M=np.array([u[0][0] for u in s]);dt=M[1:]/(48*a[:-1].sum(1))
        x=np.repeat(a,2,axis=1)/2
        d=host.rng.uniform(-.1,.1,a.shape)*a
        y=x.copy();y[:,::2]+=d;y[:,1::2]-=d
        assert np.allclose(y[:,::2]+y[:,1::2],a)
        u=light_q(x*4/3,dt*4/3,.98)
        v=light_q(y*4/3,dt*4/3,.98)
        z=light_q(x*4/3,dt*4/3,1)
        heavy=[]
        for m,i,r in [(1,3,5),(2,1,9)]:
            _,f=run([vertex(a,m,i,r) for a in x*2],dt*2)
            _,g=run([open_source(a,m,r) for a in x*2],dt*2)
            heavy.extend([sum(2*x[-1,i:i+r]),*f,*g])
        rows.append([b,j,*M,*u,*v,*z,*heavy])
save('controls.dat',rows)
A=np.array(rows)
print('cases range',len(A),A[:,2:5].min(),A[:,2:5].max())
for label,z in [('raw',A[:,5:]),('MAE',abs(A[:,5:11]-.003199)),('delta',np.column_stack([abs(A[:,7]-.003199)-abs(A[:,5]-.003199),A[:,10]-A[:,6],A[:,12]-A[:,14],A[:,17]-A[:,19]]))]:
    print(label,'mean',nums(z.mean(0)))
    print(label,'SE',nums(sem(z)))
# Two opposite unit hops on disjoint equal bonds. Off-diagonal of their joint superposition.
H,X,d=__import__('field').make(np.ones(7),.02)
psi=np.linalg.eigh(H)[1][:,0]
i,j=np.where((abs(X[:,None,0]-X[None,:,0])==1)&(abs(X[:,None,2]-X[None,:,2])==1)&(d[:,None]==d[None,:])&(np.sum(abs(X[:,None,:]-X[None,:,:]),2)==2))
assert len(i)>0 and abs(psi[i]@psi[j])>1e-8
print('coherence before shared independent',nums([psi[i]@psi[j]*np.exp(-x) for x in [0,0,2]]))
