"""Conditional unitary on four static branches. All thermal sectors summed exactly in binary64."""
from shells import *
from scipy.stats import binom

e=.02
def branches(q,occup,local=False):
    # Broadcast occupation counts for four distinct heat reservoirs.
    out=[]
    for bit in [0,1]:
        A,B=proper(.95-q*bit)
        for inner in [0,1]:
            m=0.
            for R,w in [(2,e if local or inner else 0),(2.5,occup[0]*.0005),(a,A),(6,occup[1]*.0005),
                        (8,occup[2]*.0005),(b,B),(14,occup[3]*.0005),(D,e if not (local or inner) else 0)]:
                m=m+w*S(R,m)-w**2/(2*R)
            out.append(m)
    return np.stack(out,axis=0).reshape(4,-1)
def density(E,P,t):
    u=np.exp(-1j*(E-E[:1])*t)/2
    return (u*P)@u.conj().T
def neg(r):
    assert abs(np.trace(r)-1)<1.e-10
    pt=r.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    return max(0.,-np.linalg.eigvalsh(pt)[0])
def heat(n,p,q,t):
    z=np.ogrid[tuple(slice(0,n+1) for _ in range(4))]
    prob=binom.pmf(np.arange(n+1),n,p)
    h=1
    for k in z:h=h*prob[k]
    E=branches(q,z)
    return density(E,h.ravel(),t)
def test():
    # Explicit diagonal integration over all bit strings at n=3.
    k=np.arange(4096)
    bit=(k[:,None]>>np.arange(12))%2
    count=bit.reshape(4096,4,3).sum(2).T
    prob=np.prod(np.where(bit,.1,.9),1)
    v=density(branches(.45,count),prob,1500)
    return max(abs(v-heat(3,.1,.45,1500)).ravel())
def run(q,w):
    true=branches(q,[0]*4)
    chi=(true[3]-true[2]-true[1]+true[0]).item()
    leading=e*S(D,M)*(rate(a,.95-q)-rate(a,.95))
    t=np.pi/leading
    meanfield=true.copy();meanfield[3]=true[2]+true[1]-true[0]
    exact=density(true,1,t)
    recorded=exact.copy();recorded[:2,2:]=0;recorded[2:,:2]=0
    cases=[('coherent',exact),('recorded',recorded),('additive',density(meanfield,1,t)),
           ('local',density(branches(q,[0]*4,True),1,t))]
    for p in [.1,.5]:cases.append(('thermal'+str(p),heat(32,p,q,t)))
    for tag,r in cases:
        print(q,tag,chi,leading,t,neg(r),np.trace(r@r).real,flush=True)
        w.writerow([q,tag,chi,leading,t,neg(r),np.trace(r@r).real,*r.real.ravel(),*r.imag.ravel()])
if __name__=='__main__':
    print('thermal audit',test())
    with open('coherence.csv','w') as file:
        w=writer(file,'q model mixed leading time negativity purity '+' '.join(k+str(i) for k in ['real','imag'] for i in range(16)))
        for q in [.05,.2,.45]:run(q,w)
