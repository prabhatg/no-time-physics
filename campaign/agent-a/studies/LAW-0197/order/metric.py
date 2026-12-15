"""Independent signed integer certificates. No linear optimizer in verification."""
import numpy as np
from flint import arb,arb_mat

def certify(G,dg,D,R,idx,cert):
    # All strict ancestral opportunities, including coincidences.
    n=len(G)
    S=(R|R.T)[:,idx]
    active=((R.T+1.*np.eye(n))@S).any(1)
    P=(G-G.T)[:,idx]
    # Exact integer products after floor shift.
    from fdr import product
    Y=product(G.T,P)[active]
    def norm(X):
        return max(sum(map(abs,col)) for col in X.T.tolist())
    ep=2*dg
    ey=(norm(G)*ep+norm(P)*dg)/D+n*dg*ep+arb(1)/D
    def vec(row,e):
        q=row.tolist()
        rad=int((e.upper()*D+1).ceil().unique_fmpz())
        for i in range(20):
            for j in range(i,20):
                yield q[i]*q[j],rad*(abs(q[i])+abs(q[j])+rad)
    def add(table):
        return [list(map(sum,zip(*column))) for column in zip(*table)]
    a=add([list(vec(x,ep)) for x in P])
    b=[list(vec(x,ey)) for x in Y]
    signed(*cert[:3],a,b,D)
    val=list(map(int,cert[4:]))
    if cert[3]=='no':
        assert len(val)==210
        def bound(row,sign):
            return sum(t*x+sign*abs(t)*e for t,(x,e) in zip(val,row,strict=True))
        assert bound(a,1)<-10**5*D*D
        assert all(bound(u,-1)>0 for u in b)
        print('excluded all squared output gains')
    else:
        # Fixed gains, except at a nonsingular set of 210 rows.
        weights,I=val[:-210],val[-210:]
        assert len(val)==len(Y)+210 and len(set(I))==210 and min(I)>=0 and max(I)<len(Y)
        assert min(weights)>0
        M=arb_mat([[arb(x,e)/D**2 for x,e in b[i]] for i in I]).transpose()
        res=[[x*10**10,e*10**10] for x,e in a]
        for w,row in zip(weights,b):
            for z,(x,e) in zip(res,row):
                z[0]-=w*x
                z[1]+=w*e
        rhs=arb_mat([[arb(x,e)/(10**10*D**2)] for x,e in res])
        delta=M.solve(rhs)
        w=[arb(x)/10**10 for x in weights]
        for j,i in enumerate(I):
            w[i]+=delta[j,0]
        assert all(x>arb('.01') and x<30 for x in w)
        assert any(x>10 for x in w)
        print('positive output metric exists only tested on band')
        common(cert[2],active,a,b,D)

mix_rows=[]
def common(name,active,a,b,D):
    mix_rows.append((name,active,a,b))
    if len(mix_rows)!=3:return
    from itertools import combinations
    assert [r[0] for r in mix_rows]==['BD','U','C']
    assert all(np.array_equal(r[1],active) for r in mix_rows)
    for k in (2,3):
        for I in combinations(range(3),k):
            path='mix'+''.join(map(str,I))
            q=list(map(int,open(path).read().split()))
            def dot(row,sign):
                return sum(z*x+sign*abs(z)*e for z,(x,e) in zip(q,row,strict=True))
            A=sum((mix_rows[j][2] for j in I),[])
            assert dot(A,1)<-10**5*D**2
            for t in range(len(b)):
                assert dot(sum((mix_rows[j][3][t] for j in I),[]),-1)>0
            print(path,'common output calibration excluded')

def signed(d,n,name,a,b,D):
    def mat(row):
        t=iter(row)
        A=arb_mat(20,20)
        for i in range(20):
            for j in range(i,20):
                x,e=next(t)
                A[i,j]=A[j,i]=arb(x,e)/D**2
        return A
    def inertia(X):
        U=np.linalg.eigh(np.array(X.tolist(),dtype=float))[1]
        Q=arb_mat(np.rint(U*10**13).astype(int).tolist())
        Z=Q.transpose()*X*Q
        neg=0
        for i in range(20):
            r=sum(abs(Z[i,j]) for j in range(20) if i!=j)
            assert abs(Z[i,i])>r
            neg+=int(Z[i,i]<0)
        return neg
    G,H=mat(a),mat(addrows(b))
    line,=[x.split() for x in open('verify.log') if x.startswith(f'{d} {n} {name} vertex ')]
    M,N=map(int,line[-5:-3])
    assert inertia(H-G*(M*N))==20
    k=inertia(H-G)
    assert (k==0)==(int(d)==2 and int(n)==1024)
    print('signed negative count',k,'unit gain, 20 at inherited attenuation')
def addrows(table):
    return [list(map(sum,zip(*column))) for column in zip(*table)]
