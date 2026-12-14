"""Specialization and infinitesimal motion, rational arithmetic.
Uses the invariant part of the LAW-0146 complex with its original pivot order.
"""
from obstruction import *

def lift(M,v):
    w={}
    for u,c in v.items():add(w,M.transfer(u,True),c)
    return w

def pair(A,y):
    # Values of supertrace(a y) on all invariant a. Ordered Cech cup as in LAW-0146.
    out={}
    for (i,j,k,x,a,b),c in y.items():
        if a!=16-(a&-a) or b!=16-(b&-b):continue
        r=2*(a&-a)-1;t=2*(b&-b)-1
        l=7-k
        d=G[i][0]-G[j][0]-l.bit_count()
        P=sum((k&(bit-1)).bit_count() for bit in (1,2,4) if l&bit)
        p=(t.bit_count()-1)*(a.bit_count()-1)+d*(a.bit_count()+b.bit_count()-2+k.bit_count())+P
        out[j,i,l,tuple(-1-s for s in x),r,t]=c*sign(p+G[i][0])
    return {i:v for i,z in enumerate(A) if (v:=sum(c*z.get(u,0) for u,c in out.items()))}

def variation(f,indices):
    # Differentiate the equations AND the Euler-normal rows, not just one.
    N=Model(f);N.D=[];N.eq={1:[],2:[],4:[]}
    if len(indices)==2:
        h=4;t=12;c=1
    else:
        h=1 if indices[0]<4 else 2;t=9+h;c=Q(1,3)
    N.eq[h].append((mon(*indices),1))
    for j in indices:
        N.D.append((j+2,t,0,mon(*(k for k in indices if k!=j)),c))
    return N

def invariant(M):
    B={d:[u for u in U if char(u)==0] for d,U in basis(True).items()}
    T=Span();S=Span();A=[];C=[];dec=Span()
    for u in B[0]:S.push(M.transfer(u),{})
    assert len(B[0])==91 and len(S.piv)==90
    for u in sorted(B[1],key=lambda u:(u[2]!=0,u)):
        d=M.transfer(u)
        r=T.push(d,{u:1})
        if r and S.push(r,{}) is None:A.append(r)
        if r is None:dec.push(d,{})
    sp=Span()
    for u in sorted(B[2],key=lambda u:(u[2]!=0,u)):
        z=sp.push(M.transfer(u),{u:1})
        if z and dec.push(z,{len(C):-1}) is None:C.append(z)
    assert len(A)==len(C)
    return A,C,T,dec

def study(f):
    print('diagonal',f)
    M=Model(f)
    A,C,T,dec=invariant(M)
    X=[lift(M,v) for v in A]
    for a in X:closed(M,a)
    dual={i:pair(X,lift(M,v)) for i,v in enumerate(C)}
    S=Span()
    for v in dual.values(): S.push(v,{})
    assert len(S.piv)==len(A)
    j=f.index(0)
    for indices in [(0,4),(1,5),(2,6),(3,7),(0,5),(1,4),(0,2,3),(1,2,3),(4,6,7),(5,6,7)]:
        N=variation(f,indices)
        K={}
        for i,w in enumerate(X):
            y=N.delta(w)
            closed(M,y)
            left,r=dec.reduce(M.retract(y),{})
            assert not left and linear(dual,r)==pair(X,y)
            for m,p in pair(X,y).items():K[i,m]=p
        assert all(K[m,i]==p for (i,m),p in K.items())
        assert bool(K)==(indices==(j,4+j))
        if K:normal=K
        print('geometry',indices,'upper triangle',sorted((i,m,str(v)) for (i,m),v in K.items() if i<=m))
    U=variation(f,(j,4+j))
    @cache
    def col(u):
        # All coefficients of p(d+sU) sum_n [-h(d+sU)]^n i, including higher maps.
        v=[include(u)]
        out=[{} for i in range(8)]
        for n in range(7):
            r=[{} for i in range(n+2)]
            for i,w in enumerate(v):
                if w:
                    add(r[i],M.delta(w));add(r[i+1],U.delta(w))
            for i,w in enumerate(r):add(out[i],project(w),sign(n))
            v=[H(w) for w in r]
            if not any(v):break
        assert not any(v)
        return out
    def coeff(z,n):
        v={}
        for k,p in enumerate(z):
            if 0<=n-k<=7:
                for u,c in p.items():add(v,col(u)[n-k],c)
        return v
    obstructions=Span()
    good=[];bad=[]
    for i,a in enumerate(A):
        assert not coeff([a],0)
        v=coeff([a],1)
        left,obs=dec.reduce(v,{})
        assert not left
        assert linear(dual,obs)=={k:r for (b,k),r in normal.items() if b==i}
        order=1
        if not obs:
            left,g=T.reduce(v,{})
            assert not left and not coeff([a,g],1)
            v=coeff([a,g],2)
            left,obs=dec.reduce(v,{})
            assert not left
            order=2
        if obs:
            assert obstructions.push(obs,{i:1}) is None
            bad.append((order,i))
            print('blocked',i,'order',order,'H2',sorted((k,str(x)) for k,x in obs.items()),
                  'dual',sorted((k,str(x)) for k,x in linear(dual,obs).items()))
        else:
            # Exact affine solution, all degrees. No power-series extrapolation.
            assert not any(coeff([a,g],n) for n in range(9))
            good.append(i)
            if g:print('lift',i,'linear correction',sorted((u,str(c)) for u,c in g.items()))
    assert len(obstructions.piv)==len(bad)==len(A)-16
    assert good==list(range(14))+([18,19] if j==0 else [17,18])
    print('obstruction ranks by order',sorted(Counter(k for k,i in bad).items()))
    print('limit span',good)
    if j==0:crosscheck(M,T,X,U)

def crosscheck(M,T,X,U):
    # Cochain-level challenge to extrapolating the tangent obstruction to a finite VEV.
    def anti(a,b):
        w=mul(a,b);add(w,mul(b,a))
        return w
    def prim(w):
        closed(M,w)
        v=w;z={}
        for n in range(7):
            h=H(v)
            add(z,h,sign(n))
            if not h:break
            v=M.delta(h)
        left,b=T.reduce(M.retract(w),{})
        assert not left
        add(z,lift(M,b),-1)
        d=M.delta(z);add(d,cech(z))
        assert d==w
        return z
    z=prim(anti(X[16],X[23]))
    for i,j in [(16,23),(23,16)]:
        a,b=X[i],X[j]
        assert not mul(a,a)
        w=anti(a,z)
        closed(M,w)
        assert pair(X,w)=={j:2} and pair(X,U.delta(a))=={j:-2}
        add(w,U.delta(a))
        p=prim(w)
        assert not anti(a,p)
        # For t != 0 use v= -b/t + z - t*p.
        for t in (Q(1,7),Q(-2,3)):
            v=z.copy();add(v,b,-1/t);add(v,p,-t)
            d=M.delta(v);add(d,cech(v))
            add(d,anti(a,v),t);add(d,U.delta(a),t)
            assert not d
        print('finite tangent',i,'partner',j,'primitive sizes',len(z),len(p),'Laurent identity exact')

if __name__=='__main__':
    study((0,1,1,1))
    study((1,1,1,0))
