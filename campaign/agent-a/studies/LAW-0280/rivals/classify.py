"""Exact H(4) quadratic derivative classification. No eigenvalue or cutoff fits."""
from itertools import combinations_with_replacement as cwr, permutations
from collections import Counter
import sympy as s
import z3 as z
I=range(4)
q=s.Matrix(s.symbols("q:4"))
a=s.Matrix(s.symbols("a:4"))
ij=list(cwr(I,2))
h=s.symbols("h:10")
H=s.Matrix(4,4,lambda i,j:h[ij.index(tuple(sorted((i,j))))])
Q=q.dot(q)
def forms(M):
    t=s.trace(M)
    d=M*q
    return s.Matrix([Q*s.trace(M*M), Q*t**2, d.dot(d), t*q.dot(d),
        Q*sum(M[i,i]**2 for i in I), t*sum(q[i]**2*M[i,i] for i in I),
        sum(q[i]**2*M[i,j]**2 for i in I for j in I),
        sum(q[i]*M[i,i]*d[i] for i in I),
        sum(q[i]**2*M[i,i]**2 for i in I)])
def orbit(r,x,y):
    def permute(p):
        act=lambda b:tuple(sorted(p[i] for i in b))
        return (act(r),*sorted([act(x),act(y)]))
    return min(map(permute,permutations(I)))
O=Counter(orbit(r,x,y) for r in ij for x,y in cwr(ij,2)
          if all(v%2==0 for v in Counter(r+x+y).values()))
print("parity-allowed",sum(O.values()),"orbits",len(O),"sizes",sorted(O.values()))
def coeff(V,vars):
    c=[s.Poly(f,*vars).as_dict() for f in V]
    keys=sorted(set().union(*c))
    return s.Matrix([[d.get(k,0) for d in c] for k in keys])
F=forms(H)
B=coeff(F,[*q,*h]);assert B.rows==sum(O.values()) and B.rank()==len(O)==9
print("basis rank",B.rank())
G=q*a.T+a*q.T
W=coeff((forms(H+G)-forms(H-G))/2,[*q,*h,*a])
print("Ward",W.shape,"rank",W.rank())
ein=s.Matrix([1,-1,-2,2,0,0,0,0,0])
assert W*ein==s.zeros(W.rows,1) and W.rank()==8
print("null vector",list(ein))
print("rref",W.rref()[0][:8,:].tolist())
inds=W.T.rref()[1]
print("independent raw rows", W[list(inds),:].tolist())
x,y,t,w=s.eye(4).columnspace()
def M(u):return u*u.T
def mix(u,v):return u*v.T+v*u.T
def probe(p,m):
    return list(forms(m).subs(dict(zip(q,p)))/(p.dot(p)*s.trace(m*m)))
def trans(p,m):
    assert m*p==s.zeros(4,1) and s.trace(m)==0
    return probe(p,m)
R=s.Matrix([trans(w,mix(x,y)),trans(w,M(x)-M(y)),
            trans(x+y,mix(x-y,t)),trans(x+y,M(x-y)-2*M(t)),
            probe(w,M(w)),probe(w,mix(x,w)),probe(w,M(x)),
            probe(w,M(x)+M(w)),probe(x+y,M(x))])
print("probes",R.tolist(),"det",R.det(),"rank",R.rank())
print("Ward image",list(R*ein))
assert R.rank()==8 and R.det()==0
for m in [mix(x,y),M(x)+mix(x,y),M(x)+M(t),mix(x,t)]:
    row=probe(x+y,m)
    T=R[:8,:].col_join(s.Matrix([row]))
    print("replacement h",m.tolist(),"row",row,"det",T.det())
    if T.det()!=0:break
assert T.rank()==9
print("resolved Ward image",list(T*ein))
print("inverse",T.inv().tolist())
A,B,C,D,E,F,K,L,U=v=z.Reals("A B C D E F K L U")
def obs(matrix):
    return [sum(z.RealVal(str(b))*y for b,y in zip(row,v)) for row in matrix.tolist()]
def query(name,expect,constraints):
    solver=z.SolverFor("QF_LRA")
    solver.add(*constraints)
    result=solver.check()
    assert result==expect
    if result==z.sat:print("witness",name,[str(solver.model().eval(y,model_completion=True)) for y in v])
    print(name,result)
obs9=obs(T)
fp=[y==A*int(c) for y,c in zip(v,ein)]
rows=[y==0 for y in obs(W)]
fail=z.Not(z.And(fp))
full=[y==A*int(c) for y,c in zip(obs9,T*ein)]
query("Ward_implies_FP",z.unsat,rows+[fail])
query("FP_implies_Ward",z.unsat,fp+[z.Or([y!=0 for y in obs(W)])])
query("nine_suffice",z.unsat,full+[fail])
query("first_eight_miss",z.sat,full[:8]+[A==1,obs9[8]==1])
query("all_TT_miss",z.sat,full[:4]+[A==1,B==0,C==-2,D==2,F==0,L==0,fail])
query("contact",z.sat,[A==1,B==-1,C==-2,D==2,F==0,L==0,E==0,U==0,K==1,
                       obs9[0]==1,obs9[1]==1,obs9[2]==z.RealVal("5/4")])
query("no_positive_same_cone",z.unsat,[K>0,obs9[0]==obs9[2]])
# On a 4^4 periodic lattice, sin² p and cos p are integers.
from itertools import product
def spin(c):
    m=s.Rational(1,4)+sum(1-u for u in c)
    return 4*m/(m*m+sum(1-u*u for u in c))
r=sum(spin(c) for c in product([1,0,-1,0],repeat=4))/256
assert r>0
print("periodic 4^4 tr spin D^-1(x,x)",r,r.evalf(12))
