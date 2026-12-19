from order import *
from scipy.special import gammaln
from scipy.optimize import brentq
def perm(n,g):
    u=np.sort(g.random(n));v=g.random(n)
    return np.triu(v[:,None]<v,1),np.maximum(abs(u-.5),abs(v-.5))
def perc(n,g):
    rows=[]
    for i in range(n):
        a=0
        for j in np.flatnonzero(g.random(i)<.05):
            a|=rows[j]|(1<<int(j))
        rows.append(a)
    return np.unpackbits(np.frombuffer(b''.join(a.to_bytes((n+7)//8,'little') for a in rows),np.uint8),bitorder='little').reshape(n,-1)[:,:n].T.astype(bool)
def thin(C,xi,U,t,scale=1.):
    n=len(C);live=np.zeros(n,bool);msg=xi.copy()
    for i in range(n):
        d=C[:i,i]
        if live[:i][d].all():
            phi=msg[:i][d].sum()/2
            live[i]=U[i]<np.exp(-abs(scale*phi)**2)
            msg[i]-=2*t[i]*phi
    return live
def stats(C):
    n=len(C);h=np.ones(n,int)
    for i in range(n):h[i]+=h[:i][C[:i,i]].max(initial=0)
    return [n,C.sum()/max(1,n*(n-1)/2),h.max(initial=0)]
def box(C,D):
    B=C[np.ix_(D,D)].astype(float)
    return [len(B),B.sum(),np.sum((B@B==0)&(B>0))]
def dim(r):
    return brentq(lambda d:np.exp(gammaln(d+1)+gammaln(d/2)-gammaln(1.5*d))/2-r,1,50)
def test(n,g):
    rows=[]
    for i in range(64):
        C,x=perm(n,g);P=perc(n,g);r=[]
        for j,H in enumerate([C,P]):
            xi=(g.normal(size=n)+1j*g.normal(size=n))/np.sqrt(2);U=g.random(n)
            t=np.ones(n)/12
            keep=thin(H,xi,U,t);B=H[np.ix_(keep,keep)]
            ctl=perm(len(B),g)[0] if j==0 else perc(len(B),g)
            r+=stats(H)+stats(B)+stats(ctl)
            if j==0:
                hot=thin(H,xi,U,t+.25*(x<.15))
                r+=stats(H[np.ix_(hot,hot)])+box(H,keep&(x<.32))+box(H,hot&(x<.32))
        rows.append(r)
    A=np.array(rows);save('growth%d.dat'%n,A)
    for j in (0,18):
        m=A[:,j:j+9].mean(0)
        print(n,j,'plain retained matched (n fraction height) d_eff retained SE',fmt(*m,dim(m[4]),*sem(A[:,j+3:j+6])))
    delta=A[:,9:12]-A[:,3:6]
    b=A[:,15:18]-A[:,12:15]
    print('source affected whole and central shifts SE',sum(np.any(delta!=0,axis=1)),fmt(*delta.mean(0),*sem(delta),*b.mean(0),*sem(b)))
if __name__=='__main__':
    for n in [64,256,1024]:test(n,np.random.default_rng(324620+n))
    for h in (8,32,128,512):
        g=np.random.default_rng(324420+h)
        err=2*g.binomial(h,.5,100000)/h-1
        print('height RMS predicted seen',h,fmt(h**-.5,np.mean(err**2)**.5))
