"""Linearized corrected order-six map, computed in original cochains."""
from rescue import J, base, x, a, s
from variation import combine, add, mul
from physics.fterms import dual_vector
from mixed import jet, G, sign
from collections import defaultdict
import sys
K=s.Matrix.hstack(*J.nullspace())
A=base.A
duals=[dual_vector(t) for t in A]
def trace(z):
    return s.Matrix([sum(c*z.get(k,0) for k,c in d.items()) for d in duals])
P=list(J.rref()[1])
L=s.eye(26)[:,P]*J.extract(P,P).inv()*s.eye(26)[P,:]
table=defaultdict(list)
for j,d in enumerate(duals):
    for (src,t,k,x,a,b),v in d.items():
        table[t,a,b].append((src,j,k,x,v))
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
U=jet(base,4)
for j in map(int,sys.argv[1:]):
    V={2:combine(A,K[:,j])}
    def source(n):
        rhs={}
        for i in range(1,n-1):
            add(rhs,mul(U[i],V[n-i]))
            add(rhs,mul(V[n-i],U[i]))
        return rhs
    def negative(z):
        return {k:-c for k,c in z.items()}
    for n in [3,4]:
        V[n]=base.solve(negative(source(n)))
    t=source(5)
    F=trace(t)
    c=L*F
    assert J*c==F
    print('column',j,'Dp4',F.todok(),'compensator',c.todok(),flush=True)
    bc=combine(A,c)
    add(V[3],bc)
    tmp=mul(U[1],bc)
    add(tmp,mul(bc,U[1]))
    add(V[4],base.solve(negative(tmp)))
    V[5]=base.solve(negative(source(5)))
    ans=s.zeros(26,1)
    for i in range(1,5):
        ans+=s.Matrix(component(U[i],V[6-i]))+s.Matrix(component(V[6-i],U[i]))
    print('linear6',j,'raw',ans.todok(),'reduced',(K.T*ans).todok(),flush=True)
