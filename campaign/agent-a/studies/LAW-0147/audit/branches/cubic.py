"""All invariant cubic obstruction traces. Run with argument 0111 or 1110.
Each space-delimited record is b i j k coefficient for trace b(a z + z a),
where z is the chosen primitive of a^2. Variables i,j,k are sorted.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path.cwd()))
sys.path.append(str(Path(__file__).resolve().parents[2] / 'LAW-0146'))
from obstruction import *

def lift(M,v):
    z={}
    for u,c in v.items(): add(z,M.transfer(u,True),c)
    return z

def pm(k,l):
    return sum((k&(bit-1)).bit_count() for bit in (1,2,4) if l&bit)

assert sys.argv[1] in ('1110','0111')
f=tuple(map(int,sys.argv[1]))
M=Model(f)
E,dec=compute(M,True)
A=[lift(M,v) for u,v in E[1].items() if char(u)==0]
B=[u for u in E[2] if char(u)==0]
T=Span()
for u in basis(True)[1]:
 if char(u)==0:T.push(M.transfer(u),{u:-1})
def primitive(w):
    v=w;z={}
    for n in range(7):
        h=H(v)
        add(z,h,sign(n))
        if not h:break
        v=M.delta(h)
    r=M.retract(w)
    left,b=T.reduce(r,{})
    if left:return None
    add(z,lift(M,b))
    d=M.delta(z)
    add(d,cech(z));add(d,w,-1)
    assert not d
    return z

def trace_operators(b,a):
    for (i,j,k,x,A,B),c in b.items():
        if A&(A+1) or B&(B+1):continue
        e=A.bit_length();g=B.bit_length()
        d=G[j][0]-G[i][0]-k.bit_count()
        for (s,t,l,y,R,S),v in a.items():
            if k&l or (t!=i and s!=j):continue
            m=7-k-l
            r=R.bit_count()-1;u=S.bit_count()-1
            h=G[t][0]-G[s][0]-l.bit_count()
            if t==i and R&-R==1<<(e-1) and S&-S==1<<(g-1):
                C=16-(1<<(R.bit_length()-1));D=16-(1<<(S.bit_length()-1))
                o=tuple(-1-p-q for p,q in zip(x,y))
                p=(g-1)*r+d*(r+u+l.bit_count())+pm(k,l)
                p+=(g-1+u)*(C.bit_count()-1)+(d+h)*(C.bit_count()+D.bit_count()-2+m.bit_count())+pm(k+l,m)
                yield (j,s,m,o,C,D),sign(p+G[j][0])*c*v
            if s==j and R==16-(R&-R) and S==16-(S&-S) and e+r<=4 and g+u<=4:
                C=2*(R&-R)-(1<<(e-1))
                D=2*(S&-S)-(1<<(g-1))
                o=tuple(-1-p-q for p,q in zip(x,y))
                w=G[i][0]-G[t][0]-m.bit_count()
                p=(g-1)*(C.bit_count()-1)+d*(C.bit_count()+D.bit_count()-2+m.bit_count())+pm(k,m)
                p+=(g-1+D.bit_count()-1)*r+(d+w)*(r+u+l.bit_count())+pm(k+m,l)
                yield (t,i,m,o,C,D),sign(p+G[j][0])*c*v
Z=defaultdict(list)
for i,b in enumerate(A):
 for j,a in enumerate(A):
    col=defaultdict(int)
    for u,c in trace_operators(b,a):col[u]+=c
    for u,c in col.items():
        if c:Z[u].append((i,j,c))
print('links',len(Z))
cubic=defaultdict(int)
for i,j in combinations_with_replacement(range(len(A)),2):
  v=mul(A[i],A[j])
  if i!=j:add(v,mul(A[j],A[i]))
  if not v:continue
  z=primitive(v)
  assert z is not None
  for u,c in z.items():
    for h,k,x in Z.get(u,[]):cubic[h,tuple(sorted((i,j,k)))]+=c*x
  if j==len(A)-1:print(i,len(cubic))
# Check that each coefficient is the derivative of a quartic potential.
from collections import Counter
for (h,ijk),val in list(cubic.items()):
    if not val: continue
    counts=Counter((h,*ijk))
    for j,n in counts.items():
        others=sorted((h,*ijk))
        others.remove(j)
        assert val*n == cubic[j,tuple(others)]*counts[h]
print("nonzero cubic entries",sum(bool(c) for c in cubic.values()))
with Path(__file__).with_name('cubic'+sys.argv[1]+'.csv').open('w') as fp:
 for (h,ijk),val in sorted(cubic.items()):
    if val:print(h,*ijk,val,file=fp)
