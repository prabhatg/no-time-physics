from rates import *
from itertools import combinations
def bound(Q,G,coeff,eps):
    # exact signed perturbation budget on X
    cost=sum(abs(c)*B*x/q for q,x,c in zip(Q,G,coeff[1:]))
    y=[B-P]+[B*(1-x)/q-P*((q+1)/q).log() for q,x in zip(Q,G)]
    return dot(coeff,y)+P/2-cost*eps
M,g,*_=inputs()
def panel(L):
    q=[A(2)**e for e in L]
    x=[shear(5,M,g,r) for r in q]
    print('panel',L)
    y=stieltjes(q,x,[A(1)]*len(q),A(1))[0]
    coeff=lower(q,y)
    for e in [0,A('.01'),A('.001'),A('.0001'),A('.00001')]:
        lo=bound(q,x,coeff,e)
        pr('eps lower causal',A(e),lo,causal(lo) if lo>0 else A(0))
for L in [[-6,-4,-2],[-5,-3,-2],[-7,-6,-5,-4,-3],[-10,-8,-6,-4,-2],[-12,-10,-8,-6,-4,-3,-2]]:
    panel(L)
