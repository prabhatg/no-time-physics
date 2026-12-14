"""Independent symmetry-sector test plus a boundary witness. Historical index order."""
from ambient import *
import sympy as s
def sector(f):
    M=Model(f)
    for p in [(1,1,2,2),(2,2,1,1)]:
        rows=[]
        for n,U in basis(True).items():
            S=Span();m=0
            for u in U:
                if phase(u)!=p:continue
                m+=1
                r=M.transfer(u)
                assert all(phase(x)==p for x in r)
                S.push(r,{})
            rows.append((m,len(S.piv)))
        print('diagonal',f,'phase',p,'(dimension,outgoing rank)',rows)
        assert rows[1][0]-rows[1][1]-rows[0][1]==(0 if all(f) else 2)
for f in [(1,1,1,1),(2,2,1,1),(1,1,1,0),(0,1,1,1)]:sector(f)
Y=s.symbols('y1:5')
for a,b,c,d in [(0,1,2,3),(2,3,0,1)]:
    D=defaultdict(int);x,y=Y[a],Y[b]
    def put(i,j,k,v):D[tuple(sorted((i,j,k)))]=v
    def get(i,j,k):return D[tuple(sorted((i,j,k)))]
    put(a,a,a,-2*x*y);put(b,b,b,-2*x*y)
    put(a,a,b,2*x*x);put(a,b,b,2*y*y)
    for r in [c,d]:
        put(a,b,r,Y[r]**2);put(a,r,r,-y*Y[r]);put(b,r,r,-x*Y[r]);put(r,r,r,2*x*y)
    assert not sum(get(i,i,i) for i in I)
    for j,k in product(I,repeat=2):
        expected=2*(x**3+y**3)+Y[c]**3+Y[d]**3 if {j,k}=={a,b} else 0
        assert s.expand(sum(Y[i]*get(i,j,k) for i in I)-expected)==0
    M=s.Matrix(4,4,lambda j,k:-get(j,j,k))
    assert M.trace()==0 and (M*s.Matrix(Y)).applyfunc(s.expand)==s.zeros(4,1)
    assert sum(M[i,i].coeff(x).coeff(y) for i in [a,b])==4
    print('pair',a+1,b+1,'trace and row contractions zero, opposite pairing 4')
