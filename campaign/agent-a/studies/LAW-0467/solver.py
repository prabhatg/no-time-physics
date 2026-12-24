"""Rational real tests. Detector inequalities condition on a response, not a recast."""
from z3 import *
a,d,j,r,k,x,y,z,u,v,t,g,h,e,n,w=Reals('a d j r k x y z u v t g h e n w')
counts=[0,0]
def test(name,*args,sat_expected=False):
    s=SolverFor('QF_NRA')
    s.set(timeout=10000)
    s.add(*args)
    result=s.check()
    print(name,result)
    assert result==(sat if sat_expected else unsat)
    counts[int(sat_expected)]+=1
test('charge',d-2*j-2*(a-j)!=d-2*a)
test('exothermic',n>0,w>0,n+2*w<=0)
test('odd on shell',n>0,w>0,2*w>=u,n+2*w<=u)
test('switch sign',r>0,t>0,(2-3*r)*t==12,3*r>=2)
test('scale lock fails',r>Q(2,9),t>0,(2-3*r)*t==12,t<=9)
test('cold witness below boundary',k>Q(9,2),4*3+2*(3-1)**2*(3-k)>=0)
test('unique vacuum',k<Q(9,2),x>1,4*x+2*(x-1)**2*(x-k)<=0)
test('no lower bulk branch',k>Q(3,2),x==Q(5,4),2*x+(x-1)**2*(x-k)>=2*x)
test('same cold unequal temperature',x==1,y==4,1+y-2*x>0,sat_expected=True)
test('hot equilibrium',x==2,y==2,1+y-2*x<0,sat_expected=True)
test('X thermal instability',Q(3,2)-9*y+36*y*y<=0)
test('coherent switch',t>=0,t<1,7-9*t*t+2*t**9<=0)
test('full switch',g>0,z>0,a>=0,z*(a+g)==0)
test('mixed minimum outside bracket',2*x*x-3*x-3==0,x>1,Or(x<=Q(2186,1000),x>=Q(2187,1000)))
test('zero perturbation bias',a==0,d==0,j==0,a+j!=0)
test('finite counterexample energy bound',e<Q(1041,1000),w>Q(1057,1000),e>=w)
# At fixed reference Q, mu=mn/2.4, unit capture. t=Tc/Ts and z=(TeV/Lambda)^10.
# Depth = (A+B*(7-9t^2+2t^9))*z. Bands rounded outward for exclusions.
poly=7-9*t*t+2*t**9
bands=[t>=Q(1,4),t<=1,z>0,z<1,poly>=0,poly<=7,
       13359<=a,a<=13360,2935<=d,d<=2936,h==(a+d*poly)*z,
       h>=Q(2682,10000),h<=Q(2766,10000)]
# even if every reaction has the oxygen invisible response. Coefficient rounded up
proxy=Q(523,10**15)*t*t*z
test('fit violates idealized invisible benchmark',*bands,proxy>=1)
test('allowed at 2 TeV',*bands,z==Q(1,2**10))
test('allowed at 4 TeV',*bands,z==Q(1,4**10))
test('fit above 3.3 TeV',*bands,z<=Q(10,33)**10)
test('fit below 2.9 TeV',*bands,z>=Q(10,29)**10)
for num,den in [(1,2),(1,1)]:
    val=Q(num,den)
    # interior of the inferred requirement, not a prediction
    test('inverse candidate at '+str(val),*bands,t==val,a==Q(133591665,10000),
         d==Q(2935429,1000),h==Q(2725,10000),proxy<1,sat_expected=True)
test('equal zero light response',n>0,e==0,n*e==0,sat_expected=True)
test('one- vs two-step suppression',n>0,n<1,n*n>=n)
print('unsat sat',*counts)
