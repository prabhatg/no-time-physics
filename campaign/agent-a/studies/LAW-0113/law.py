"""Joint spectral constraint, exact finite records and the calibrated transfer channel."""
import transfer as tr
from transfer import *
from scipy.linalg import eigh_tridiagonal
stock=.006
tag=.0001
r=4.;b=10.
B=b*(root(b,.95)-root(b,1.3))
mu=np.array([A,B])+stock
def f(a):return a-a*a/(2*r)
def s(a):return np.sqrt(1-2*f(a)/b)
def H(a,u):return f(a)+u*s(a)-u*u/(2*b)
def rates(a,u):return np.array([(1-a/r)*(1-u/(b*s(a))),s(a)-u/b])
def shell(c,n):
    count=np.array([4,4]);count[c.dest]=n
    return count,mu+(count-4)*c.R
def geometry(c,n):
    count,(a,u)=shell(c,n)
    m=f(a);M=H(a,u);alpha=1-u/(b*s(a))
    D=alpha/(2*(6+2*m*log((10-2*m)/(4-2*m))))
    return count,D,rates(a,u),M
tr.geom=geometry
optical=.5/geometry(Setup(),4)[1]
def conditions():
    ratio=optical/L0
    for C in [Setup(),Setup('reverse',sender=1),Setup('hot',temperature=80),Setup('split',split=True),
        Setup('long',length=1.35),Setup('asym',extra=.8),Setup('swap',length=1+.8/optical,extra=-.8)]:
        yield replace(C,length=C.length*ratio)
def schedule(c,n):
    count,D,N,M=geometry(c,n)
    hold=round(32*geometry(c,4)[2][c.dest]*(c.delay+c.ret)/2)/32
    start=np.full(2,c.ret);start[c.dest]=hold/N[c.dest]
    end=start+np.round(lapse*T*256)/(256*N)
    return start,end,hold,7/(16*D)
def clk(c,n):
    start,end,hold,front=schedule(c,n)
    return start,end,end,front,hold
tr.clock=clk
@lru_cache(None)
def basis(L):
    j=np.arange(1,L+1)
    E,U=eigh_tridiagonal(np.zeros(L+1),np.sqrt(j*(L+1-j))/2,lapack_driver='stev')
    assert abs(E-(np.arange(L+1)-L/2)).max()<1e-10
    return np.arange(L+1)-L/2,U
delta=pi*h/(9.5*lapse)
@lru_cache(maxsize=180)
def position(L,t,a,u,rule='spectral',lag=0.,only=-1):
    # lag = B start minus A start, t is measured from first launch.
    m,V=basis(L)
    assert min(stock-delta*L/2-tag)>0
    x=delta[0]*m[:,None];y=delta[1]*m[None,:]
    def change(x,y):
        if rule=='spectral':return H(a+x,u+y)-H(a,u)
        if rule=='linear':return rates(a,u)[0]*x+rates(a,u)[1]*y
        if rule=='weak':return (a+x-(a+x)**2/(2*r)+u+y-(u+y)**2/(2*b)-(a+x)*(u+y)/b)-(a-a*a/(2*r)+u-u*u/(2*b)-a*u/b)
        raise ValueError(rule)
    if only==0:y=y*0
    if only==1:x=x*0
    d=min(t,abs(lag))
    action=(t-d)*change(x,y)+d*(change(x,0) if lag>0 else change(0,y))
    E=V[0,:,None]*V[0,None,:]*np.exp(-1j*action/h)
    amp=V@E@V.T
    P=abs(amp)**2
    assert abs(P.sum()-1)<1e-10
    return P
def rot(v,i,j,p):
    x,y=v[i],v[j]
    v[i]=sqrt(1-p)*x-sqrt(p)*y
    v[j]=sqrt(p)*x+sqrt(1-p)*y
@lru_cache(None)
def history(L,kind):
    # Basis ready, retained mode, 8 immutable-on-forward-path first signs,
    # 2 timeout-7 states and 2 timeout-8 states with 2 extra late tags per pair.
    v=np.zeros(18,complex);v[0]=1.
    raw=[];maps=[]
    def attempt(i,j,target):
        if kind=='markov':rot(v,i,target,.48)
        else:
            rot(v,i,j,.72)
            rot(v,j,target,2/3)
            if kind=='echo':v[j]*=-1
    for pos in range(L+1):
        if pos%(L//16)==0:
            z=pos//(L//16)
            if z==11:
                for i in (0,1):rot(v,i,10+i,1/8)
            if 5<=z<=12:attempt(0,1,2+z-5)
            if z==12:
                for i in (0,1):rot(v,i,12+i,1.)
            if z in [13,14]:
                for i in range(2):attempt(10+2*i,11+2*i,14+2*i+z-13)
        p=abs(v)**2
        assert abs(sum(p)-1)<1e-12
        raw.append(p)
        maps.append([sum(p[2:10]),sum(p[:2]),sum(p[10:14]),sum(p[14:]),0.])
    return np.array(maps),np.array(raw)
def readouts():
    # The qubit effects are the degenerate pair's fixed, overlap-reduced X rotations.
    return gates(9,'X')[:,:,4]
ops=readouts()
def case(c,L,kind,t,rule='spectral',offset=False):
    # Columns sign, pending, deadline with no further mark, late, no trigger.
    weights=np.zeros((5,5))
    E=np.zeros((2,2));marg=np.zeros((2,2))
    mem=np.zeros((2,2,27));loaded=np.zeros(2)
    work=np.zeros(3);bad=0;early=99
    Tm,R=history(L,kind)
    for n,arm,got,p in records(c):
        if not n or not arm:
            E+=p;marg+=p;weights[4,4]+=p;mem[:,:,26]+=p
            continue
        count,(a,u)=shell(c,n)
        start,end,hold,front=schedule(c,n)
        diff=end[1]-end[0]
        if got:
            early=min(early,front-abs(diff))
            bad+=p*int(t+abs(diff)>=front)
        on=[got or c.dest==0,got or c.dest==1]
        loaded+=p*np.array(on)
        K,stats,*_=channel(c,n,got)
        rho=pair(c,n,'local')*K
        work+=p*(rho.diagonal().real@stats[:,:3])
        P=position(L,t,a,u,rule,diff if offset and got else 0.,-1 if got else c.dest)
        no=np.zeros_like(Tm);no[:,4]=1.
        w=(Tm if on[0] else no).T@P@(Tm if on[1] else no)
        weights+=p*w
        q=rho.reshape(2,2,2,2)
        ma=np.einsum('ijkj,aki->a',q,ops[0]).real
        mb=np.einsum('ijil,blj->b',q,ops[1]).real
        joint=np.einsum('ijkl,aki,blj->ab',q,ops[0],ops[1]).real
        E+=p*(w[0,0]*joint+w[0,1:].sum()*ma[:,None]+w[1:,0].sum()*mb[None,:]+w[1:,1:].sum())
        for i,m in enumerate((ma,mb)):
            act=w[0].sum() if i==0 else w[:,0].sum()
            marg[i]+=p*(act*m+1-act)
            if not on[i]:mem[i,:,26]+=p;continue
            raw=P.sum(axis=1-i)@R
            mem[i,:,:10]+=p*np.r_[raw[:2],raw[10:]]
            for k in (0,1):
                mem[i,:,10+8*k:18+8*k]+=p*(1+(-1)**k*m[:,None])*raw[None,2:10]/2
    assert abs(weights.sum()-1)<1e-9 and abs(mem.sum(axis=-1)-1).max()<1e-9
    a,b=weights.sum(axis=1),weights.sum(axis=0)
    miss=max((a[2]+a[3])/loaded[0],(b[2]+b[3])/loaded[1])
    score=E.ravel()@[1,1,1,-1]
    assert max(abs(E.ravel()))<1+1e-10
    return np.r_[score,E.ravel(),marg.ravel(),weights[0,0],a,b,miss,entropy(mem)/2,*work,early-t,bad],weights,mem
def run():
    f,w=table('scores','case L latch time law offset S E00 E01 E10 E11 A0 A1 B0 B1 both signA pendingA timeoutA lateA absentA signB pendingB timeoutB lateB absentB worstTimeout bits switchA switchB residual minMargin outside')
    g,dump=table('flags','case L latch time law offset '+' '.join('p'+str(i)+str(j) for i,j in product(range(5),repeat=2)))
    j,store=table('race','kind link sign pending deadline late absent ready retained')
    for kind in ['coherent','markov','echo']:
        for i,(rate,raw) in enumerate(zip(*history(128,kind))):store([kind,i,*rate,*raw[:2]])
    for c in conditions():
        for L in [64,128]:
            for t in [7.55,9.5,19]:
                for k in ['coherent','markov','echo']:
                    for rule,off in [('spectral',False),('linear',False),('spectral',True)]:
                        vals,flags,mem=case(c,L,k,t,rule,off)
                        line=[c.name,L,k,t,rule,int(off)]
                        w([*line,*vals]);dump([*line,*flags.ravel()])
                        if c.name=='base' and L==128 and rule=='spectral' and not off:
                            print(*line,'S %.8f pair %.8f timeout %.6g bits %.6f'%(vals[0],vals[9],vals[20],vals[21]))
    f.close();g.close();j.close()
if __name__=='__main__':run()
