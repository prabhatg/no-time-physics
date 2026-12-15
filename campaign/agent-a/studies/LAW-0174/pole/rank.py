"""Column nullity of all homogeneous symbols on both sheets of the massless cone."""
import itertools as it
import sympy as s
from sympy.polys.matrices import DomainMatrix
def basis(d):
    for w in [0,1]:
        for x in range(d-w+1):
            for y in range(d-w-x+1):
                yield x,y,d-w-x-y,w
def eps(i,j,k):
    return (i-j)*(j-k)*(k-i)//2
def nullity(d,pair):
    eq={}
    n=0
    for b in range(1+pair):
        for i,j in it.combinations_with_replacement(range(3),2):
            for ex in basis(d):
                def add(row,t,v):
                    if not v:return
                    m=list(ex)
                    if t is not None:m[t]+=1
                    for u in (range(3) if m[3]==2 else [None]):
                        a=m.copy()
                        if u is not None:a[3]=0;a[u]+=2
                        e=eq.setdefault((row,tuple(a)),{})
                        e[n]=e.get(n,0)+v
                if i==j:add(('tr',b),None,1)
                for k,l in sorted({(i,j),(j,i)}):
                    add(('div',b,l),k,1)
                    if pair:
                        # omega B_ij = epsilon_ial k_a E_lj
                        if b:add(('curl',k,l),3,1)
                        else:
                            for a,r in it.product(range(3),repeat=2):
                                add(('curl',r,l),a,-eps(r,a,k))
                n+=1
    mat=DomainMatrix({j:{k:s.ZZ(t) for k,t in row.items() if t} for j,row in enumerate(eq.values())},(len(eq),n),s.ZZ)
    assert n==6*(1+pair)*(d+1)**2
    return n,n-mat.rank()
print("degree electric variables/free, electric+magnetic variables/free")
for d in range(6):
    a=nullity(d,False);b=nullity(d,True)
    print(d,*a,*b)
    assert (a[1]>0)==(d>=3) and (b[1]>0)==(d>=4)
