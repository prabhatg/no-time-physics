"""LAW-0474 direct dual check. Rational arithmetic only."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb

def local(z):
    # Count r_i at the special zero(s), enumerating placements, no words outside.
    H={}
    if not z: return {}
    if z==1:
        for p in permutations(range(3)):
            v=(tuple(sorted(p[:2])),)
            H[v]=H.get(v,0)+F(1,6)
    else:
        for s,t in combinations(range(z),2):
            for i,j,k in permutations(range(3)):
                v=tuple(tuple(sorted((i,j))) if x==s else tuple(sorted((i,k))) if x==t else None for x in range(z))
                H[v]=H.get(v,0)+F(1,6*comb(z,2))
    assert sum(H.values())==1
    for v in H:
        assert all(x is None or (len(x)==2 and len(set(x))==2) for x in v)
    return H

def check_local(z):
    # Each remaining zero independently has no pair with probability 1/2
    # and each possible pair with probability 1/6.
    H=local(z)
    for i in range(3):
        if z==1:
            assert sum(a for v,a in H.items() if i in v[0])==F(2,3)
        else:
            # Local special-pair law equals uniform forced root and independent second flip.
            for s,t in combinations(range(z),2):
                for b,c in product(range(2),repeat=2):
                    actual=sum(a for v,a in H.items() if v[s] and v[t] and (i in v[s])==b and (i in v[t])==c)
                    assert actual==(F(1,3) if b+c else F(0))/comb(z,2)
    return H

def check_signs(n):
    # Enumerate the complete weighted sign moments at each output count, checking
    # b_S separately for EACH designation of 0 versus i on the retained positions.
    for s in range(n+1):
        for z0 in range(n-s+1):
            total=0
            for l in range(s+1):
                # l zeros among the s sites. Other s-l flags i. z0 zeros outside S.
                z=z0+l
                moment=F((n-z)*(-1)**l)
                if z and s:
                    moment+=2*(n-1)*(-1)**l*(z0*F(1,3)**s-l*F(1,3)**(s-1))
                elif z:
                    moment+=2*(n-1)*z
                total+=comb(s,l)*moment
            target=(n+(2*n-3)*z0) if s==0 else (2*n-1 if s==1 else 0)
            assert total==target,(s,z0,total,target)
    print(n,'all support sizes and outside zero counts verified')

if __name__=='__main__':
    for z in range(1,11): check_local(z)
    print("special-zero pair couplings checked through 10 zeros")
    for n in [1,2,3,4,5,6,7,8,9,12,16,24,32]: check_signs(n)
