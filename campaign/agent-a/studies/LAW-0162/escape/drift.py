"""Adversarial second-order test without importing the primary evaluator."""
from ast import literal_eval
from itertools import combinations,product
from pathlib import Path
import os,subprocess
import sympy as s
import z3
data=Path('../tetra/census.log').read_text().splitlines()
P=dict(literal_eval(next(x.split('nonzero ')[1] for x in data if x.startswith('shape sharp nonzero '))))
assert set(P)==set(map(''.join,product('02',repeat=4))) and all(P.values())
def matrix(eq,S):
    K=tuple(i for i in range(4) if i not in S)
    M=s.zeros(9)
    for m,c in eq.items():
        def ind(T):return 3*int(m[T[0]])+int(m[T[1]])
        M[ind(K),ind(S)]=c
    return M
plus=[0,2,4,6,8];minus=[1,3,5,7]
for S in combinations(range(4),2):
    M=matrix(P,S)
    H=M.extract(plus,plus)
    assert H.rank()==4 and not any(H[:,2]) and not any(H[2,:])
    assert M.rank()==4 and M.extract(minus,minus)==s.zeros(4)
    K=tuple(i for i in range(4) if i not in S)
    active={tuple(int(m[i]) for i in K) for m in product(range(3),repeat=4)
            if m[0]==1 and sum(m)%2==0 and sum(m[i] for i in S)%2==1}
    print('S',S,'plus rank',H.rank(),'odd support rows of minus',len(active))
    assert len(active)==(4 if 0 in S else 2)
# d-minus forward extensions span subspaces of dimensions n_i in the 2 label slots.
n=z3.Ints('n1 n2 n3')
solver=z3.Solver()
solver.add(*[z3.And(x>=0,x<=2) for x in n],sum(n)<=3)
solver.add(*[z3.Or(x==2,y==2) for x,y in combinations(n,2)])
res=solver.check()
print('cover all three matrices with <=3 forward minus classes',res)
assert res==z3.unsat
t=s.Symbol('t')
Q={**P,'0110':t,'1010':-t*t}
assert all(sum(map(int,m))%2==0 for m in Q)
rQ={m:(-1)**int(m[0])*v for m,v in Q.items()}
assert s.expand(rQ['1010']-Q['1010'])==2*t*t
print('deck parity even, rP-P on 1010',rQ['1010']-Q['1010'])
A=s.eye(9)
for S,col in [((0,1),3),((0,1),5),((0,1),4),((0,2),3),((0,2),5)]:
    M=matrix(Q,S)
    old=A[:,col]
    new=old+(t*A[:,1] if S==(0,1) and col==3 else s.zeros(9,1))
    sign=1 if col in plus else -1
    parity=s.diag(*[1 if i in plus else -1 for i in range(9)])
    assert parity*new==sign*new and new[col]==1 and M*new==s.zeros(9,1)
    expected=-t*t*A[:,3] if S==(0,1) and col==3 else s.zeros(9,1)
    assert M*old==expected
    print(S,col,'old residual',list(M*old),'transported residual',list(M*new))
# Additional sample only. Local persistence follows from openness.
for p in [10009,10039]:
    script=[f'ring R={p},(a,b,c,d),dp; poly P; ideal I;']
    for chart in product([0,1],repeat=4):
        terms=[]
        for m,v in Q.items():
            term=str(int(s.sympify(v).subs(t,1)))
            for i,(x,h) in enumerate(zip('abcd',chart)):
                term+=f'*{x}^{2-int(m[i]) if h else int(m[i])}'
            terms.append(term)
        script.append('P='+('+'.join(terms)).replace('+-','-')+';I=std(ideal(P)+jacob(P)); print(I[1]);')
    out=subprocess.run([os.getenv('SINGULAR','Singular'),'-q'],input='\n'.join(script+['quit;'])+'\n',text=True,capture_output=True,check=True)
    vals=[x for x in out.stdout.splitlines() if x and not x.startswith('//')]
    print('t=1',p,'unit patches',sum(x=='1' for x in vals))
    assert vals==['1']*16
