"""Independent equivariant integration on lines and bidegree (1,1) graphs."""
from fractions import Fraction
from math import prod
from itertools import product
from collections import Counter
from sympy import symbols,expand

def weights(x,y,d):
    return [i*x+(d-i)*y for i in range(d+1)]
def base(x):
    for v in x:
        pair=tuple(u for u in x if u!=v)
        yield v,pair,prod(u-v for u in pair)

def line(x,y):
    # x are dual weights. y are dual point-coordinate weights.
    return sum(Fraction(prod(t+3*b for t in weights(*p,3)),e*g)
               for (_,p,e),(b,_,g) in product(base(x),base(y)))

def graph(x,y):
    count=0
    for (_,p,e),(_,q,g) in product(base(x),base(y)):
        W=[i+j for i,j in product(p,q)]
        for m in W:
            numerator=Counter(i+j for i,j in product(weights(*p,3),weights(*q,3)))
            image=Counter(i+j+m for i,j in product(weights(*p,2),weights(*q,2)))
            quotient=list((numerator-image).elements())
            assert len(quotient)==7
            count+=Fraction(prod(quotient),e*g*prod(k-m for k in W if k!=m))
    return count

for x,y in [((1,2,4),(9,16,25)),((3,5,7),(1,13,29))]:
    L,G=line(x,y),graph(x,y)
    print('top Chern numbers',x,y,L,G)
    assert L==189 and G>0 and G.denominator==1 and G%9==0

a,b,c=symbols("a b c")
def sym(d,h):
    return d*(d+1)//2*h
def tensor(r,u,s,v):
    return r*v+s*u
W=tensor(2,a,2,b)
D=W/2+2*c
K=-3*a-3*b-W-4*c
E=tensor(4,sym(3,a),4,sym(3,b))-tensor(3,sym(2,a),3,sym(2,b))+9*c
B=-3*a-3*c
C=b+tensor(2,a,3,sym(2,b))-(b-2*c)
print("mixed K, E, residue, visible, polynomial gap",K,E,K+E,C-B,K+E-C+B)
for name,XX,XY,YY,res,vis,defect in [
    ("line",a,b,0,-3*a-3*b+sym(3,a)+12*b,a+5*b,0),
    ("mixed",a,a+b+c,b,K+E,C-B,2*D)]:
    transTX=3*(XX+YY)+9*XY
    transV=XX+YY+5*XY
    print(name,"TX,V,anomaly,residue correction",transTX,transV,transTX-transV,defect)
    assert expand(transV-vis)==0
    assert expand(transTX-res-defect)==0
