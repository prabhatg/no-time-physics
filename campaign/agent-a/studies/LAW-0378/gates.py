"""Small exact domains. Bounds rounded outward. No likelihood claims."""
from z3 import *
from collections import Counter
out=Counter()
def gate(name,truth,*p):
    s=SolverFor("QF_NRA")
    s.set(timeout=15000)
    s.add(*p)
    v=s.check()
    print(name,v)
    assert v==truth
    if v==sat:
        model=s.model()
        assert all(is_true(model.eval(a,model_completion=True)) for a in p)
    out[str(v)]+=1
a,b,c,d,u,v,x,y,z,s,r,t,w,g=Reals("a b c d u v x y z s r t w g")
def Q4(x,y,z):return (x-y)**4-(x-y)**2*(x+y-2*z)**2
gate('cyclic quartic',unsat,Q4(x,y,z)+Q4(y,z,x)+Q4(z,x,y)!=0)
gate('one orientation only',sat,x==1,y==0,z==-1,Q4(x,y,z)<0)
gate('independent q finite jumps',unsat,r>0,(4*u-27)*r==6,4*v==3,u==9*v)
gate('Gaussian control',sat,4*u==27,4*v==3,u==9*v)
gate('bridge covariance',unsat,2*a*b*b==1,x>0,y>0,2*a*b*b*(z-x*y)!=z-x*y)
gate('retention cannot be fixed by amplitude',unsat,a>0,b>0,b<a,2*b*x*x==1,2*a*x*x==1)
gate('bounded coordinated burst',sat,a==1000000,1000*b==1,a*b*b==1,100*c==1,d==100*a,c*d==a,880*b<1)
gate('asymmetric selection leaves a residual',sat,x==1,y==0,z==-1,Q4(x,y,z)+Q4(y,z,x)!=0)
gate('loop forbids different heating with no flux',unsat,a==b,c==d,c-a==x,d-b==y,x!=y)
gate('varying flux restores gradient',sat,a==b,c-a==1,d-b==2,d!=c)
gate('same gradient free datum',sat,a!=b,c-a==d-b,c!=d)
gate('Bianchi algebra',unsat,2*x-x==g*(4*y-z),x+g*z!=4*g*y)
gate('dust reservoir',unsat,a>0,x>0,b==a*x,c==0,c-b>=0)
gate('contrast dephasing null',sat,x==y,x*x+y*y-2*x*y==0,a>0)
gate('mechanical sign reversal impossible within .017',unsat,x>=Q(1872,100),x-y<=Q(17,1000),y<0)
gate('genuine sign with shared pairs',sat,x*x==3, x>0, y==x/12,z== -x/12,y>0,z<0)
gate('warp duration only',sat,a==Q(1,25),b==0,1+a!=1,1+b==1)
gate('warp gap only',sat,a==0,b==Q(1,20),1+a==1,1+b!=1)
gate('both and metric copy',sat,a==Q(1,25),b==Q(1,20),c==1+b,d*c**4==1,d>0,d!=1)
gate('lens monotonic on physical interval',unsat,x>=0,x<y,y<=2,(2-x)**3*(2+x)<=(2-y)**3*(2+y))
# h = heat in units of the CSL benchmark per kg, a = magnitude of induced fraction.
# DP parameter w is cutoff in units 100 pm. CSL and kick rates in units 1e-16/s.
# Bounds on a/h come from heat.log at z=7e11, Ωheated=.05 or .30, with
# conservative room for reference mass conventions. See report.
for name,lab in {
    'CSL':[s>=0,s<=Q(37,100),s<=40000000,x==s],
    'DP':[w>=Q(9,2),w>=Q(49,100000),x*w**3>=32,x*w**3<=34],
    'kick rigid Ge':[s>=0,s<=4000,s<=50000000000000,x==s]
}.items():
    for mat,lo,hi in [('baryons',53,56),('all',320,332)]:
        p=[*lab,x>=0,100000*a>=lo*x,100000*a<=hi*x,y== -a]
        gate(name+' '+mat+' offset-free',unsat,*p,y>=Q(67,100))
        gate(name+' '+mat+' absolute magnitude',sat if name.startswith('kick') else unsat,
             *p,a==Q(69991,100000))
        gate(name+' '+mat+' free positive offset',sat,*p,x>0,b+y==Q(69991,100000),b>0)
gate('positive vacuum from cooling',sat,a>0,y==a,y==Q(69991,100000))
gate('late kick magnitude short',unsat,s>=0,s<=4000,1000000*a<=5*s,a>=Q(67,100))
print('totals',out['unsat'],'unsat',out['sat'],'sat')
