"""DDQLN in equilibrium. Arb checks and deterministic rounded diagnostics."""
import csv
from flint import arb as A, acb, ctx
ctx.prec=110
P=A.pi()
M=A('2.435e18')
f=(M*A('.938272')).sqrt()
eps=f/(A(6).sqrt()*M)
norm=A('.0755')**2*eps.sqrt()/A('.44e-9')
k=acb('.5')
J=8/P*(k.elliptic_e()-k.elliptic_k()/2).real
spec=[(1100,8),(10000,2),(45000,24),(45000,12),(10000000,12)]
def row(*args):print(*(i if type(i)==str else f'{float(i):.8g}' for i in args))
def gas(x,d):
    # Fermi statistics via alternating series. End after an even partial sum.
    pre=d*x**2/(2*P**2)
    c=p=A(0)
    for n in range(1,322):
        a=pre*x*(x*n).bessel_k(1)/n
        b=pre*(x*n).bessel_k(2)/n**2
        if n%2 and ((a+b<A('1e-13')) or n==321):
            return c.union(c+a), p.union(p+b)
        c+=a if n%2 else -a
        p+=b if n%2 else -b
    raise ArithmeticError
def total(t):
    cp=[gas(A(m)/t,d) for m,d in spec]
    c=sum(x for x,y in cp)
    return [x for x,y in cp],c,4*sum(y for x,y in cp)+c
# independent lower bound on the whole continuum using K1 decreasing
def floor(t,h,m,d):
    a=A(m)/h
    b=A(m)/t
    return d*a**3*b.bessel_k(1)/(2*P**2*(1+(-a).exp()))
def segments(start,end):
    x=A(start)
    while x<end:
        y=min(x*A('1.04'),A(end))
        yield x,y
        x=y
for start,end in [(2500,10000),(10000,45000),(45000,400000),(400000,1500000),(2500,1500000)]:
    z=[]
    for l,h in segments(start,end):
        v=[floor(l,h,m,d) for m,d in spec]
        z.append((sum(v),sum(v[:-1])))
    row('Tlo Thi cells lower_all lower_noD2',start,end,len(z),min(x for x,y in z),min(y for x,y in z))
    assert all(x>A('.0035') and y>A('.0008') for x,y in z)
for r in ['.35','.4','.41','.42','.45']:
    c,p=gas(1/A(r),1)
    row('T/m cQ cD cL cN',r,24*c,12*c,8*c,2*c)
with open('gstar.csv') as stream:
    coeff=list(csv.reader(stream))[1:]
def fit(t):
    a,b,c,d=[sum(A(v)*t.log()**n for n,v in enumerate(col)) for col in zip(*coeff)]
    rho=P**2*a/(30*b)
    return 4*rho*c/(c+d),4*rho*d/(3*(c+d))
def calc(t,c,s):
    return norm*J*abs(c).sqrt()/(s*t)
def report(label,t,c,s,dc,ds):
    pieces,C,S=total(t)
    v=c+C
    w=s+S
    assert v>0 and w>ds and S.rad()<A('1e-7') and C.rad()<A('1e-7')
    lo=max(A(0),v-dc)
    row(label,t,*pieces,C,c,45*w/(2*P**2),calc(t,v,w),calc(t,lo,w+ds),calc(t,v+dc,w-ds),v-dc)
    if t==15000:
        row('c_required_F1 vs_ref_2500SM factor', (w*t/(norm*J))**2,(w*t/(norm*J))**2/A('.01131290469'))
print('source T cL cN cQ cD1 cD2 cnew cSM gsTotal F Fmin Fmax cTotalLow')
for values in [('140.010128','.704487','.005745','11.174010','.000010','34.226516','.005778'),
 ('159.981303','.689387','.007766','11.265464','.000927','34.485778','.010549'),
 ('170.018980','.581949','.008432','11.304607','.001420','34.495769','.012693')]:
    t,c,dc,p,dp,r,dr=map(A,values)
    report('EW',t,c,r+p,dc,dp+dr)
for values in [('500.51831','.33309133','.00065014694','104.1483','2.1930672','104.13739','2.1420729'),
 ('2503.8882','.33322337','.00035418626','104.21228','1.3695917','104.20863','1.3418666'),
 ('10004.491','.33324028','.00022346209','104.2757','.96200528','104.2718','.94449535')]:
    t,w,dw,r,dr,s,ds=map(A,values)
    c=(1-3*w)*r*P**2/30
    dc=(3*dw*(r+dr)+abs(1-3*w)*dr)*P**2/30
    report('SM',t,c,s*2*P**2/45,dc,ds*2*P**2/45)
for t in [2500,15000,18450,45000,200000,400000,1500000]:
    c,s=fit(A(t))
    report('fit',A(t),c,s,A('.05'),s/20)
for g in [2,100]:
    u=norm*8/P/(P*P*g/30).sqrt()
    row('grho floor, ceil coefficient GeV, Fmax at 2500 15000',g,u,u/2500,u/15000)
    assert u<650
# Full continuum envelope of the rational fit, avoiding cancellation in powers of ln T.
from math import comb
def polynomial(col,y,center):
    return sum(sum(A(v)*comb(n,j)*center**(n-j) for n,v in enumerate(col) if n>=j)*y**j for j in range(len(col)))
all_bounds=[]
for l,h in segments(2500,1500000):
    center=round(float(l.log()))
    y=(l.log()-center).union(h.log()-center)
    # Power basis centered near ln T via exact binomial translation
    a,b,c,d=[polynomial(col,y,center) for col in zip(*coeff)]
    rho=P**2*a/(30*b)
    cs=4*rho*c/(c+d)
    ss=4*rho*d/(3*(c+d))
    bot=sum(floor(l,h,m,g) for m,g in spec)
    top=sum(g*(m/l)**3*(m/h).bessel_k(1)/(2*P**2) for m,g in spec)
    assert cs>0 and ss>0 and rho>0
    upper=norm*8/P*(top+cs+A('.05')).sqrt()/(l*ss*A('.95'))
    all_bounds.append((cs.lower(),ss.lower(),(bot+cs).lower(),upper.upper()))
row('continuum cSM_min sSM_min cTot_min Fsep_stress_max',*[op(v) for op,v in zip([min,min,min,max],zip(*all_bounds))])
assert all(c>A('.00019') and s>36 and tot>A('.0202') and up<A('.00264') for c,s,tot,up in all_bounds)
