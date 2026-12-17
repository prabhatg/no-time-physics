from fractions import Fraction
from math import comb
from itertools import combinations
from collections import Counter
from z3 import SolverFor,Reals,unsat
a,b,c,d,K,M,t,g,x,y,h,j = Reals('a b c d K M t g x y h j')
def chk(tag,*conds):
    q=SolverFor('QF_NRA')
    q.add(*conds)
    assert q.check()==unsat
    print(tag,'unsat')
L=Fraction(1)-Fraction(124,10**5)
H=2-L
chk('lapse high',a>0,b>0,a<=H*H,b>=L*L,10*a>11*b)
chk('lapse low',a>0,b>0,a>=L*L,b<=H*H,10*a<9*b)
chk('agreement',a>0,b>0,c>0,d>0,a<=H*H,b>=L*L,c>=L*L,d<=H*H,100*a*d>101*b*c)
chk('reference transport',K>0,M>0,g>0,K*h==M*g,K*h*y!=M*(g*y))
chk('same products',a>0,b>0,c>0,t>0,a==c*t,b==d*t,a*g!=c*(t*g))
chk('false lapse',x>0,23*y==40*x,10*y>=18*x)
chk('finite mode collision',K>=2,M>=2,h>0,h<=1,h*(K-1)==K*M/(K+M-1)-1,h*(K-1)*(K+M-1)!=K*M-(K+M-1))
# Direct stars-and-bars enumeration. Every mode sample and every photon count.
tests=0
for M in range(2,8):
    for K in range(1,9):
        U=K+M-1
        shells=[]
        for cuts in combinations(range(1,U+1),M-1):
            boxes=[0,*cuts,U+1]
            shells.append([int(r-l>1) for l,r in zip(boxes,boxes[1:])])
        assert len(shells)==comb(U,K)
        for n in range(1,M+1):
            counts=Counter(sum(o[:n]) for o in shells)
            for j in range(n+1):
                assert counts[j]*comb(U,n)==comb(U,K)*comb(K,j)*comb(M-1,n-j)
                tests+=1
print('hypergeometric masses verified',tests)
# Reversible detector with a degenerate bit, energy register unchanged.
for K in range(0,256):
    for bit in [0,1]:
        read=(K,bit^int(K>0))
        assert read[0]==K and (read[1]^int(read[0]>0))==bit
print('ideal detector on 512 basis states')
