"""Counterexample searches. Paired lifting identities over reals, followed by
an exact symbolic path recurrence with 6 times the degree-normalized coin."""
from z3 import *
from circuit import edges
from collections import Counter
counts=Counter()
def check(label,claim,status=unsat):
    s=Solver()
    s.add(claim)
    r=s.check()
    assert r==status,(label,r)
    counts[str(r)]+=1
    print(label,r)
# Arbitrary physical incident wave per sheet orbit. The 20 endpoint at
# node 0 is in the opposite copy for crossed wiring. Use local port labels.
def endpoint_table(b):
    e=edges(b)
    return [(v,2*(k%7)+j) for k,pair in enumerate(e) for j,v in enumerate(pair)]+[('A',14),('B',15)]
def lift(b):
    ports=endpoint_table(b)
    t=[Real('x%d'%i) for i in range(16)]
    out=[]
    for v,r in ports:
        root=v[0]
        def orbit(i):
            return 99 if i>=14 else i
        # A,B invariant mixer: simultaneous exchange of their paired arms.
        # Write the result on equal inputs in common local port coordinates.
        def entry(w,c):
            same=(r>=14 or c>=14 or v not in ('A','B') or w==v)
            return Real('J%s_%s_%s_%s'%(root,orbit(r),orbit(c),same))
        out.append(sum(entry(w,c)*t[c] for w,c in ports if w==v))
    return out
# Full arm exchange at A,B allows distinct diagonal and off-diagonal elements.
def common(b):
    ports=endpoint_table(b)
    out=lift(b)
    for i,(v,r) in enumerate(ports[:28]):
        if v in ('A','B'):
            k=14 if v=='A' else 15
            out[i]=(Real(v+'diag')+Real(v+'other'))*Real('x%d'%r)+Real(v+'src')*Real('x%d'%k)
    y=[]
    for i in range(28):
        edge=(i//2)%7
        y.append(sum(Real('P%d_%d_%d'%(edge,i%2,j))*out[i//2*2+j] for j in (0,1)))
    return out+y
a,c=common(0),common(1)
check('one_step_cross_equals_straight',Or([u!=v for u,v in zip(a,c)]))
for name,x in [('straight',a),('crossed',c)]:
    check(name+'_paired_subspace',Or([x[i]!=x[i+14] for i in list(range(14))+list(range(30,44))]))
g=Real('g')
def series(b,src,dst):
    ports=endpoint_table(b)
    y=[IntVal(int(i==src)) for i in range(30)]
    a=[]
    for k in range(8):
        z=[]
        for i,(v,_) in enumerate(ports):
            inc=[y[j] for j,(w,_) in enumerate(ports) if w==v]
            z.append(simplify((12//len(inc))*sum(inc)-6*y[i],som=True))
        a.append(z[dst]/RealVal(6**(k+1)))
        y=[simplify(z[i^1]*(g if i//2==3 else 1),som=True) for i in range(28)]+[0,0]
    return a
for src in (28,29):
    dst=57-src
    x,y=[series(i,src,dst) for i in (0,1)]
    check('before7_'+str(src),Or([u!=v for u,v in zip(x[:7],y[:7])]))
    check('straight7_'+str(src),216*x[7]!=17+36*g-6*g*g)
    check('crossed7_'+str(src),216*y[7]!=11+48*g-12*g*g)
    check('distinct7_'+str(src),And(g!=1,x[7]==y[7]))
    check('reversal7_'+str(src),And(g==-1,9*(x[7]-y[7])!=1))
    check('reverse_witness_'+str(src),And(g==-1,x[7]!=y[7]),sat)
d,e,r=Reals('d e r')
check('edge_tolerance',And(19*e<=200*d,d<=RealVal('.000475'),e>RealVal('.005')))
check('scalar_midpoint',And(2*r<d,e<=r,e>=d-e))
check('ambiguous',And(d==2*r,e==r,e==d-e,d>0),sat)
print('totals',dict(counts))
