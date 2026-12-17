from z3 import Ints,Solver,sat,unsat,Or
def solve():
    p=Ints("Dp Up Qp Lp Ep");n=Ints("Dm Um Qm Lm Em")
    d,u,q,l,e=[a-b for a,b in zip(p,n)]
    s=Solver()
    s.add(*[a>=0 for a in p+n],sum(p+n)<=6,p[0]>=1,p[3]>=1,
          d+u+2*q==1,3*q+l==1,2*d+8*u+q+3*l+6*e==5)
    rows=[]
    while s.check()==sat:
        m=s.model();r=tuple(m[v].as_long() for v in p+n);rows.append(r)
        s.add(Or(*[a!=b for a,b in zip(p+n,r)]))
    assert s.check()==unsat
    return sorted(rows)
def tag(row):
    return ''.join(a*(b+c) for a,b,c in zip('DUQLE',row[:5],row[5:]))
if __name__=='__main__':
    for r in solve():print(tag(r),*r)
