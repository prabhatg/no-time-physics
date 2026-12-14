"""Agent B independent check of LAW-0144 (PR #319), built from the stated geometric data only.
Tian-Yau quotient Y, m=3. Divisor basis (L,E,F) on each cubic surface, Q=diag(1,-3,-3), A=(3,-1,-1).
Triple intersections on Y: C(S_i,S_j,T_k)=Q_ij (T_k.B)/3*... as stated: two on one side, one on the other -> Q on the pair times (pairing of the lone one with the anticanonical class)/3.
"""
import sympy as sp, itertools
Q=sp.diag(1,-3,-3);A=sp.Matrix([3,-1,-1])
# 1) family identity: n = d1 d2/m, c(A) = 12 d1/m (Noether), so 144 n = m c(A) c(B) for any del Pezzo degrees
d1,d2,m=sp.symbols('d1 d2 m',positive=True)
n=d1*d2/m; cA=(d1*d2+d1*(12-d2))/m; cB=(d1*d2+d2*(12-d1))/m; chi=-2*d1*d2/m
print('1) c(A) =',sp.simplify(cA),' n + chi/2 =',sp.simplify(n+chi/2),' 144n - m c(A)c(B) =',sp.simplify(144*n-m*cA*cB))
print('   Tian-Yau d1=d2=3, m=3: n =',n.subs({d1:3,d2:3,m:3}),' c(A) =',cA.subs({d1:3,d2:3,m:3}),' chi =',chi.subs({d1:3,d2:3,m:3}))
print('   quintic check (not in this family): c.H = 50, n = 100 -> 144*100 vs c^2 =',144*100,50**2,' (no such relation outside the family)')
# 6D intersection tensor on Y
def pair(u,w): return (u.T*Q*w)[0]
basis=[('S',i) for i in range(3)]+[('T',i) for i in range(3)]
e3=[sp.Matrix([1 if j==i else 0 for j in range(3)]) for i in range(3)]
Cten={}
for a,b,c in itertools.product(range(6),repeat=3):
    sides=[basis[t][0] for t in (a,b,c)]
    if sides.count('S') in (0,3): Cten[(a,b,c)]=0;continue
    two='S' if sides.count('S')==2 else 'T'
    pr=[t for t in (a,b,c) if basis[t][0]==two];lone=[t for t in (a,b,c) if basis[t][0]!=two][0]
    Cten[(a,b,c)]=pair(e3[basis[pr[0]][1]],e3[basis[pr[1]][1]])*pair(e3[basis[lone][1]],A)/3
indep=len({tuple(sorted(k)) for k in Cten});nz=len({tuple(sorted(k)) for k,v in Cten.items() if v!=0})
print('   independent symmetric components',indep,' nonzero',nz)
X=sp.symbols('X0:6')
N=sum(Cten[k]*X[k[0]]*X[k[1]]*X[k[2]] for k in Cten)/6
c=sp.Matrix([12]*6)
def vec(s,u): return sp.Matrix(list(u)+[0,0,0]) if s=='S' else sp.Matrix([0,0,0]+list(u))
AA,BB=vec('S',A),vec('T',A)
def C3(u,v,w): return sum(Cten[k]*u[k[0]]*v[k[1]]*w[k[2]] for k in Cten)
print('   C(A,A,B) =',C3(AA,AA,BB),' c(A) from c=12 per basis:',(c.T*AA)[0],' -> c(D) = 4 C(A,B,D) for all D:',all(sp.simplify((c.T*sp.Matrix(v))[0]-4*C3(AA,BB,sp.Matrix(v)))==0 for v in sp.eye(6).columnspace()))
# 2) rival line-bundle sum
U=[sp.Matrix([-2,2,0]),sp.Matrix([-2,0,2]),sp.Matrix([4,-2,-2])]
D=[vec('S',u)+vec('T',u) for u in U]
J=sp.Matrix(sp.symbols('J0:6'))
c2V_J=sp.expand(-sp.Rational(1,2)*sum(C3(Di,Di,J) for Di in D))
print('2) rival: sum D_i =',list(sum(D,sp.zeros(6,1))),'  c2(V).J - c2(TY).J =',sp.simplify(c2V_J-(c.T*J)[0]),'  c3 ~ sum C(D,D,D) =',sum(C3(Di,Di,Di) for Di in D))
print('   all triples C(D_i,D_j,D_k) zero:',all(C3(D[i],D[j],D[k])==0 for i in range(3) for j in range(3) for k in range(3)),'  c(D_i):',[(c.T*Di)[0] for Di in D])
x,y=sp.symbols('x y',positive=True)
Xab=x*AA+y*BB
print('   slopes C(D_i,X,X) at X = xA+yB:',[sp.simplify(C3(Di,Xab,Xab)) for Di in D])
Xg=Xab+sp.Rational(1,20)*vec('S',sp.Matrix([-2,2,0]))
print('   slopes at a nearby Kahler class X = 2A+B + (-2,2,0)/20 on S:',[sp.nsimplify(C3(Di,Xg,Xg).subs({x:2,y:1})) for Di in D],' -> polystable only on the A,B locus')
B1=sp.Rational(1,2)*c  # visible source class B1 = c2(V)-c2(TY)/2 paired with D_i: c2(V).D_i - c(D_i)/2
print('   one-loop FI-type pairing D_i.B1 = c2(V).D_i - c(D_i)/2:',[sp.simplify(c2V_J.subs(dict(zip(J,Di)))-(c.T*Di)[0]/2) for Di in D])
# 3) Yukawa norm and the 1+sqrt3 zero
H=sp.hessian(-sp.log(N),X)
def I0_and_slope(rv):
    sub={X[i]:Xab.subs({x:rv,y:1})[i] for i in range(6)}
    G=sp.Matrix(H.subs(sub)).applyfunc(sp.nsimplify);Gi=G.inv();Nv=N.subs(sub)
    I=sum(Cten[(a,b,cc)]*Cten[(p,q,s)]*Gi[a,p]*Gi[b,q]*Gi[cc,s] for (a,b,cc) in Cten if Cten[(a,b,cc)]!=0 for (p,q,s) in Cten if Cten[(p,q,s)]!=0)/Nv**2
    return sp.nsimplify(sp.simplify(I)),G,Gi
def I0_at(Xv):
    sub={X[i]:Xv[i] for i in range(6)};G=sp.Matrix(H.subs(sub));Gi=G.inv();Nv=N.subs(sub)
    return sum(Cten[k1]*Cten[k2]*Gi[k1[0],k2[0]]*Gi[k1[1],k2[1]]*Gi[k1[2],k2[2]] for k1 in Cten if Cten[k1]!=0 for k2 in Cten if Cten[k2]!=0)/Nv**2
for rv in [1,2,3]:
    I0,G,Gi=I0_and_slope(rv);X0=Xab.subs({x:rv,y:1})
    v=Gi*c/(c.T*X0)[0]
    t=sp.symbols('t');slope=sp.nsimplify(sp.simplify(sp.diff(I0_at(X0-t*v),t).subs(t,0)))
    print(f'3) r={rv}: I0 = {I0}   dI/ddelta = d/dt I0(X - t v) = {slope}')
rs=sp.symbols('r',positive=True)
closed=3*rs*(rs**2-1)**2*(rs**2-2*rs-2)*(2*rs**2+2*rs-1)/(4*(rs**2+rs+1)**5)
print('   Agent A closed form at 2, 3:',closed.subs(rs,2),closed.subs(rs,3),'; zeros for r>1:',sp.solve(rs**2-2*rs-2,rs))
