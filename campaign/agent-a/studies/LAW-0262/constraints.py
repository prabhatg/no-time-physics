import z3 as z
from gauge import groups,wind,low
from itertools import product
from flint import arb as A,ctx
ctx.prec=160
def query(name,result,*eq):
    s=z.Solver();s.add(*eq)
    assert s.check()==result
    print(name,result)
    if result==z.sat:print('example',sorted((str(k),str(s.model()[k])) for k in s.model().decls()))
p,b,q,m,t,k,w,x=z.Reals('p b q m t k w x')
query('projected_fail',z.unsat,p<=37.99,t>=31.17,k>=1.333,m<=p-k*t+3,m>=-.25)
query('threshold_evasion',z.sat,p==37.99,t==31.17,k==1.333,m==p-k*t+3.6,m>=-.25,m<=.25)
query('one_loop_null',z.unsat,p==q*4/15+b*2/5-3*(2*b/3)/5-2*(2*q/3)/5,p!=0)
query('positive',z.unsat,q>=1,m>=1,b>=0,m+b+2*q==1)
query('same_mass_rival',z.sat,q==0,m==1,w==-1,x==2*m+6*w,x!=8)
query('axial_loss',z.unsat,q>=0,x>=0,q*(1+2*x)<q)
# compare z3 anomaly reachability against independently enumerated integral signed sums
weights=z.Ints('d u q l e');d,u,Q,l,e=weights
C=d+u+2*Q;W=3*Q+l;Y=2*d+8*u+Q+3*l+6*e
def solve(n):
    s=z.Solver()
    for i,(x,v) in enumerate(zip(weights,n)):
        s.add(x<=(v),x>=((2 if not i else 0)-v))
    s.add(C==1)
    a=set()
    while s.check()==z.sat:
        b=tuple(s.model().eval(w).as_long() for w in weights)
        a.add(b);s.add(z.Or(*[x!=v for x,v in zip(weights,b)]))
    assert s.check()==z.unsat and a=={r for r,_,_ in wind(n)}
    return a
records=[]
for line in open('spectra.tsv').read().splitlines()[1:]:
    tag,_,_,mu,delta,_,k,j,h,plus=line.split()
    n=[tag.count(c) for c in groups]
    a=solve(n)
    assert len(a)==int(k)
    # sufficient rank: ≤3 copies per colored representation, independent SM mixings
    decay=max(n[:3])<=3
    common=[r for r in a if 3*r[2]+r[3]==1 and 2*r[0]+8*r[1]+r[2]+3*r[3]+6*r[4]==5]
    assert len(common)==int(j)
    good=abs(float(delta))<=4.894595262
    records.append((tag,len(a),int(decay),int(good),len(common),int(float(mu)>=low),int(abs(float(delta))<.25)))
with open('allow.tsv','w') as f:
    print('tag unitPatterns rank noWorse commonPatterns high close',file=f)
    for rec in records:print(*rec,file=f)
print('all,rank,rank+unit,rank+unit+noWorse,+common,+high,+close')
for cols in [[],[2],[1,2],[1,2,3],[1,2,3,4],[1,2,3,4,5],[1,2,3,4,5,6]]:
    rows=[r[0] for r in records if all(r[i] for i in cols)]
    print(len(rows),' '.join(rows) if 0<len(rows)<45 else '-')
# Join numerical tables with the algebraic and threshold gates. No interpolation.
raw={}
for row in open('heat/heat.log').read().splitlines()[1:]:
    a=row.split()
    if a[:6]==['DDQL','1100','1','0.25','1','0']:raw[int(a[6])]=a[-1]=='True'
mass,cpl=z.Ints('mass cpl')
data=[]
for row in open('jointscan.log'):
    s=row.split(); v=int(s[0]); yy=round(float(s[1])*100)
    if s[-1]=='True' and raw[v]:data.append((v,yy))
sel=z.Or(*[z.And(mass==v,cpl==yy) for v,yy in data])
cls=[C==1,W==1,Y==5,d>=0,d<=2,u==0,Q>=-1,Q<=1,l==1,e==0]
query('ddql_unique_net',z.unsat,*cls,z.Or(d!=1,Q!=0))
query('nominal_joint',z.unsat,*cls,sel,mass==60000)
query('joint_open',z.sat,*cls,sel,cpl==32)
print('matching rows',data)
for m in (30000,45000,60000,37123000):
    kappa=A('1e-8')
    tau=A('6.582119569e-25')*32*A.pi()/kappa**2/m
    print('lifetime GeV s',m,tau)
    assert tau<A('1e-9')
# comparative naturalness proxy for nominal linear coupling
f=(A('2.435e18')*A('.938272')).sqrt()
G=A('1555850')
for y in [A('.16'),A('.32')]:
    mu2=(1100*y*G/f/(16*A.pi()**2))**2
    print('singlet sensitivity',y,mu2,mu2/(G**4/(3*A('2.435e18')**2)))
