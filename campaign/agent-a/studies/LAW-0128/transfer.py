"""Holdout comparison of field laws and the operational charge alphabet."""
from field import *
from itertools import product
def cyclic(n,q):
    return (q+n//2)%n-n//2
def quadratic(q):return Q(q*q,4)
def nonlinear(q):return quadratic(q)*(Q(1,4)+Q(3,4)*Q((4-q*q)**2,9))
def fifth(q):return quadratic(cyclic(5,q))
def run():
    rows=[]
    for name,law in [('integer',quadratic),('nonlinear',nonlinear),('Z5',fifth)]:
        assert law(0)==0 and law(1)==Q(1,4)
        for q in range(1,5):
            e=law(q)
            w=law(q)-law(q-1)
            # Same L=8 neutral program, replace the plateau charge in the transport comparison.
            A=folded(8,float(e)/4)
            prob=sum(np.sum((v[24:]*v[0])**2)/2 for l,v in A)
            rows.append(dict(law=name,q=q,link=e,increment=w,calibratedRatio=w/law(1),transport=prob))
    save('transfer',rows)
    # All permissible signed source spectra under the global law, including spare and stale charge.
    vals=[]
    for n in (0,2,3,4,5,6,7):
        for w,d,s in product((-1,0,1),(-1,0,1),(-1,1)):
            k=w+d+2*s
            if (k if not n else k%n):continue
            ok=w==d==-s
            vals.append(dict(mod=n,W=w,D=d,B=s,certified=int(ok)))
            if n==0 or n>=5:assert ok
    save('alphabet',vals)
    # Z5 and integer agree on every unperturbed line configuration here, including signs.
    for q in range(-2,3):assert cyclic(5,q)==q and quadratic(q)==fifth(q)
    assert nonlinear(2)==Q(1,4) and fifth(3)==1 and quadratic(3)==Q(9,4)
    print('alphabet cases',len(vals),'field laws',len(rows))
def repeated():
    # Validity, verified second independent preparation and finite inverse.
    from audit import network
    H,V,W,_=network()
    e,U=eigh(H)
    T=U@(np.exp(-48j*e)[:,None]*U.T)
    check(T@T.conj(),np.eye(len(T)))
    prob=abs(T[:,0])**2
    P=np.outer(prob,prob)
    check(P[np.ix_(V,V)].sum(),prob[V].sum()**2)
    # A fabricated local validity label can be stale, despite all charge readings being consistent.
    assert not V[0] and not W[0] and np.all(W[V])
    # Purely disconnected permanently pinned control prepared valid. A connected 'lock' can backtrack.
    fixed=np.where(V)[0][0];H[fixed,:]=0;H[:,fixed]=0
    check(H@np.eye(len(H))[:,fixed],0)
    assert fixed!=0
    print('two-copy valid at 48',P[np.ix_(V,V)].sum(),'pinned overlap',int(fixed==0))
if __name__=='__main__':run();repeated()
