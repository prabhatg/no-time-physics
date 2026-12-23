"""Finite counterexample searches. No data and no random trials."""
from z3 import *
from collections import Counter
totals=Counter()
def check(name, prop, result=unsat):
    s=Solver()
    s.add(prop)
    r=s.check()
    print(name,r)
    assert r==result
    totals[str(r)]+=1
a,b,r,s,k=Ints('a b r s k')
valid=And(a>=1,b>=1)
check('overlap_fails_to_identify_delay',And(a==2,b==2,r==1,s==3,a+b==r+s,
      If(a>b,a,b)!=If(r>s,r,s)),sat)
check('slot_latency',And(valid,Or(If(a>b,a,b)*2<a+b,If(a>b,a,b)>=a+b)))
check('collision_condition',And(valid,k>=0, (And(a<=k,b<=k))!=(If(a>b,a,b)<=k)))
check('minimal_slot',And(valid,k==If(a>b,a,b),a<=k-1,b<=k-1))
# Coordinates on the triangular lattice. Squared length x^2+xy+y^2.
top=[(0,0),(0,1),(1,1),(2,0)]
bottom=[(0,0),(0,-1),(1,-1),(2,-1),(2,0)]
for n,way in enumerate([top,bottom]):
    for i,((x,y),(u,v)) in enumerate(zip(way,way[1:])):
        dx=IntVal(x)-u
        dy=IntVal(y)-v
        check('equal_cell_%s_%s'%(n,i),dx*dx+dx*dy+dy*dy!=1)
# An unrelated turn parameter can change the chord at fixed travel cost.
c,d=Reals('c d')
check('two_cell_chord_free',And(c==1,d==-1/2,2+2*c!=2+2*d),sat)
p,q=Reals('p q')
# Changing the selector without changing degree.
check('selector_witness',And(p==RealVal("1/2"),q==(1-p)/2,p*p+q*q!=RealVal('2/9')),sat)
check('selector_factor',36*(p*p+((1-p)/2)**2-RealVal('2/9'))!=(3*p-1)*(15*p-1))
check('strength_alone_not_selector',And(p==RealVal('1/15'),p*p+((1-p)/2)**2==RealVal('2/9')),sat)
# lambda(P,2)=t2 + (|P|-2)t3 + ... . The larger union never costs weight.
t2,t3,t4=Reals('t2 t3 t4')
check('exclusive_cannot_favor_overlapping',And(t2>=0,t3>=0,t4>=0,t2+t3>t2+2*t3+t4))
check('exclusive_can_favor_disjoint',And(t2==1,t3==1,t4==1,t2+t3<t2+2*t3+t4),sat)
# Union of inherited tip labels is equivariant under each adjacent swap.
x,y=BitVecs('x y',8)
def perm(u,i):
    return Concat(*(Extract(j,j,u) if j not in [i,i+1] else Extract(2*i+1-j,2*i+1-j,u) for j in reversed(range(8))))
for i in range(7):
    check('tip_swap_%i'%i,perm(x|y,i)!=(perm(x,i)|perm(y,i)))
check('matching_cap',And(p>=0,105*p<=1,p>RealVal('1/105')))
check('one_indistinguishable_choice',And(105*p==1,p>0),sat)
print('totals',dict(totals))
