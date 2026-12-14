"""Agent B independent check of LAW-0162 (tetraquadric, five extensions).
Inputs transcribed from A's README and census.log: the 16 corner coefficients, the family
A12=tM, A23=tN, A13=tN^T R, A02=-t^2 M, A01=-t^2 R^T M, A03=-t^2 N^T R, Z=vec(A23)^T C^-1 vec(A01),
and the five extension classes. Own code for the flattenings, obstruction ranks and Jacobian."""
import sympy as sp, itertools
corner={'0000':-23,'0002':-17,'0020':-14,'0022':25,'0200':15,'0202':1,'0220':-4,'0222':26,
        '2000':21,'2002':-15,'2020':-21,'2022':3,'2200':-14,'2202':26,'2220':-28,'2222':-30}
def flat(P,S):
    """multiplication map H^2(O(-4 on S)) -> H^2(O(-2 on S, +2 off S)) as 9x9: columns = powers on S, rows = powers off S"""
    T=[a for a in range(4) if a not in S]; H=sp.zeros(9)
    for m,c in P.items():
        H[3*int(m[T[0]])+int(m[T[1]]),3*int(m[S[0]])+int(m[S[1]])]+=c
    return H
def family(M,R,N,t):
    P=dict(corner)
    A={(1,2):t*M,(2,3):t*N,(1,3):t*N.T*R,(0,2):-t**2*M,(0,1):-t**2*R.T*M,(0,3):-t**2*N.T*R}
    for (i,j),a in A.items():
        for x,y in itertools.product(range(2),repeat=2):
            rest=[l for l in range(4) if l not in (i,j)]
            key=['']*4; key[i]='1'; key[j]='1'; key[rest[0]]=str(2*x); key[rest[1]]=str(2*y)
            P[''.join(key)]=a[x,y]
    C=sp.Matrix(4,4,lambda r,c: corner['%d%d%d%d'%(2*(c//2),2*(c%2),2*(r//2),2*(r%2))])
    v=C.inv()*sp.Matrix(list(A[(0,1)]))
    P['1111']=(sp.Matrix(list(A[(2,3)])).T*v)[0]
    return P,v,C
def classes(R,t,v):
    out=[]
    for S,K in [((0,1),t*sp.eye(2)),((0,2),t*R)]:
        for l in (0,1):
            e=sp.zeros(9,1); e[3+2*l]=1
            for u in (0,1): e[6*u+1]=K[u,l]
            out.append((S,e))
    b=sp.zeros(9,1); b[4]=1
    for j,row in enumerate((0,2,6,8)): b[row]=-v[j]
    out.append(((0,1),b))
    return out
t=sp.Symbol('t'); M=sp.Matrix(2,2,sp.symbols('m0:4')); R=sp.Matrix(2,2,sp.symbols('r0:4')); N=sp.Matrix(2,2,sp.symbols('n0:4'))
P,v,C=family(M,R,N,t)
print('corner flattening det',C.det(),' number of nonzero coefficients',len(P))
ok=all((flat(P,S)*e).applyfunc(sp.expand).is_zero_matrix for S,e in classes(R,t,v))
print('all five extension classes stay in ker M along the whole family (symbolic):',ok)
# deck parity of each class (column power parity on S) and r-parity: classes have first power 1 -> check deck sector
for S,e in classes(R,t,v):
    par={ (i+j)%2 for k,(i,j) in enumerate(itertools.product(range(3),repeat=2)) if e[k]!=0 }
    print(' class on S=',S,' column parities present:',par)
# first-order obstruction rank at t=0 on the 13 odd (r-odd, deck-even) shape tangents
odd=[''.join(map(str,m)) for m in itertools.product(range(3),repeat=4) if m[0]==1 and sum(m)%2==0]
assert len(odd)==13
P0={k:sp.sympify(c).subs(t,0) for k,c in P.items()}
rows=[]
for S,e in classes(R,t,v):
    e0=e.subs(t,0)
    if e0.is_zero_matrix: continue
    M0=flat(P0,S); U=sp.Matrix.hstack(*M0.T.nullspace())
    blk=sp.Matrix.hstack(*[U.T*flat({m:1},S)*e0 for m in odd])
    rows.append(blk)
O=sp.Matrix.vstack(*rows)
print('stacked first-order obstruction on the 13 odd tangents: shape',O.shape,' rank',O.rank())
for drop in range(5):
    print('  rank without class',drop,':',sp.Matrix.vstack(*[r for k,r in enumerate(rows) if k!=drop]).rank())
# Jacobian of the odd coordinates along the family at M=R=N=I
par=list(M)+list(R)+list(N)+[t]
out=sp.Matrix([sp.sympify(P[m]) if m in P else 0 for m in odd])
J=out.jacobian(par).subs({**dict(zip(list(M)+list(R)+list(N),list(sp.eye(2))*3))})
print('det J =',sp.factor(J.det()))
# Fixed even shape, moving bundle parameter: hold A12,A13,A23 fixed, move t; R fixed, M,N scale by t0/t
t0=sp.Rational(1,100); M0=sp.Matrix([[1,sp.Rational(1,7)],[0,1]]); R0=sp.Matrix([[1,0],[sp.Rational(2,9),1]]); N0=sp.Matrix([[1,0],[0,sp.Rational(5,4)]])
for tt in [t0, 2*t0, sp.Rational(3,2)*t0]:
    Pt,vt,_=family(M0*t0/tt,R0,N0*t0/tt,tt)
    even=[Pt[k] for k in sorted(Pt) if k[0]!='1' and k not in corner]
    oddv=[sp.nsimplify(Pt.get(k,0)) for k in odd]
    okt=all((flat(Pt,S)*e).applyfunc(sp.simplify).is_zero_matrix for S,e in classes(R0,tt,vt))
    print(f' t={tt}: even blocks fixed {[str(x) for x in even[:3]]}...; odd A02[0,0]={Pt["1010"]}, Z={sp.N(Pt["1111"],6)}; classes holomorphic: {okt}')
