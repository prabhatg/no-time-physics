"""All binary process functions. Test joint closure by uniqueness of consistent histories."""
from itertools import product,permutations
from collections import Counter
from z3 import And,Or,Not,If,Bool,BoolVal,Solver,sat,unsat,is_true
def edges(n):
    U=list(product((0,1),repeat=n))
    f=[{u[:i]+u[i+1:]:Bool('f%d_%d_%s'%(n,i,str(u[:i]+u[i+1:]))) for u in U} for i in range(n)]
    def at(i,u):return f[i][u[:i]+u[i+1:]]
    table=[v for row in f for v in row.values()]
    # Distinct outgoing words u and v can coexist iff all changed
    # sites have different returning flags. Forbid this for every pair.
    s=Solver()
    for j,v in enumerate(U):
        for u in U[:j]:
            s.add(Or(*[at(i,u)==at(i,v) for i in range(n) if u[i]!=v[i]]))
    e={(i,j):Or(*[at(j,u)!=at(j,u[:i]+(1,)+u[i+1:]) for u in U if u[i]==0])
       for i in range(n) for j in range(n) if i!=j}
    def cycles(k):
        return Or(*[And(*[e[a,b] for a,b in zip(t,t[1:]+t[:1])]) for t in permutations(range(n),k) if t[0]==min(t)])
    if n==3:
        # Exhaust all 4096 candidates independently, using 64 possible local maps.
        bits=list(product((0,1),repeat=4))
        valid=set()
        for rows in product(bits,repeat=3):
            flags=[[rows[i][2*v[0]+v[1]] for i in range(3) for v in [u[:i]+u[i+1:]]] for u in U]
            if all(sum(all(u[i]==g[i][a[i]] for i in range(3)) for u,a in zip(U,flags))==1
                   for g in product(list(product((0,1),repeat=2)),repeat=3)):
                valid.add(tuple(b for row in rows for b in row))
        counts=Counter()
        seen=set()
        c2,c3=cycles(2),cycles(3)
        while s.check()==sat:
            m=s.model()
            t=tuple(int(is_true(m.eval(x,model_completion=True))) for x in table)
            seen.add(t)
            counts[2 if is_true(m.eval(c2)) else 3 if is_true(m.eval(c3)) else 0]+=1
            s.add(Or(*[x!=bool(v) for x,v in zip(table,t)]))
        assert seen==valid and s.check()==unsat
        print('three: SAT tables',len(seen),'then UNSAT. independent enumeration matches.')
        print('acyclic',counts[0],'shortest cycle 2',counts[2],'shortest cycle 3',counts[3])
    else:
        for k in (2,3,4):
            s.push()
            s.add(cycles(k),*[Not(cycles(j)) for j in range(2,k)])
            ans=s.check()
            print('four: shortest cycle',k,ans)
            if ans==sat:
                m=s.model()
                print('truth tables',''.join('1' if is_true(m.eval(x,model_completion=True)) else '0' for x in table))
            else:assert ans==unsat
            s.pop()
        s.add(And(*[Not(cycles(k)) for k in (2,3,4)]))
        assert s.check()==sat
        print('four: acyclic sat')
if __name__=='__main__':
    edges(3)
    edges(4)
