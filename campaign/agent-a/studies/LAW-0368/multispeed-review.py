"""Exact counterfactuals for the pole review. Only external conserved sources."""
from fractions import Fraction as F

def shear(w,b):
    # transverse and traceless amplitude normalized by E
    return (w*b,b,-b/w,-4*b,2*b/w)

def evaluate(Q,w,a,t,j2,h2):
    # j2 = transverse current norm squared, h2 = TT stress norm squared
    A,B,C,D,E = Q
    s=w*a+t
    return A*a*a+2*B*a*s+C*s*s+D*(j2+w*a*a)+E*(w*w*a*a+2*w*j2+t*t*F(1,2)+h2)

def check(name,poles):
    for w,Q in poles:
        for a,t in [(1,2),(0,1),(1,3)]:
            assert evaluate(Q,w,a,t,0,0)==0
        assert evaluate(Q,w,0,0,1,0)==0
        assert evaluate(Q,w,0,0,0,1)>0
    total = tuple(map(sum, zip(*(Q for w,Q in poles))))
    A,B,C,D,E=total
    assert 2*A==1
    print(name,'A,B,C,D,E', *total)
    # Static bilinear response of orthogonal unit transverse beams
    right=A+2*B+C
    print('relative B error', 2*B-1,'right angle',right,'error vs GR',right-1)
    return total, right

v,u=F(1,2),F(2)
total,right=check('fast',[(v,shear(v,F(1,3))),(u,shear(u,F(1,6)))])
assert total[1]==F(1,2) and right==F(3,4)
w=F(1,10**9)
d=F(1,10**6)
total,right=check('slow',[(w,shear(w,d)),(1,shear(1,F(1,2)-w*d))])
assert 0<2*total[1]-1<2*d and total[-1]>2000 and right< -998
q=2
w=F(1,4)
for a,t in [(1,2),(0,1),(1,3)]:
    assert evaluate((0,0,0,q*q,0),w,a,t,0,0)-q*q*w*a*a==0
assert evaluate((0,0,0,q*q,0),w,0,0,1,0)==4
print('derivative term at q=2 and speed 1/2: radial 0, transverse current 4')
