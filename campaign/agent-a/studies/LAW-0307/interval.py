from itertools import combinations
from z3 import *
from pathlib import Path
import sys
# Every positive certificate decoded directly. Each letter occurs twice.
for line in open('hunt.log'):
    n,m,hit,visits,w=line.split();n=int(n);m=int(m)
    if hit=='0':break
    p=[];q=[];b=list(map(int,w[1::2]))
    for i in range(n):
        c=chr(65+i)
        p.append(w[::2].index(c));q.append(w[::2].rindex(c))
        assert p[-1]<q[-1]
    adj=0
    for k,(i,j) in enumerate(combinations(range(n),2)):
        l=max(p[i],p[j]);r=min(q[i],q[j])
        if l<r:adj|=(b[l]^b[r])<<k
    assert adj==m
assert hit=='0'
print('target',n,m,flush=True)
s=SolverFor('QF_FD')
orders={(i,j):Bool('p%d_%d'%(i,j)) for i,j in combinations(range(2*n),2)}
def lt(i,j):return orders[i,j] if i<j else Not(orders[j,i])
c=[Bool('b%d'%i) for i in range(2*n)]
for i,j,k in combinations(range(2*n),3):
    s.add(Or(lt(i,j),lt(j,k),lt(k,i)),Or(lt(j,i),lt(k,j),lt(i,k)))
for i in range(n):s.add(lt(i,n+i))
s.add(Not(c[0]))
for k,(i,j) in enumerate(combinations(range(n),2)):
    edge=bool(m>>k&1)
    if edge:s.add(lt(i,n+j),lt(j,n+i))
    for a,b in [(i,j),(j,i)]:
        for d,e in [(i+n,j+n),(j+n,i+n)]:
            s.add(Implies(And(lt(a,b),lt(d,e),lt(b,d)),Xor(c[b],c[d])==edge))
file=Path("smt/interval.smt2")
data=s.to_smt2()
if '--write' in sys.argv:file.write_text(data)
else:assert data==file.read_text()
s.set(timeout=180000)
r=s.check();print('interval',r,flush=True)
assert r==unsat
