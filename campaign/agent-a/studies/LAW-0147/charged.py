"""0111, canonical Kähler metric. Exact EFT controls in the LAW-0146 flavor basis."""
from itertools import combinations,permutations,product
from collections import Counter
import sympy as s
import z3 as z
assert z.get_version_string()=='4.15.4'
# Bare characters of H1(V) and H2(V). Final digit is x0 only, with y0 held fixed.
def weights(data):
    return [tuple(map(int,t)) for t in data.split()]
X0=weights('00000 00120 00210 00000 01020 01110 01200 02010 02100 10021 10111 10201 11011 11101 12001 02220 20010 20220 20100 22020 22200 21000 00001')
Y0=weights('00002 00002 11220 12120 12210 21121 21211 22111 22112 21212 21122 12212 12122 11222')
# 0111 sector 0 of LAW-0146/couplings.csv. Each corresponding eta has a unique entry.
bad={(1,10),(1,5),(8,10),(0,17),(0,15),(2,17),(7,22),(13,22)}
def sub(a,b):return tuple((x-y)%3 for x,y in zip(a,b))
def neg(a):return tuple(-x%3 for x in a)
def add(a,b):return sub(a,neg(b))
def idx(L,h):return [i for i,p in enumerate(L) if (p[2]-p[3])%3==h]
A,P,Q=[idx(X0,h) for h in [0,1,2]] # L, Qc, Q
B,S,R=[idx(Y0,h) for h in [0,1,2]]
assert list(map(len,[A,P,Q,B,S,R]))==[9,7,7,6,4,4]
def mat(i,j):
    m=s.zeros(3);m[i,j]=1
    return m
v,w=s.symbols('v w',real=True)
H=[v*mat(2,2),w*mat(2,1)]
C=[h.T for h in H]
def moment(H,C):
    def tf(m):return m-s.eye(3)*s.trace(m)/3
    return (tf(sum((h*h.H-c.H*c for h,c in zip(H,C)),s.zeros(3))),
            tf(sum((c*c.H-h.H*h for h,c in zip(H,C)),s.zeros(3))))
assert moment(H,C)==(s.zeros(3),s.zeros(3))
assert moment(H,[2*C[0],C[1]])!=(s.zeros(3),s.zeros(3))
assert (H[0]*C[1]).is_zero_matrix
for i,j in product(range(3),repeat=2):
    y=s.symbols('y')
    assert (H[0]+H[1]+y*mat(i,j)).det().expand()==0
gen=[mat(i,j) for i,j in permutations(range(3),2)]+[mat(i,i)-mat(2,2) for i in range(2)]
Z=s.zeros(3)
for n,rank in [(1,9),(2,12)]:
    def col(l,r):
        V=[(l*h-h*r).reshape(9,1) for h in H[:n]]+[(r*c-c*l).reshape(9,1) for c in C[:n]]
        return s.Matrix.vstack(*V)
    M=s.Matrix.hstack(*[col(g,Z) for g in gen],*[col(Z,g) for g in gen])
    assert M.rank()==rank
    assert col(s.diag(-1,-1,2),s.diag(-4,2,2)).is_zero_matrix
    print('pairs',n,'broken',rank,'unbroken incl color',24-rank)
# Down states of charge -1/3 as triplets, their +1/3 antitriplet partners with reversed character.
# Geometric phases preserving the mesons, compensated on the two occupied R columns.
def blocks(pair,with_t=False):
    D=[sub(X[i],Y[j]) for i,j in pair]+([(1,0,1,1)] if with_t else [])
    span={tuple(sum(x*y for x,y in zip(a,col))%3 for col in zip(*D)) for a in product(range(3),repeat=len(D))}
    rep=lambda x:min(sub(x,d) for d in span)
    l=Counter([rep(X[i]) for i in Q]+[rep(neg(add(Y[j],X[i]))) for j in S for i,_ in pair])
    r=Counter([rep(Y[j]) for j in R]+[rep(neg(add(X[k],X[i]))) for k in P for i,_ in pair])
    return [(k,l[k],r[k]) for k in sorted(l.keys()|r.keys())]
def rankcap(pair,with_t=False):return sum(min(a,b) for _,a,b in blocks(pair,with_t))
def possible(M): # every row can be assigned a distinct column
    rows=sorted({i for i,j in M})
    if len(rows)!=4:return False
    return any(len(set(cols))==4 for cols in product(*[[j for i,j in M if i==k] for k in rows]))
def edges(pair,rows,cols):
    D={sub(sub(X[i],Y[j]),rho) for i,j in pair}
    return [(r,c) for r in rows for c in cols if sub(Y[r],X[c]) in D]
def test():
    hits=[];seen=0;danger=0
    for u,v in combinations(A,2):
        for b,c in permutations(B,2):
            if (b,u) in bad or (c,v) in bad:continue
            seen+=1
            pair=[(u,b),(v,c)]
            if not(possible(edges(pair,R,Q)) and possible(edges(pair,S,P))):continue
            hits.append(pair)
            candidates=set(product(A,[b,c]))|set(product([u,v],B))
            if any(add(sub(X[i],Y[j]),sub(X[k],Y[l]))==rho for i,j in pair for k,l in candidates):
                danger+=1
            if len(rho)==5:
                a,d=[sub(X[i],Y[j]) for i,j in pair]
                assert add(a,d)==rho and add(a,a)!=rho and add(d,d)!=rho
    print('aligned pairs',1080,'cubic pass',seen,'both spectator matchings',len(hits),'quartic F risk',danger)
    assert seen==783 and danger==len(hits)
    return hits
X=[a[:4] for a in X0];Y=[b[:4] for b in Y0];rho=(0,)*4
hits=test()
assert len(hits)==164
print('residual down caps',sorted(Counter(map(rankcap,hits)).items()))
main=[(14,7),(21,13)]
D=blocks(main)
assert D==blocks(main,True) and rankcap(main)==12
print('main blocks',D)
print('rival',blocks([(0,8),(3,2)]))
assert rankcap([(0,8),(3,2)])==15
# Integer projected bounds. A value 12 is independently realized below.
for target in [12,13]:
    sol=z.Solver()
    m=[z.Int('m%d'%i) for i in range(len(D))]
    for x,(_,a,b) in zip(m,D):sol.add(x>=0,x<=a,x<=b)
    sol.add(sum(m)>=target)
    answer=sol.check()
    assert answer==(z.sat if target==12 else z.unsat)
    print('projected down rank >=',target,answer, [sol.model()[x] for x in m] if answer==z.sat else '')
X=X0;Y=Y0;rho=(0,0,0,0,1)
extra=test()
assert len(extra)==6 and main in extra and all(p in hits for p in extra)
print('extra phase survivors',extra)
eta=(1,0,1,1,1)
assert sub(Y[10],X[12])==sub(Y[9],X[13])==eta
assert add(add(eta,eta),sub(X[21],Y[13]))==(0,)*5
t,a,b=s.symbols('t a b')
def block(rows,cols,e,sign):
    m=s.zeros(4,7)
    for (i,j),val in zip(main,[a,b]):
        E=edges([(i,j)],rows,cols)
        print('source',i,j,'entries',E)
        for r,c in E:m[rows.index(r),cols.index(c)]=val
    m[rows.index(e[0]),cols.index(e[1])]+=sign*t
    sel=[k for k in range(7) if m[:,k]!=s.zeros(4,1)]
    det=m[:,sel].det()
    assert s.expand(det**2-a**4*b**4)==0
    assert m.subs({a:0,b:0}).rank()==1
    return m
U=block(R,Q,(10,12),1)
V=block(S,P,(9,13),-1)
for u in (0,1):
    sm={a:1,b:2,t:u}
    down=s.diag(U.T,V,V).subs(sm)
    assert down.shape==(15,18) and down.rank()==12
    Qr=U.subs(sm).rank();Pr=V.subs(sm).rank()
    assert (Qr,Pr)==(4,4)
    b3=-3+2*(4-Qr)+(4-Pr)+(15-down.rank())
    print('t',u,'doublet up down ranks',Qr,Pr,down.rank(),'b3',b3)
    assert b3==0
# Optional consistency check. Run with a directory holding 0146 ambient.py and couplings.csv
# or place them next to this script. Both are hash pinned. No data files are changed.
from pathlib import Path
import sys,hashlib,csv,contextlib,io
src=Path(sys.argv[1] if len(sys.argv)>1 else __file__).resolve()
if src.is_file():src=src.parent
if len(sys.argv)>1 or (src/'ambient.py').exists():
    for name,digest in [('ambient.py','8811ac02a04d065cf66d89d23307c387f813fa54f8bb264d7afc6d10513ae194'),('couplings.csv','554e6d4ac36e506c2efa53220eb7ff280c8be922a55276622a2ff08f3cfdc5e3')]:
        assert hashlib.sha256((src/name).read_bytes()).hexdigest()==digest
    sys.path.insert(0,str(src))
    import ambient as amb
    with contextlib.redirect_stdout(io.StringIO()):
        V,_=amb.compute(amb.Model((0,1,1,1)),False)
    def label(u):
        i,j,k,x=u
        return (*amb.phase(u),(x[0]+amb.G[i][3][0]-amb.G[j][3][0])%3)
    assert list(map(label,V[1]))==X0 and list(map(label,V[2]))==Y0
    rows=[r for r in csv.DictReader((src/'couplings.csv').open()) if r['f']=='0111']
    B0=[r for r in rows if r['sector']=='0']
    assert len(B0)==len(set(r['eta'] for r in B0))==len(bad)
    assert {(int(r['row']),int(r['col'])) for r in B0}==bad
    assert [(r['sector'],r['row'],r['col'],r['entry']) for r in rows if r['eta']=='16']==[('2','10','12','1'),('1','9','13','-1')]
# One order-three generator suffices for the main down-sector bound.
left=Counter([X[i][1] for i in Q]+[(-Y[j][1]-X[i][1])%3 for j in S for i,_ in main])
right=Counter([Y[i][1] for i in R]+[(-X[j][1]-X[i][1])%3 for j in P for i,_ in main])
assert [(left[k],right[k]) for k in range(3)]==[(7,4),(4,7),(4,7)]
assert eta[1]==0 and all(X[i][1]==Y[j][1] for i,j in main)
# Radial obstruction and an omitted mixed term. All variables here are holomorphic.
A1,B1,Ab,Bb,kappa,mu=s.symbols('A B Ab Bb kappa mu')
W=kappa*A1*Ab*B1*Bb+mu*t*t*B1*Bb
assert W.diff(A1)==kappa*Ab*B1*Bb and W.diff(t)==2*mu*t*B1*Bb
print('single generator blocks',[(left[k],right[k]) for k in range(3)],'quartic derivatives',W.diff(A1),W.diff(t))
