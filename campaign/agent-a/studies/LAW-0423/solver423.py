"""Exact rational endpoint checks. Gaussian estimates enter only as rounded inputs."""
import z3 as z
from math import comb
cnt=dict(sat=0,unsat=0)
def chk(label,ans,*conds):
    s=z.SolverFor('QF_NRA');s.set(timeout=7000)
    s.add(*conds)
    r=str(s.check());print(label,r)
    assert r==ans
    cnt[r]+=1
Q=z.RealVal
e,b,w,x,d,t,v,h=z.Reals('e b w x d t v h')
for a,answer in [('.0001','unsat'),('.00010002','sat'),('.000252','sat')]:
    chk('exterior_gt_51_e_'+a,answer,e>=0,e<=Q(a),b>Q('.01'),b*b<=e*(1-e))
chk('same_marginal_dangerous_tilt','sat',d>0,d*d+Q('.999')**2==1,d>Q('.02'))
chk('visibility_51','unsat',w*w>=Q('.9996'),x*x+w*w<=1,x>Q('.02'))
chk('ground_or_nonzero_heat_fresh','sat',e==0,b==0,b*b<=e*(1-e),h==Q('.5')-e,h>0)
chk('pinch_no_heat_full_guess','sat',e==Q('.5'),b==Q('.5'),b*b<=e*(1-e),h==Q('.5')-e,h==0)
chk('conditional_population_low_average','sat',w==Q('.005'),e==Q('.02'),w*e<=Q('.0001'),b*b<=e*(1-e),b>Q('.1'))
# Sum of square roots bound for two-test extension.
chk('sqrt_sum','unsat',e>=0,b>=0,(e+b)**2>2*(e*e+b*b))
chk('two_test_constant','unsat',x>=0,d>=0,x*x+d*d==1,(t*x+d/2)**2>Q('2.25'),t*t==2)
def tail(n,k,P,R):
    return sum(comb(n,j)*P**j*(R-P)**(n-j) for j in range(k,n+1)),R**n
for n,k,P,R,ss in [(24,17,51,100,True),(245,196,3,4,True),(245,195,3,4,False),
                   (245,196,7532892005,10**10,True),(245,196,7532892006,10**10,False)]:
    num,den=tail(n,k,P,R)
    chk('binom_'+str(n)+'_'+str(k)+'_'+str(P),'unsat',x*den==num,
        x>=Q('.05') if ss else x<=Q('.05'))
# CHSH sensitivity boundary with independent bounded conditional setting sources.
for j,lo,hi in [(1,'.00004327723','.00004327724'),(2,'.00001089071','.00001089073')]:
    c=1-(Q('.5')-b)**j*Q('.5')**(2-j)
    for val,low in [(lo,True),(hi,False)]:
        chk('Bell_model_'+str(j)+'_'+val,'unsat',e==Q(val),b>=0,b*b==e*(1-e),
            c>=Q('.7532892005') if low else c<=Q('.7532892006'))
print(cnt['sat'],'sat',cnt['unsat'],'unsat')
