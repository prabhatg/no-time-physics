"""Exact rational challenges. Bounds on probabilities are conditional on the physical assumptions."""
from z3 import Real,Reals,Int,Solver,Sum,If,sat,unsat,Q
results=[]
def check(label,expected,*conds):
    s=Solver()
    s.set(timeout=10000)
    s.add(*conds)
    r=s.check()
    assert r==expected,(label,r)
    print(label,r); results.append(r)
a,b,c,v=Reals('a b c v')
check('Kirchhoff',unsat,3*v==2*(a+b+c),3*(v-a)!=-a+2*b+2*c)
check('unitary',unsat,(-a+2*b+2*c)**2+(2*a-b+2*c)**2+(2*a+2*b-c)**2!=9*(a*a+b*b+c*c))
t,h,r=Reals('t h r')
check('common_ratio',unsat,t>0,h==3*t,r*t==h,r!=3)
check('unequal_arm',sat,t>0,h==2*t+1,r*t==h,r!=3)
check('hidden_threshold',unsat,a-1< Q(1,2),2-a<Q(1,2))
check('gap_minimax',unsat,a-Q(319255,10**6)<Q(14815,10**6),Q(348885,10**6)-a<Q(14815,10**6))
check('tag_amplitudes',unsat, (-(6*a*a-36*a-17)+(12*a*a-48*a-11))!=6*(a-1)**2)
for num in (195,196):
    f=Q(num,100)
    check('relative_gain_'+str(num),sat if num==196 else unsat,a>=1/f,a<=f,b>=1/f,b<=f,625*a==2401*b)
# Upper bound on sum of the between-label pair weights across two groups.
# For weights of total one on each side, Σw_i² >= 1/size by Cauchy.
# Prove by pairwise square identity reduced below. For each partition:
# u,v are sums of squares on the two sides; K=1-(u+v)/2.
for i in range(1,5):
    for j in range(1,6-i):
        k=1-(a+b)/2
        check(f'weight_bound_{i}_{j}',unsat,i*a>=1,j*b>=1,k>Q(7,12))
check('radius_floor',unsat,a>=0,b>=0,b<=Q(7,12),a*b>=1,7*a<12)
check('sharp_witness',sat,3*a==4*b,a+b==1,7*3*a==12)
check('ordered_pairs_success',unsat,a<=Q(1,2),b<=Q(1,2),18+a+b>19)
check('five_perfect',unsat,32*a<=1,20*a>1)
# Calibrated observation channel on one setting plus a hidden direction.
g,p,q=Reals('gain p q')
check('same_resources',unsat,p==q,g*p!=g*q)
check('setting_gain_mimic',sat,g>0,p!=q,p>0,q>0,q<1,p<1,g*p==q)
print('total',sum(r==sat for r in results),'sat',sum(r==unsat for r in results),'unsat')
