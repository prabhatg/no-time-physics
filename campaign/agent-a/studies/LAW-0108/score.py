"""Partial trace and clock observables. Keep the inactive, shifted and tagged devices separate."""
from guide import *
def states(N):
    j=np.arange(N)
    for name,c in [('sine',np.sin(pi*(j+1)/(N+1))),('box',np.ones(N)),('normal',np.exp(-((j-N//2)/(N/3))**2)),('ends',1.*((j==0)|(j==N-1)))]:
        yield name,c/np.linalg.norm(c)
def neg(r):
    a=r.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    return -np.minimum(np.linalg.eigvalsh(a),0).sum()
def bounds(c):
    C=c[1:]@c[:-1]
    b2=(1-c[2:]@c[:-2])/2
    assert b2<=2*(1-C)+1e-12
    return C,b2,sqrt(max(0,1-C*C))
def gram(U,active):
    # for all final k, before reference weighting
    W=np.stack([U[x,y:y+U.shape[1]-1] for x in range(2) for y in range(2)])
    return np.einsum('ikp,jkp->ijk',W,W.conj()),abs(W[:,:,0])**2,abs(W[:,:,-1])**2
def weight(c,active):
    return np.array([np.pad(c,(j,1-j)) for j in [active,active,0,0]])
def reduce(G,c,active):
    w=weight(c,active)
    return (G*(w[:,None]*w[None,:])).sum(axis=2)/4
def evaluate(e,b,L,Nmax,out,matrix):
    paths=np.load('u%d_%d_%d.npy'%(round(e*1000),b,L))
    R=Nmax//2
    U=paths[:,:,2]
    k=np.arange(-R,R+3)
    E=np.array([F(b,m(x*e),B(b)+k*d) for x in range(2)])
    V=np.exp(-1j*E*T/h)[:,:,None]
    # additive rival copies y=0 dynamics, adds the y-only energy shift at x=0
    G,S,H=gram(U,0)
    _,_,M=gram(paths[:,:,1],0)
    P=np.stack([np.ones(Nmax+1),np.exp(-1j*(E[0,1:]-E[0,:-1])*T/h)])
    W=np.stack([U[x,:-1]*P[y,:,None] for x in range(2) for y in range(2)])
    GA=np.einsum('ikp,jkp->ijk',W,W.conj())
    GS=gram(V,0)[0]
    # same paths and clock phase at central reference for every n
    GI=G[:,:,R:R+1]
    for N in (1,3,9,17,33,65,129,257):
        if N>Nmax:continue
        for name,c in states(N):
            C,pas,act=bounds(c)
            full=np.pad(c,(R-N//2,R-N//2))
            for model,Q in [('static',GS),('guide',G),('additive',GA),('isolated',GI)]:
                for a0 in ([0,1] if model!='additive' else [0]):
                    w=weight(full,a0)
                    rho=reduce(Q,full,a0)
                    n=neg(rho)
                    assert abs(np.trace(rho)-1)<1e-7 and np.linalg.eigvalsh(rho)[0]>-1e-8
                    bound=min(.5,act if a0 else pas) if model!='isolated' else .5
                    if n>bound+1e-9:print("FAIL",e,b,L,N,name,model,a0,n,bound,C)
                    if model=='additive':assert n<1e-8
                    if model=='static' and e==.02 and b==10 and N==1 and not a0:assert abs(n-.5)<1e-9
                    tag=rho.copy();tag[0:2,2:]=0;tag[2:,0:2]=0
                    assert neg(tag)<1e-8
                    mid=np.min(np.sum(w*w*M,axis=1))
                    end=np.min(np.sum(w*w*S,axis=1))
                    if model=='isolated':
                        mid=M[:,R].min();end=S[:,R].min()
                    if model=='static':mid=0;end=1
                    wins=int(C>=.99 and n>=.2 and mid>=.9 and end>=.99)
                    head=[e,b,L,N,name,model,a0]
                    X=2*(rho[2,0]+rho[3,1]);Y=2*(rho[1,0]+rho[3,2])
                    out([*head,C,bound,n,mid,end,wins,X.real,X.imag,Y.real,Y.imag,4*abs(rho[2,0]),np.angle(rho[3,1]*rho[0,2]),np.trace(rho@rho).real,neg(tag)])
                    if name=='sine':
                        matrix([*head,*rho.flatten().view(float)])
if __name__=='__main__':
    f,w=save('scores','e b L N shape model shifted C bound negativity min_mid min_final passes Xre Xim Yre Yim Xgiven0 phase purity tagged')
    g,v=save('density','e b L N shape model shifted '+' '.join('r'+str(i)+a for i in range(16) for a in ('re','im')))
    for z in cases:evaluate(*z,w,v)
    f.close();g.close()
    r=np.genfromtxt('scores.csv',delimiter=',',names=True,dtype=None,encoding='utf-8')
    for model in np.unique(r['model']):
        t=r[r['model']==model]
        print(model,len(t),'passes',sum(t['passes']),'max N(C>=.99)',max(t['negativity'][t['C']>=.99]))
