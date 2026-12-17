"""Independent Z3 and brute-force enumeration, plus exact polynomial witnesses."""
from itertools import permutations, combinations_with_replacement, product
import math
from collections import Counter
import z3 as z
import sympy as s

def query(solver,label,want):
    ans=solver.check()
    print(label,ans)
    assert str(ans)==want
def count(rows,cols,n):
    def multiplicity(seq):
        return math.factorial(n)//math.prod(math.factorial(k) for k in Counter(seq).values())
    return multiplicity(rows)*multiplicity(cols)
def scan(n):
    # w_ij = a_i + b_j, with qL_i = -a_i, qR_j = -b_j.
    a=z.IntVector('a',n); b=z.IntVector('b',n)
    w=[[x+y for y in b] for x in a]
    perms=list(permutations(range(n)))
    terms=[[w[i][j] for i,j in enumerate(pm)] for pm in perms]
    bare=[[x==0 for x in t] for t in terms]
    one=z.And(z.Or([z.PbGe([(x,1) for x in row],n-1) for row in bare]),
              z.Not(z.Or([z.And(row) for row in bare])))
    def full(k):
        return z.Or([z.And([z.Abs(x)<=k for x in row]) for row in terms])
    def leading(k):
        return z.Or([z.Sum([z.Abs(x) for x in row])==k for row in terms])
    total=z.Sum(a+b)
    # Unbounded offsets. Even if |w|>2 is absent, unit winding forces a direct edge.
    for sign in [1,-1]:
        r=z.Solver();r.add(one,total==sign,z.Not(leading(1)))
        query(r,'n%d generic linear missing w%+d'%(n,sign),'unsat')
    r=z.Solver(); r.add(one,total==2,full(1),z.Not(leading(1)))
    query(r,'n%d quadratic onset allowed'%n,'sat')
    # Allow the only projected linear term to be omitted by hand.
    r=z.Solver()
    allw=[x for row in w for x in row]
    limits=[z.Abs(x)<=2 for x in allw]
    r.add(*limits,one,total==1,leading(3),
          z.Sum([z.If(z.Sum([z.Abs(x) for x in row])==1,1,0) for row in terms])==1)
    query(r,'n%d unique linear plus cubic path'%n,'sat' if n==2 else 'unsat')
    # A net +1 with two bare nulls can instead be built from -1 and +2.
    r=z.Solver();r.add(*limits,total==1,full(2),z.Not(leading(1)),z.Not(one))
    query(r,'n%d multiple bare nulls'%n,'sat')
    # Enumeration of complete in-range matrices, up to row and column permutations.
    r=z.Solver();r.add(*limits,a[0]==0)
    for vec in [a,b]:
        for i in range(1,n): r.add(vec[i]>=vec[i-1])
    got=set()
    while r.check()==z.sat:
        md=r.model(); vals=tuple(md.eval(x).as_long() for x in a+b)
        assert vals not in got
        got.add(vals)
        r.add(z.Or([x!=v for x,v in zip(a+b,vals)]))
    query(r,'n%d all matrices blocked'%n,'unsat')
    brute={ (0,)+u+v for u in combinations_with_replacement(range(5),n-1)
            for v in combinations_with_replacement(range(-2,3),n) if u[-1]+v[-1]<=2}
    assert brute==got
    rows=Counter(); labelled=Counter()
    for key in sorted(got):
        aa,bb=key[:n],key[n:]
        costs=[sum(abs(aa[i]+bb[j]) for i,j in enumerate(pm)) for pm in perms]
        ranks=[sum(aa[i]+bb[j]==0 for i,j in enumerate(pm)) for pm in perms]
        m=count(aa,bb,n)
        flags={'all':True,'one_null':max(ranks)==n-1,'w1':sum(key)==1,
               'w1_one_null':sum(key)==1 and max(ranks)==n-1,
               'w2_one_null':sum(key)==2 and max(ranks)==n-1}
        flags['w1_forced_linear']=flags['w1_one_null'] and min(costs)==1
        flags['w1_unique_linear']=flags['w1_one_null'] and costs.count(1)==1
        flags['w1_cubic_path']=flags['w1_one_null'] and 3 in costs
        flags['w1_multiple_linear']=flags['w1_one_null'] and costs.count(1)>1
        for label,ok in flags.items():
            rows[label]+=int(ok);labelled[label]+=m*int(ok)
    print('size',n,'canonical labelled')
    for k in rows:print(k,rows[k],labelled[k])
    assert rows['w1_one_null']==rows['w1_forced_linear']
for n in [2,3]:scan(n)

# A real affine three-pair witness with all allowed coefficients nonzero.
a,b,c,d=z.Ints('u v w z')
r=z.Solver()
for x in [a,b,c,d]:r.add(x>=1,x<=4)
r.add(a<b,b<c,c<d,a-b-c+d==0,a*d!=b*c)
query(r,'nonzero affine cancellation','sat')
print('ordered nonzero coefficients',*[r.model().eval(x) for x in [a,b,c,d]])
# For a 2x2 texture with a cubic path, unit winding and one bare null,
# excluding more than one linear path makes cancellation impossible.
a2,b2,c2,d2=z.Ints('a2 b2 c2 d2')
r=z.Solver()
r.add(a2+d2==1,b2+c2==1,z.Abs(a2)+z.Abs(d2)==3,
      z.Abs(b2)+z.Abs(c2)==3,z.Or(a2==0,b2==0,c2==0,d2==0))
query(r,'2x2 both paths cubic with bare pair','unsat')
t,q,delta=s.symbols('t q delta',real=True)
C=s.Matrix([[t,2*t,1],[3*t,(4+delta)*t,1],[1,1,q]])
assert C.subs({t:0,q:0}).rank()==2
assert s.expand(C.det()-((delta-2)*t**2*q-delta*t))==0
v=s.Matrix([1,-1,0])
assert (v.T*C.diff(t)*v)[0]==delta
print('full determinant',s.factor(C.det()),'projected derivative',delta/2)
M=C.subs({t:1,q:1,delta:0})
roots=(M.T*M).charpoly().as_poly().intervals(eps=s.Rational(1,10**20))
print('cold singular values',*[s.N(s.sqrt((l+h)/2),11) for (l,h),n in roots])
print('small real-ray comparison')
for dval,h in product([s.Rational(0),s.Rational(1,100)],[s.Rational(1,10),s.Rational(1,100),s.Rational(1,1000)]):
    m=C.subs({t:h,q:h,delta:dval})
    (l,u),_= (m.T*m).charpoly().as_poly().intervals(eps=s.Rational(1,10**36))[0]
    print('delta',dval,'ray',h,'light/t',s.N(s.sqrt((l+u)/2)/h,10))
