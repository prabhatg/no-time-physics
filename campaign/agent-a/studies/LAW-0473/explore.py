from itertools import permutations,product,combinations_with_replacement
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from functools import lru_cache
from fractions import Fraction as F
from math import lcm
from cube import edges
# use bit 1=A,2=B,4=C, flags 1=A,2=B,3=C
def forbidden(K,model):
    m=[x//4 for x in K];f=[x%4 for x in K]
    if not any(f) and any(m):return True
    if K[1]==0 and f[2] and (m[2]>>(f[2]-1))&1:return True
    for T in [(0,1,2),(0,1),(0,2),(1,2)]+([(0,),(1,),(2,)] if model=='hier' else []):
        M=0
        for i in T:M|=m[i]
        if not M:continue
        if model!='prior' and M!=7 and any(m[i].bit_count()%2 for i in T):continue
        if all(f[i]==0 or (M>>(f[i]-1))&1 for i in T):return True
    return False
def rev(u):return (u%2)*4+(u&2)+u//4
def group(d):
    G=[]
    for p in permutations(range(3)):
        P=lambda m:sum(1<<p[i] for i in range(3) if m&(1<<i))
        for t in range(8):
            def T(u):return rev(P(rev(u))^t)
            ix=[edges.index(tuple(sorted([T(i),T(j)]))) for i,j in edges]
            if np.array_equal(d[ix],d):
                G.append([(P(x//4)*4+(1+p[x%4-1] if x%4 else 0),(-1)**((P(x//4)&t).bit_count()),t*4) for x in range(32)])
    return G
def orbit(K,G,coeff):
    for g in G:
        a,b,c=[g[i] for i in K]
        yield (tuple(sorted([x[0] if coeff else x[0]^x[2] for x in (a,b,c)])),a[1]*b[1]*c[1])
def build(d,model):
    G=group(d)
    if np.count_nonzero(d)==3:G=[g for g in G if g[0][2]==0]
    out=[];cols=[];seen=set();seen2=set()
    for K in combinations_with_replacement(range(32),3):
        if K not in seen:
            out.append(K)
            seen.update(k for k,s in orbit(K,G,False))
        if K in seen2 or forbidden(K,model):continue
        S=set(orbit(K,G,True))
        seen2.update(k for k,s in S)
        if (K,-1) in S:continue
        cols.append({a:s for k,s in S for a in permutations(k)})
    T=np.eye(4,dtype=int);T[0,1:]=-1
    Z=np.kron([[(-1)**((a&b).bit_count()) for b in range(8)] for a in range(8)],T)
    I,J,K=np.array(out).T
    A=np.zeros((len(out),len(cols)),np.int16)
    B=np.zeros((12,len(cols)),int)
    for j,col in enumerate(cols):
        for (x,y,z),s in col.items():
            A[:,j]+=s*Z[I,x]*Z[J,y]*Z[K,z]
            if not x and not y:
                for i,(a,b) in enumerate(edges):
                    B[i,j]+=s*Z[4*rev(a)+i//4+1,z]
    fixed={0:1}
    for j,col in enumerate(cols):
        if any((0,0,i) in col for i in [1,2,3]):fixed[j]=.25
    return A,B,fixed,out,cols,len(G)
def trial(d,mode,n):
    A,B,fixed,O,C,g=build(d[1:],mode)
    goal=d[1:]@B
    a=linprog(goal,A_ub=csr_matrix(-A),b_ub=np.zeros(len(O)),bounds=[(fixed[j],fixed[j]) if j in fixed else (None,None) for j in range(len(C))],method='highs-ipm')
    print(mode,n,g,A.shape,a.message,flush=True)
    if a.success:
        print('minimum',a.fun+d[0],np.round(B@a.x,6),flush=True)
        # Solution is certified separately by gate.py.
if __name__=='__main__':
    # Minimize 2 minus the sum of the six mixed-neighbor edge weights.
    d=np.array([2]+[0,-1,-1,0]*3)
    trial(d,'private',5)
