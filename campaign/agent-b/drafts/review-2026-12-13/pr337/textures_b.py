"""Agent B: independent U(1)^5 selection-rule analysis of the line-bundle model CICY 6732 (arXiv:1202.1757 sec. 3.1),
the LAW-0151 (PR #337) benchmark. Charges: line bundle L_a carries e_a; charges are defined modulo the diagonal
(1,1,1,1,1) (S(U(1)^5)). Multiplets (from the cohomology table in A's benchmark.md, which matches the paper's spectrum):
  tens 10_a from L_a, a = 3,4,5 (charge e_a);  family 5bar from L_a L_b: F12 (one family), F45 (two families);
  Higgs: H_d (5bar) from F34, F35 (charge e_3+e_i), H_u (5) from the dual classes (charge -e_3-e_i);
  bundle-moduli singlets S_ab = L_a L_b^{-1} (charge e_a - e_b) with H^1 != 0: S21,S42,S52,S43,S53,S45,S54.
An operator with total charge c is allowed with arbitrary singlet dressing iff c + sum n_ab (e_a - e_b) = k*diag has a
solution in nonnegative integers n_ab (any k). Solved exactly with z3 (no degree cut-off)."""
import itertools, z3
e=lambda *idx: tuple(sum(1 for i in idx if i==a) for a in range(1,6))
add=lambda *v: tuple(map(sum,zip(*v)))
neg=lambda v: tuple(-x for x in v)
S={'S21':(2,1),'S42':(4,2),'S52':(5,2),'S43':(4,3),'S53':(5,3),'S45':(4,5),'S54':(5,4)}
def allowed(c,singlets=True):
    s=z3.Solver(); n={k:z3.Int(k) for k in S}; kk=z3.Int('k')
    for v in n.values(): s.add(v>=0)
    if not singlets:
        for v in n.values(): s.add(v==0)
    for a in range(1,6):
        s.add(c[a-1]+sum(n[name]*((a==i)-(a==j)) for name,(i,j) in S.items())==kk)
    if s.check()==z3.sat:
        m=s.model(); return {k:m[v].as_long() for k,v in n.items() if m[v].as_long()}
    return None
T={a:e(a) for a in (3,4,5)}
F={'F12':e(1,2),'F45':e(4,5)}
Hd={'Hd34':e(3,4),'Hd35':e(3,5)}; Hu={'Hu34':neg(e(3,4)),'Hu35':neg(e(3,5))}
for dress in (False,True):
    tag='with arbitrary singlet dressing' if dress else 'bare (Abelian locus)'
    print('==',tag)
    up=[[ ''.join('1' if any(allowed(add(T[a],T[b],Hu[h]),dress) is not None for h in Hu) else '0' for b in (3,4,5))] for a in (3,4,5)]
    print('up Yukawa 10_a 10_b H_u, rows a=3,4,5:',[r[0] for r in up])
    dn=[''.join('1' if any(allowed(add(T[a],F[f],Hd[h]),dress) is not None for h in Hd) else '0' for f in ('F12','F45')) for a in (3,4,5)]
    print('down Yukawa 10_a 5bar_f H_d, rows a=3,4,5, cols (F12,F45):',dn,' -> down rank <= 1' if all(r[1]=='0' for r in dn) else '')
    print('mu terms H_u H_d:',{(u,d):allowed(add(Hu[u],Hd[d]),dress) is not None for u in Hu for d in Hd})
    dim4={}
    for a in (3,4,5):
        for f,g in itertools.combinations_with_replacement(F,2):
            dim4[(a,f,g)]=allowed(add(T[a],F[f],F[g]),dress)
    print('dimension-4 10_a 5bar 5bar (QLd^c, u^c d^c d^c, LLe^c) allowed:',[k for k,v in dim4.items() if v is not None])
    dim5={}
    for a,b,c in itertools.combinations_with_replacement((3,4,5),3):
        for f in F:
            dim5[(a,b,c,f)]=allowed(add(T[a],T[b],T[c],F[f]),dress)
    print('dimension-5 10 10 10 5bar (QQQL, u^c u^c d^c e^c) allowed:',[k for k,v in dim5.items() if v is not None])
print('example dressings:', 'T3 T3 Hu34 ->',allowed(add(T[3],T[3],Hu['Hu34'])),'; Hu34 Hd35 ->',allowed(add(Hu['Hu34'],Hd['Hd35'])),'; Hu35 Hd34 ->',allowed(add(Hu['Hu35'],Hd['Hd34'])))
# QCD Landau pole if the protected colored pairs stay light (one loop)
import math
a3=1/0.1179; mz=91.19
ainv_TeV=a3+7/(2*math.pi)*math.log(1000/mz)   # SM b3 = -7, d(alpha^-1)/dlnmu = -b/(2pi)
for pq,pu in ((4,4),):
    b=-3+2*pq+pu   # MSSM b3=-3 plus pairs (A's formula)
    print('alpha3^-1(1 TeV) = %.2f; with b3 = %d above 1 TeV, alpha3^-1 reaches 1 at Lambda/1TeV = %.0f'%(ainv_TeV,b,math.exp(2*math.pi*(ainv_TeV-1)/b)))
