from cells import *
def measure(key,g,b=.25,mode='link'):
    H,A,B,G,C,V=pair(key,g,mode)
    d=len(cell(key)[0])
    E,Q,P=diag(H,d)
    p=gibbs(E,b)
    gap=E[:,None]-E[None,:]
    same=abs(gap)<1e-10
    # log mean of Gibbs probabilities times beta. Stable for tiny splittings.
    fac=-p[None,:]*np.expm1(-b*gap)/np.where(gap==0,1,gap)
    fac=np.where(gap==0,b*p[:,None],fac)
    assert np.allclose(fac,fac.T)
    def center(X):
        y=Q.T@X@Q
        return y-np.eye(len(E))*(p@y.diagonal())
    a,q,c=map(center,(A,G,C))
    odd=P[:,None]!=P[None,:]
    assert max(abs(a[~odd]).max(),abs(q[~odd]).max(),abs(c[odd]).max())<1e-9
    a[~odd]=q[~odd]=c[odd]=0
    w=fac*a*a
    D=support(key,b)
    sudden=p@np.diag(Q.T@B@Q)+4*D
    kt=sudden-w.sum()
    kpop=kt+w[same].sum()
    KtC=sudden-(fac*c*c).sum()
    deficit=(fac*c*c)[same].sum()
    var=p@(E-p@E)**2
    slope=p@((E-p@E)*c.diagonal())
    ks=KtC+b*slope**2/var
    work=lambda t:kt+(w*np.sinc(gap*t/(2*np.pi))**2).sum()
    cycle=lambda t:(4*w*np.sin(gap*t/2)**2*np.sinc(gap*t/(2*np.pi))**2).sum()
    # Gibbs inner product bound from Q=H_L-H_R.
    aa=w.sum();qq=(fac*q*q).sum();aq=(fac*a*q).sum()
    comm=Q.T@(V@G-G@V)@Q
    vv=(fac*comm**2).sum()
    def lower(t):
        return kt+max(0,abs(aq)-abs(g)*t*np.sqrt(aa*vv)/4)**2/qq
    def upper(t):
        return kt+(w*np.minimum(1.,4/np.maximum(1e-60,(gap*t)**2))).sum()
    tgrid=[1,100,1e4,1e6,1e8]
    for t in tgrid+[10]:
        assert lower(t)<=work(t)+1e-7 and work(t)<=upper(t)+1e-7
    print('case',key,mode,g,'D',D,'min opposite gap',abs(gap[odd]).min(),'unresolved',np.sum(same&odd)//2)
    print('sudden KT pop(resolution) common_T common_S common_pop',sudden,kt,kpop,KtC,ks,KtC+deficit)
    print('work',*[work(t) for t in tgrid])
    print('upper',*[upper(t) for t in tgrid])
    print('lapse susceptibility mixed response comm-norm lower1 lower100',qq,aq,np.sqrt(vv),lower(1),lower(100))
    # Extra lapse y multiplies each matter H, so d²H/dxdy is A_L+A_R.
    print('mixed Born full, uniform lapse variance',p@np.diag(Q.T@C@Q),p@np.diag(Q.T@C@Q)-aq,var)
    # Free energy of contact, irreversible cost of a sudden switch.
    e,u=eigh(H-g*V)
    df=-np.log(np.exp(-b*E).sum()/np.exp(-b*e).sum())/b
    won=g*(gibbs(e,b)@np.diag(u.T@V@u))
    woff=-g*(p@np.diag(Q.T@V@Q))
    assert min(won-df,woff+df)>-1e-8
    print('dF quench_on quench_off',df,won,woff)
    print('forecast at 10',work(10),cycle(10))
    return kt,kpop,work(1e4)
if __name__=='__main__':
    for key in models:
        z=measure(key,0)
        for g in (.1,.01,.001):
            y=measure(key,g)
            if key in ('U6','joint'):print('sign gate',z[1]>0 and y[0]<0)
            if key=='joint' and g==.1: print('time gate',y[2]<0)
    measure('U4',.01,mode='commute')
