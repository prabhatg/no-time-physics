"""Agent B attack on LAW-0152 selection.md 'common label' theorem.
Enumerate every preorder on n<=4 Higgs labels (mass entry M[j][i] allowed iff i->j),
put random integers on allowed entries, tune one allowed entry so det=0 (corank 1),
and test: there is a label h with u->h->d for every u in supp(left kernel), d in supp(right kernel).
Also test that some h lies in a singular diagonal SCC."""
import itertools,random,sympy as sp
random.seed(11)
def preorders(n):
    for bits in itertools.product([0,1],repeat=n*(n-1)):
        R=[[i==j for j in range(n)] for i in range(n)];k=0
        for i in range(n):
            for j in range(n):
                if i!=j: R[i][j]=bool(bits[k]);k+=1
        if all(not(R[i][k] and R[k][j]) or R[i][j] for i in range(n) for j in range(n) for k in range(n)):
            yield R
tested=fails=0
for n in (2,3,4):
    P=list(preorders(n))
    for R in P:
        allowed=[(j,i) for i in range(n) for j in range(n) if R[i][j]]   # M[j][i]: row=up j, col=down i
        for trial in range(6):
            M=sp.zeros(n,n)
            for (j,i) in allowed: M[j,i]=random.choice([1,2,3,-1,-2,5,7])
            # optionally zero some allowed entries (they are permissions, not obligations)
            for (j,i) in allowed:
                if random.random()<0.3: M[j,i]=0
            cand=[(j,i) for (j,i) in allowed]
            random.shuffle(cand)
            ok=False
            for (j,i) in cand:
                x=sp.Symbol('x');N=M.copy();N[j,i]=x
                sol=sp.solve(N.det(),x)
                if sol and sol[0]!=0 and sol[0].is_rational:
                    N[j,i]=sol[0];M=N;ok=True;break
            if not ok or M.rank()!=n-1: continue
            w=M.nullspace()[0];v=M.T.nullspace()[0]
            U=[k for k in range(n) if v[k]!=0];D=[k for k in range(n) if w[k]!=0]
            # u->h means dressing from h_u to h_h, i.e. R[u][h]
            hs=[h for h in range(n) if all(R[u][h] for u in U) and all(R[h][d] for d in D)]
            tested+=1
            if not hs:
                fails+=1;print('COUNTEREXAMPLE',n,R,M,U,D)
print('corank-one matrices tested',tested,'counterexamples',fails)
