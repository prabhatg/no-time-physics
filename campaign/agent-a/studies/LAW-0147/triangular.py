"""Test the mixed pairing at the finite directed deformation, before cohomology."""
from twist import reps,IX,S,T,mul
from limit import variation
A=reps()
for j in [(0,4),(1,5),(2,6),(3,7),(0,5),(1,4),(0,2,3),(1,2,3),(4,6,7),(5,6,7)]:
    N=variation((0,1,1,1),j)
    assert all(b in T for a,b,*_ in N.D if a in T)
    B=[N.delta(A[i]) for i in IX]
    for b in B:
        assert all(x in S and y in T for x,y,*_ in b)
        assert all(not mul(a,b) and not mul(b,a) for a in A.values())
    print(j,'variation sizes',[len(b) for b in B],'all ordered mixed products zero')
