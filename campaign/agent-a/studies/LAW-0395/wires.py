"""Exact Bell-frame maps. No sampling over the 3^24 or 3^32 syndromes."""
from itertools import combinations,product
import sympy as sy
from math import log
C=[[1,0],[0,1],[1,1],[1,-1]]
def solve(name,N,edges,port,probes,expected):
    E=len(edges)
    def wire(i,l):
        r=[0]*(2*N);r[2*i:2*i+2]=port.get(i,C)[l]
        return sy.Matrix([r])
    nbr=[sorted(v if v!=i else u for u,v in edges if i in (u,v)) for i in range(N)]
    side=lambda i,j:wire(i,nbr[i].index(j))
    X=sy.Matrix.vstack(*[wire(i,k) for i in range(N) for k in range(len(nbr[i]),4)])
    B=sy.Matrix.vstack(*[side(i,j)-side(j,i) for i,j in edges])
    M=B.col_join(X[:2,:]);det=M.det()
    assert det%3
    U=M.inv_mod(3)
    assert (M*U)%3==sy.eye(2*N)
    active=U[:,-2:]
    O=(X*active)%3
    assert O==sy.Matrix(expected)%3
    # Every matrix point represents (all shifts, A, B). Every phase outcome
    # is a linear functional, hence removable by the last two free coordinates.
    print(name,'resources',N,'readouts',E,'det',det,'words',O.tolist())
    for key,wanted in probes:
        i,j=key
        val=(side(i,j)*active)%3
        assert val==sy.Matrix([wanted])%3,(key,val)
        print('wire',str(i)+str(j),'AB',*val,'Z survival',int(val==sy.zeros(1,2)))
    # Check terminal mincut for every bit label by full interior enumeration.
    ext=[i for i in range(N) for _ in range(4-len(nbr[i]))]
    for z in product(range(2),repeat=4):
        v=min(sum(bits[i]!=bits[j] for i,j in edges)+sum(bits[i]!=b for i,b in zip(ext,z))
              for bits in product(range(2),repeat=N))
        assert v==min(sum(z),4-sum(z))
E=[(i,j) for i in range(4) for j in range(4,7)]
solve('K43',7,E,{**{i:[C[j] for j in (0,2,3,1)] for i in range(4)},
    6:[[1,0],[0,1],[-1,1],[1,1]]},[((3,5),[-1,1]),((3,6),[0,0])],C)
E=[(i,j) for i,j in combinations(range(6),2) if i//2!=j//2]
solve('padded',7,E,{0:[C[j] for j in (3,0,2,1)]},[((3,5),[0,0])],C)
for z in range(3):
    E=[(i,j) for i in range(5) for j in range(5,9) if (i,j) not in
       [(0,5),(2,7),(3,8),(int(z>0),6)]]
    word=[C,C[:2]+[[1,-1],[-1,-1]],C[:3]+[[-1,1]]][z]
    probes=[((1,5),[[1,0],[-1,0],[-1,0]][z]),((2,5),[[0,0],[0,-1],[0,0]][z])]
    if z!=1:probes.append(((0,7),[0,0] if z else [-1,-1]))
    solve(['short','long','retuned'][z],9,E,{} if z<2 else {4:[C[i] for i in [1,0,2,3]]},probes,word)
print('exclusive success %.10g expected trials %d'%(3**-24,3**24))
