"""Agent B: independent rebuild of A's LAW-0150 fifth bundle row with a first X1 velocity (PR #335,
velocity/five.log: (K^T R5)_9 = xi^2/6, (K^T R5)_10 = -2 xi T/3), using Agent B's own Python jet
builder on the shared cochain library (A's C++ jet.cpp is not used).
Joint jet: bundle a = a16 + 3 a21 + a24 at order one, shape X1 = xi t (xi = 1), all other velocities 0.
R_m = sum_i A_i A_{m-i} + U_X1 A_{m-1};  A_m = -primitive(R_m) + closed repairs (image classes
repaired two orders earlier with a pivot solver; any cokernel class is reported)."""
import sys, time, gc
from fractions import Fraction as F
from variation import Base, combine
from obstruction import mul, add, compute, char
from physics.fterms import dual_vector
import sympy as sp
t0=time.time()
xi=F(sys.argv[1]) if len(sys.argv)>1 else F(1)
base=Base('0111'); a=base.A; UX1=base.pars['X1']
duals=[dual_vector(v) for v in base.A]
lifts=[base.lift(v) for u,v in compute(base.M,True)[0][2].items() if not char(u)]
P=sp.Matrix([[sum(cc*col.get(u,0) for u,cc in d.items()) for d in duals] for col in lifts])
xs=sp.symbols('s0:26'); pc=sp.zeros(26,1)
for line in open('branches/cubic0111.csv'):
    i_,j_,k_,l_,c_=map(sp.Rational,line.split()); pc[i_]+=c_*xs[j_]*xs[k_]*xs[l_]
J=pc.jacobian(xs).subs({u:{16:1,21:3,24:1}.get(n,0) for n,u in enumerate(xs)})
piv=J.rref()[1]; Jpp=J.extract(list(piv),list(piv))
def vec2coch(v):
    idx=[i for i in range(26) if v[i]]
    return combine([a[i] for i in idx],[v[i] for i in idx]) if idx else {}
def jsolve(r):
    s=Jpp.LUsolve(sp.Matrix([r[i] for i in piv])); d=[F(0)]*26
    for k_,i_ in enumerate(piv): n_,dd=sp.fraction(s[k_]); d[i_]=F(int(n_),int(dd))
    if J*sp.Matrix([sp.Rational(v.numerator,v.denominator) for v in d])!=sp.Matrix(r): return None
    return d
Kb={0:{0:1},1:{2:1},2:{4:1},3:{6:1},4:{8:1},5:{10:1},6:{9:-1,11:1},7:{12:1},8:{14:1},9:{16:1},
    10:{7:F(5,2),17:1},11:{18:1},12:{20:1},13:{3:F(1,3),5:F(1,3),19:F(1,3),21:1},14:{3:-1,5:-1,19:-1,24:1}}
assert all(J*sp.Matrix([sp.Rational(str(Kb[c].get(i,0))) for i in range(26)])==sp.zeros(26,1) for c in Kb)
import random
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 0)
extra={}
if len(sys.argv)>2:
    for o in (2,3):
        v=[F(0)]*26
        for c in Kb:
            r_=F(random.randint(-3,3),random.randint(1,3))
            for i_,cc in Kb[c].items(): v[i_]+=r_*F(cc)
        extra[o]=vec2coch(v); print('random kernel addition at order',o,[(i,str(x)) for i,x in enumerate(v) if x],flush=True)
for attempt in range(6):
    A=[None,combine((a[16],a[21],a[24]),(1,3,1))]; bad=None
    for n in range(2,6):
        R=mul(A[n-1],A[1]) if n==2 else {}
        if n>2:
            for i in range(1,n): add(R,mul(A[i],A[n-i]))
        add(R,UX1.delta(A[n-1]),xi)
        rows=(base.coord(R).T*P).T
        if any(rows):
            print('order',n,'class rows',[(j,str(rows[j])) for j in range(26) if rows[j]],flush=True)
            if n==5: break
            d=jsolve(list(rows))
            if d is None:
                print('order',n,'COKERNEL class (not in image of J)',flush=True); raise SystemExit
            e=extra.setdefault(n-2,{}); add(e,vec2coch(d)); bad=n; break
        z=base.solve({u:-v for u,v in R.items()})
        if n-0 in extra: add(z,extra[n])
        A.append(z); print('order',n,'exact',len(z),round(time.time()-t0),'s',flush=True)
        del R; gc.collect()
    if bad is None: break
    print('repaired order',bad,'at order',bad-2,flush=True)
proj=[sum(sp.Rational(str(c))*rows[i] for i,c in Kb[k].items()) for k in range(15)]
print('K^T R5 (y-basis 0..14):',[(k,str(v)) for k,v in enumerate(proj) if v])
print('done',round(time.time()-t0),'s')
