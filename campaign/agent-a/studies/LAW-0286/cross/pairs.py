"""A full 8x8 determinant in a single chiral sector with two shared centers."""
from collections import defaultdict
from itertools import product
from fractions import Fraction
import numpy as np
I=np.eye(2,dtype=complex)
Q=[I,np.diag([1j,-1j]),np.array([[0,1],[-1,0]],complex),np.array([[0,1j],[1j,0]])]
def val(pair,U,V,W):
    # The first two rows have four unit-degree variables, last two each have
    # two degree-two variables. Base five encoding avoids carries.
    mat=np.zeros((8,8),complex)
    def setblock(i,j,M):
        mat[2*i:2*i+2,2*j:2*j+2]=M
    for j in range(4):
        setblock(0,j,I)
        setblock(1,j,I if j<2 else U)
    for k,((a,b),M) in enumerate(zip(pair,[V,W])):
        setblock(2+k,a,I)
        setblock(2+k,b,M)
    target=sum(5**j*(1 if j<8 else 2) for j in range(12))
    poly=defaultdict(complex)
    def go(i,m,e,c):
        if i==8:
            poly[e]+=c
            return
        for j in range(8):
            if (m>>j)&1 or not mat[i,j]:continue
            idx=4*(i//2)+j//2 if i<4 else 8+(i//2-2)*2+(j//2==pair[i//2-2][1])
            go(i+1,m|(1<<j),e+5**idx,(-1)**((m>>(j+1)).bit_count())*c*mat[i,j])
    go(0,0,0,1)
    ans=sum(a*poly.get(target-k,0j).conjugate() for k,a in poly.items())
    assert int(ans.real)==ans
    return int(ans.real)
for pair in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
    row=[Fraction(sum(val(pair,U,V,W) for V,W in product(Q,repeat=2)),16) for U in Q]
    print(pair,'I iZ iY iX',*row,'Haar',sum(row)/4)
    assert row==([30,-6,-6,-6] if pair[0][1]==1 else [30,18,18,18])
