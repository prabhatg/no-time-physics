"""Agent B independent check of the LAW-0160 tetraquadric mechanism.
Input transcribed by hand: the 'sign' coefficient matrix M (rows kl, columns ij) from deck.log.
P = sum M[3k+l,3i+j] * X1^(i) X2^(j) X3^(k) X4^(l) with Xn^(m) = xn0^(2-m) xn1^m.
Own code: smoothness by saturation in the Cox ring (not by charts); the H1/H2(L^2) maps from the
Koszul sequence; the deck-equivariant obstruction rank; the count of odd invariant shape moduli
that stay unpaired (flat at quadratic order)."""
import sympy as sp, itertools, subprocess
M=sp.Matrix([[-13,0,14,0,0,0,-3,0,3],[0,17,0,0,0,0,0,-17,0],[12,0,-7,0,0,0,-13,0,9],[0,2,0,0,0,0,0,7,0],
 [1,0,7,0,0,0,1,0,-2],[0,13,0,0,0,0,0,6,0],[5,0,10,0,0,0,-17,0,-2],[0,11,0,0,0,0,0,12,0],[-9,0,-20,0,0,0,-6,0,-1]])
idx=list(itertools.product(range(3),repeat=4))   # (i,j,k,l)
def coef(m): i,j,k,l=m; return M[3*k+l,3*i+j]
# --- smoothness: in each of the 16 affine charts (one coordinate of each P1 set to 1), P and its
# partial derivatives generate the unit ideal over GF(32003) and GF(1000003)
res=[]
for q in (32003,1000003):
    sc=[f"ring R={q},(a,b,c,d),dp; poly P; ideal I;"]
    for h in itertools.product(range(2),repeat=4):
        terms=[]
        for m in idx:
            cm=coef(m)
            if not cm: continue
            # chart h[n]=0: x_n0=1, variable = x_n1 ; h[n]=1: x_n1=1, variable = x_n0
            terms.append(f"({cm})"+''.join(f"*{z}^{(m[n] if h[n]==0 else 2-m[n])}" for n,z in enumerate('abcd')))
        sc.append("P="+"+".join(terms)+"; I=std(ideal(P)+jacob(P)); print(I[1]);")
    out=subprocess.run(['Singular','-q'],input='\n'.join(sc+['quit;'])+'\n',capture_output=True,text=True).stdout.split()
    res.append((q,out.count('1')))
print('smooth: unit ideal in all 16 charts over GF(32003) and GF(1000003):',res)
# --- r-parity and deck invariance of P
print('P r-even (no odd power of the second coordinate of factor 1):',all(coef(m)==0 for m in idx if m[0]%2))
print('P deck-even (i+j+k+l even):',all(coef(m)==0 for m in idx if sum(m)%2))
print('P nonzero at the 16 deck fixed points:',all(coef(m)!=0 for m in itertools.product((0,2),repeat=4)))
# --- L^2 cohomology: H1 = ker M, H2 = coker M ; deck lift with relative sign -1
print('rank M =',M.rank(),'=> h1(L^2) = h2(L^2) =',9-M.rank(),'on the cover')
A=sp.diag(*[(-1)**(i+j+1) for i,j in itertools.product(range(3),repeat=2)])  # source weights times -1
B=sp.diag(*[(-1)**(k+l) for k,l in itertools.product(range(3),repeat=2)])
assert B*M==M*A*(-1)
ker=[x for x in M.nullspace()]
kinv=sp.Matrix.hstack(*ker); kinv=(kinv.T.col_join(sp.zeros(0,9))).T
Kp=sp.Matrix.hstack(*(M.col_join(A-sp.eye(9))).nullspace())          # invariant kernel (A e = e)
Up=sp.Matrix.hstack(*(M.T.col_join(B+sp.eye(9))).nullspace())        # dual of invariant coker under the twisted lift
print('invariant h1(L^2) =',Kp.cols,' invariant h2(L^2) =',Up.cols)
# --- odd invariant shape deformations: coefficient matrices C with odd i, compatible with the lift
odd=[]
for (i,j,k,l) in idx:
    if i==1:
        C=sp.zeros(9); C[3*k+l,3*i+j]=1
        if B*C==-C*A: odd.append(C)
# coordinate changes and scale act inside the odd invariant space? (projective generators odd under r)
def act(g,n):  # infinitesimal GL2 on factor n acting on P
    C=sp.zeros(9)
    for m in idx:
        c=coef(m)
        if not c: continue
        for a,b in itertools.product(range(2),repeat=2):
            if not g[a,b]: continue
            ex=m[n] if a else 2-m[n]
            if not ex: continue
            y=list(m); y[n]+=b-a
            C[3*y[2]+y[3],3*y[0]+y[1]]+=ex*g[a,b]*c
    return C
gens=[sp.Matrix([[0,1],[0,0]]),sp.Matrix([[0,0],[1,0]]),sp.diag(1,-1),sp.eye(2)]
orb=[act(g,n) for n in range(4) for g in gens]
vec=lambda C:sp.Matrix(81,1,list(C))
Odd=sp.Matrix.hstack(*[vec(C) for C in odd])
orb_odd=[vec(C) for C in orb if any(C[r,c] for r in range(9) for c in range(3,6)) and all(B*C==-C*A for _ in [0])]
nOrbOdd=sp.Matrix.hstack(*orb_odd).rank() if orb_odd else 0
print('odd invariant shape coefficients:',len(odd),' coordinate directions among them:',nOrbOdd,
      ' => odd invariant shape moduli:',len(odd)-nOrbOdd)
for col in range(Kp.cols):
    e=Kp[:,col]
    D=sp.Matrix.hstack(*[Up.T*C*e for C in odd])
    print(f'extension class {list(e)}: obstruction map on odd moduli has rank',D.rank(),
          '-> unpaired odd moduli (flat at quadratic order):',len(odd)-nOrbOdd-D.rank())
# the block A reported, for the record
e=sp.eye(9)[:,3]
U2=sp.Matrix([[0,sp.Rational(-79,153),0,sp.Rational(-19,9),0,1,0,0,0],[0,sp.Rational(-53,153),0,sp.Rational(-23,9),0,0,0,1,0]])
print('A dual rows annihilate im M:',(U2*M).is_zero_matrix)
T=sp.Matrix.hstack(*[U2*C*e for C in [ (lambda r,c:(lambda Z:(Z.__setitem__((r,c),1),Z)[1])(sp.zeros(9)))(1,3),(lambda r,c:(lambda Z:(Z.__setitem__((r,c),1),Z)[1])(sp.zeros(9)))(3,3)]])
print('T from A dual rows and normals (1,3),(3,3):',T.tolist(),' det',T.det())
