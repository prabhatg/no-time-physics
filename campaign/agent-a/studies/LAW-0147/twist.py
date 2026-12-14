"""LAW-0147 exact charged module twist in the ambient model of LAW-0146."""
from obstruction import Model,compute,closed,add,sign,mul,Span,linear,basis,degree,char,triples,Q,G
from itertools import product
import sympy as sy

M=Model((0,1,1,1))
IX=(12,13,16,17)
S={0,2,3,4,5,10}
T=set(range(13))-S
def reps():
    E,_=compute(M,True)
    es=[v for u,v in E[1].items() if char(u)==0]
    A={}
    for i in IX:
        v={}
        for u,c in es[i].items():
            add(v,M.transfer(u,True),c)
        closed(M,v)
        assert all(a in S and b in T for a,b,*_ in v)
        A[i]=v
    assert all(j in T for i,j,*_ in M.D if i in T)
    for i,j in product(IX,repeat=2):
        assert not mul(A[i],A[j])
    print("strict directed cochains",[(i,len(v)) for i,v in A.items()])
    return A

def rank_char(D,U):
    R=Span()
    for u in U:R.push(D[u],{})
    return triples(R.piv)

def transfer(A):
    B=basis(False)
    U=sum(B.values(),[])
    L={u:M.transfer(u,True) for u in U}
    D={u:M.transfer(u) for u in U}
    W={}
    for i in IX:
        W[i]={u:M.retract(mul(A[i],L[u])) for u in U}
        print('perturbation',i,'nonzero finite entries',sum(len(v) for v in W[i].values()))
        for u,v in W[i].items():
            assert not v or u[1] in S
            assert all(z[1] in T and degree(z)==degree(u)+1 and char(z)==char(u) for z in v)
            q=linear(D,v)
            add(q,linear(W[i],D[u]))
            assert not q
    V,dec=compute(M,False)
    X=list(V[1]);Y=list(V[2])
    entries={}
    for i in IX:
        for n,x in enumerate(X):
            left,out=dec[2].reduce(linear(W[i],V[1][x]),{})
            assert not left
            for y,c in out.items():entries[i,Y.index(y),n]=c
    print("twisted connecting entries (index,row,col):",sorted(entries.items()))
    assert entries=={(12,1,10):1,(13,1,5):1,(16,9,13):-1,(16,10,12):1,(17,8,10):1}
    for a,b,s,r in [(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),
                    (1,1,0,1),(1,1,1,1),(1,0,1,1),(0,1,1,1),
                    (0,0,Q(2,7),0),(0,0,Q(-3,5),0),(Q(1,7),Q(-1,5),Q(2,7),Q(1,3))]:
        params=(a,b,s,r)
        F={u:w.copy() for u,w in D.items()}
        for i,c in zip(IX,params):
            for u in U:add(F[u],W[i][u],c)
        assert all(not linear(F,v) for v in F.values())
        ranks={d:rank_char(F,col) for d,col in B.items()}
        h={d:tuple(n-p-q for n,p,q in zip(triples(col),ranks.get(d-1,(0,)*3),ranks[d])) for d,col in B.items()}
        l=2 if b*r else int(any((a,b,r)))
        k=int(bool(s))
        assert h=={-1:(0,0,0),0:(0,0,0),1:(9-l,7-k,7-k),2:(6-l,4-k,4-k)}
        assert (2*s**3+1)*(27*r**6*(2*s**3+27)-16*(9-2*s**3)**3)!=0
        print('params',tuple(map(str,params)),'ranks',list(ranks.values()),'h1',h[1],'h2',h[2])

def charts(A):
    w,u,v,s,r=sy.symbols('w u v s r')
    for mask,Y in [(2,[1,u,v]),(4,[0,1,v])]:
        coords=list(map(sy.sympify,[w]+[y**2 for y in Y]+[0]+Y))
        changes=[]
        for idx in IX:
            D=[0]*4
            for (i,j,k,x,h,b),c in A[idx].items():
                if k==0 and mask==h==b:
                    assert 2<=i<=5 and j>=11
                    D[i-2]+=sy.prod(z**n for n,z in zip(x,coords))*c*(1 if j==12 else -1)
            changes.append(sy.Matrix(list(map(sy.expand,D))))
        assert changes[:2]==[sy.zeros(4,1)]*2
        dim=changes[2]*s+changes[3]*r
        print("chart",mask,"change of remaining gradient",list(dim))
        if mask==2:
            assert (dim-sy.Matrix([2*s*u**2*v**2+r*(v**3-u**3),0,w*(r*u-s*v**2),-w*(s*u**2+r*v)])).applyfunc(sy.expand)==sy.zeros(4,1)
            # Necessary identities in the quotient by the two cubics and gradient equations.
            eq=[1+u**3+v**3,w**3+1+u**6+v**6,dim[0]-w**2,u+dim[2]-u**4,v+dim[3]-v**4]
            g=sy.groebner(eq,w,u,v,s,r,order='grevlex',domain=sy.QQ)
            for p in [r*w-2*(u**3-v**3),s*w+3*u*v,(2*s**3+27)*w**3+54,27*r**6*(2*s**3+27)-16*(9-2*s**3)**3]:
                assert g.reduce(p)[1]==0
            print("first chart: discriminant reduction zero")
        else:
            eq=[1+v**3,w**3+1+v**6,dim[0]-w**2,v+dim[3]-v**4]
            g=sy.groebner(eq,w,v,s,r,order='grevlex',domain=sy.QQ)
            assert g.reduce(2*s**3+1)[1]==0
            print("second chart: discriminant reduction zero")
            # Bad fiber in (w,v) where w^3=-2 and v=-1.
            assert all(sy.rem(t.subs({v:-1,s:-w**2/2}),w**3+2,w)==0 for t in eq)
            print("singular fiber control v=-1, w^3=-2, s=-w^2/2")

if __name__=='__main__':
    A=reps()
    transfer(A)
    charts(A)
