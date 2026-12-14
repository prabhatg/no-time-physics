"""Serre check of order six without solving for a sixth primitive."""
from mixed import *
from physics.fterms import dual_vector
from sympy import Matrix

def check(base,A):
    duals=[dual_vector(a) for a in base.A]
    pairs=Matrix([[sum(c*col.get(u,0) for u,c in d.items()) for d in duals] for col in [base.lift(v) for u,v in compute(base.M,True)[0][2].items() if not char(u)]])
    assert pairs.rank()==26
    print('Serre pairing rank',pairs.rank())
    # Only terms whose joined masks hit a dual key can contribute.
    table=defaultdict(list)
    for j,d in enumerate(duals):
        for (s,t,k,x,a,b),v in d.items():
            table[t,a,b].append((s,j,k,x,v))
    def component(left,right):
        out=defaultdict(int)
        for (i,t,k,x,a,b),c in left.items():
            da=a.bit_length()-1;db=b.bit_length()-1
            if a != (16-(a&-a)) & ((1<<(da+1))-1) or b != (16-(b&-b)) & ((1<<(db+1))-1):continue
            r=16-(1<<da);q=16-(1<<db)
            for s,j,m,y,h in table[t,a|r,b|q]:
                if k & m != k:continue
                l=m-k
                e=right.get((s,i,l,tuple(p-z for p,z in zip(y,x)),r,q),0)
                if not e: continue
                deg=G[t][0]-G[i][0]-k.bit_count()
                power=(b.bit_count()-1)*(r.bit_count()-1)+deg*(r.bit_count()+q.bit_count()-2+l.bit_count())
                power+=sum((k&(bit-1)).bit_count() for bit in (1,2,4) if l&bit)
                out[j]+=c*e*h*sign(power)
        return [out[j] for j in range(26)]
    for i,j in [(1,1),(1,2),(2,1),(2,2)]:
        full=mul(A[i],A[j])
        assert component(A[i],A[j])==[sum(c*full.get(k,0) for k,c in d.items()) for d in duals]
    for n in range(2,7):
        obs=[sum(row) for row in zip(*(component(A[i],A[n-i]) for i in range(1,n)))]
        if n<6:assert not any(obs)
        print('order',n,'Serre entries',[(j,str(c)) for j,c in enumerate(obs) if c])

if __name__=='__main__':
    base=Base('0111')
    A=jet(base,5)
    check(base,A)
