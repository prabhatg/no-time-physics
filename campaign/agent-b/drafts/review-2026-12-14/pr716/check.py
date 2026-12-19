"""Agent B LAW-0337 check: the matched pairs, their tree counts (Kirchhoff), and what the
order's own operator would give instead of the cover-graph Laplacian."""
import numpy as np, itertools
from fractions import Fraction
import sympy as sp
def order(p):
    n=len(p); return [[i<j and p[i]<p[j] for j in range(n)] for i in range(n)]
def analyse(s):
    p=[int(c) for c in s]; n=len(p); R=order(p)
    between=lambda i,j: sum(R[i][k] and R[k][j] for k in range(n))
    H={}; L=np.zeros((n,n),int); Lk={1:np.zeros((n,n)),2:np.zeros((n,n)),3:np.zeros((n,n))}
    for i in range(n):
        for j in range(n):
            if R[i][j]:
                b=between(i,j); H[b]=H.get(b,0)+1
                if b==0: L[i,j]=1
                if b+1 in Lk: Lk[b+1][j,i]=1   # row = later element (retarded)
    hist=[H.get(k,0) for k in range(max(H)+1)]
    A=L+L.T; deg=A.sum(1)
    Lap=sp.Matrix(np.diag(deg)-A)
    # components and trees (matrix-tree on each component)
    import networkx as nx
    G=nx.from_numpy_array(A); comps=list(nx.connected_components(G)); T=1
    for c in comps:
        c=sorted(c)
        if len(c)>1: T*=sp.Matrix(Lap.extract(c,c))[1:,1:].det()
    degs=sorted((int(L[i].sum()),int(L[:,i].sum())) for i in range(n))
    # 2D Benincasa-Dowker scalar d'Alembertian (units 4/l^2 dropped): B = -I/2 + L1 - 2 L2 + L3
    B=-np.eye(n)/2+Lk[1]-2*Lk[2]+Lk[3]
    detB=np.linalg.det(B); Sym=(B+B.T)/2; ev=np.linalg.eigvalsh(Sym)
    return dict(hist=hist,C=len(comps),b=int(L.sum())-n+len(comps),T=int(T),D=int((deg**2).sum()),degs=degs,detB=detB,detSym=np.prod(ev),neg=int((ev<0).sum()))
pairs=[("025413","134052","A's first pair"),("410352","315024","degree-matched 1"),("50476213","46072513","reviewer pair"),("56104732","52607413","degree-matched 7:4")]
for a,b,name in pairs:
    x,y=analyse(a),analyse(b)
    print(f"== {name}: {a} vs {b}")
    for s,r in ((a,x),(b,y)): print(f"  {s}: H {r['hist']} C {r['C']} b {r['b']} trees {r['T']} sum deg^2 {r['D']} (out,in) {r['degs']}")
    print(f"  same H: {x['hist']==y['hist']}  same degree multiset: {x['degs']==y['degs']}  odds with two scalars (T ratio): {Fraction(max(x['T'],y['T']),min(x['T'],y['T']))}")
    print(f"  retarded BD operator: det {x['detB']:.6g} vs {y['detB']:.6g} (lower triangular, constant diagonal: no geometry dependence)")
    print(f"  symmetrised BD operator: det {x['detSym']:.6g} vs {y['detSym']:.6g}, negative modes {x['neg']} vs {y['neg']}, |det| ratio {abs(y['detSym']/x['detSym']):.6g}")
