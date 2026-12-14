"""Decompose the reduced cubic obstruction locus on x22*x23=0."""
import os,re,subprocess,csv
from sympy import symbols,Rational,expand,Matrix,factor,cancel,solve,diff
X=symbols("x0:24")
q,r,s,t=X[15],X[16],X[20],X[21]
p,h=X[23],X[22]
u=[X[i] for i in (2,3,4,5,14)]
v=[X[i] for i in (8,9,10,11,19)]
b=[q,r,p]; d=[s,t,h]; U=u+b; V=v+d
W=sum(Rational(c)*X[int(i)]*X[int(j)]*X[int(k)]*X[int(l)]
      for i,j,k,l,c in csv.reader(open('quartic1110.csv')))
z=symbols("z")
assert expand(W.xreplace({x:z*x for x in U})-z*z*W)==0
assert expand(W.xreplace(dict(zip(U+V,V+U)))-W)==0
assert W.free_symbols==set(U+V)
print("two blocks of eight, eight inert, bidegree (2,2), exchange symmetry")
M=[Matrix.zeros(14,23) for j in range(3)]
for row in csv.DictReader(open("couplings.csv")):
    if row["f"]=="1110":
        M[int(row["sector"])][int(row["row"]),int(row["col"])]+=X[int(row["eta"])]*Rational(row["entry"])
assert set.union(*(A.free_symbols for A in M)).isdisjoint(set(u+v))
def ranks(label,dim,profile,expected):
    observed=tuple(M[k].subs(profile,simultaneous=True).rank() for k in (0,2,1))
    assert observed==expected
    print(label,dim,observed)
def zero(a):return {x:0 for x in a}
def S(expr):return re.sub(r'\*\*(\d+)',r'^(\1)',str(expr))
def singular(ring,body):
    inp='ring R=0,('+','.join(map(str,ring))+'),dp;\n'+body+'\nquit;\n'
    exe=os.environ.get("SINGULAR_BIN","Singular")
    pr=subprocess.run([exe,'-q'],input=inp,text=True,capture_output=True,check=True)
    assert '?' not in pr.stdout,pr.stdout
    return [int(l.strip())for l in pr.stdout.splitlines() if re.fullmatch('-?[0-9]+',l.strip())]
H=Matrix([[diff(W,i,j) for i in b+d]for j in b+d])
det=H.subs(zero(b+d)).subs({x:i+1 for i,x in enumerate(X)}).det()
assert det!=0
print("transverse determinant",det)
ranks("central",18,zero(b+d),(2,0,0))
for i in (2,0,1):
    A={b[i]:1}
    if i<2:A[p]=0
    vv=v[:4] if i==2 else v
    T=Matrix([[diff(W,x,y).subs(A) for y in d] for x in vv])
    assert diff(W,v[4]).subs(zero(d))==p**2*v[4]
    for j in d:
        e=diff(W,j).subs(zero(d)).subs(A)
        if i==2:e=e.subs(v[4],0)
        assert expand(e-sum(T[l,d.index(j)]*x for l,x in enumerate(vv)))==0
    R=sorted(T.free_symbols,key=str)
    code='matrix A[%d][3]='%len(vv)+','.join(map(S,T))+';\n'
    # A common height-one component would divide all maximal minors.
    from sympy import gcd_list
    from itertools import combinations
    minors=[T[list(rows),:].det() for rows in combinations(range(len(vv)),3)]
    assert gcd_list(minors)==1
    # Every returned polynomial is in its minors ideal. The monomial
    # ideal of their leading terms can only overestimate the dimension.
    code+='degBound=8;\n'
    for j in (2,1):
        code+='ideal I%d=minor(A,%d);ideal J%d=lead(std(I%d));degBound=0;print(dim(std(J%d)));degBound=8;\n'%(j,j,j,j,j)
    dims=singular(R,code)
    assert len(dims)==2 and dims[0]<=len(R)-3 and dims[1]<=len(R)-4,dims
    print("pivot",b[i],"base",len(R),"rank <=2,1,0 dimensions at most",[len(R)-2]+dims)
ranks("first_nonzero_p",17,zero(d),(4,2,0))
ranks("second_nonzero_h",17,zero(b),(4,0,2))
ranks("first_zero_p",17,zero(d+[p]),(3,1,0))
ranks("second_zero_h",17,zero(b+[h]),(3,0,1))
ring=sorted(U+V,key=lambda x:X.index(x))
def chart(assign,targets):
    code='poly W='+S(W)+';ideal I=jacob(W);\n'
    sub='I'
    for x,y in assign.items():sub='subst('+sub+','+S(x)+','+S(y)+')'
    code+='ideal J='+sub+','+','.join(S(x-y)for x,y in assign.items())+';\n'
    code+='option(redSB);ideal G=std(J);print(dim(G));\n'
    for g in targets:code+='print(int(reduce(poly('+S(g)+'),G)==0));\n'
    return singular(ring,code)
for assign in ({h:0,p:1,s:1},{h:0,p:1,s:0,t:1}):
    assert chart(assign,[])==[-1]
    print("empty chart",assign)
assign={p:0,h:0,q:1,s:1}
assert chart(assign,[1+r*t])==[3,1]
assign[t]=-1/r
A=X[2];B=r*X[9]
vars=[X[i] for i in (3,4,5,8,10,11)]
eqs=[diff(W,y).subs(assign,simultaneous=True)for y in u+v]
D=Matrix(eqs).jacobian(vars)
rows=list(D.T.rref()[1])
minor=factor(D[rows,:].det())
assert minor!=0 and not minor.as_coeff_Mul()[1].is_Add
print("mixed chart",assign,"linear minor",minor)
sol=solve(eqs,vars,dict=True)[0]
print("linear",sol)
T=r**3
for y in U+V:
    w=diff(W,y).subs(assign,simultaneous=True).subs(sol,simultaneous=True)
    target=0
    if y==h:target=((T-1)*(A*B+1)-2*A*(T+1))/r
    if y==p:target=((T+1)*(A*B+1)-2*B*(T-1))/r**2
    assert cancel(w-target)==0
ranks("mixed",13,assign,(4,1,1))
last={p:0,h:0,q:1,s:0,t:1}
targets=[X[19],r,X[14],X[9]+X[11],X[8],X[4]+X[11],X[3],X[2]-X[11],(X[11]+1)**2]
assert chart(last,targets)==[2]+[1]*len(targets)
print("endpoint",last,"necessary relations",targets)
print("all checks on x22*x23=0 passed")
assert chart({q:0,r:1,p:0,s:0,t:1,h:0},[])==[-1]
print("double endpoint excluded")
top=Matrix([[diff(W,x,y).subs({q:1,r:0,p:0})for y in d]for x in v[:4]])
assert top.rank()==3
print("generic fourth-row truncation at b=(1,0,0) has rank 3")
