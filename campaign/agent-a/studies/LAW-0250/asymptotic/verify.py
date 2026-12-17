from flint import arb,ctx
from z3 import Solver,Reals,sat,unsat
def check(tag,*eq,ok=False):
    s=Solver();s.add(*eq)
    r=s.check();print(tag,r)
    assert r==(sat if ok else unsat)
H,u,y,v,m,q,z,w=Reals('H u y v m q z w')
check('constraint',u>=0,u<=.001,H>=2,H*H*.999<=1+.00001+H*.002)
check('seed',q>=.0001,q<=.01,4*q*q*(2-q*q)<7e-8)
check('bootstrap',z*z+w*w>=1,m>=.99*(z*z+w*w),m<.0001)
check('transformed lower',z*z+w*w>=m*m/4,m>0,v>=w-m/10,v<=w+m/10,z*z+v*v<m*m/10)
check('cancelled seed',q==.001,z==0,y==4*(1-q*q)**2-4*q*q/3,ok=True)
for bits in (112,176):
    ctx.prec=bits
    c=arb(6).sqrt()/(2*arb.pi())
    T=arb(10000).log()/arb('.79')+40/c+arb('.2')
    err=120*arb(720).exp()*arb(1000000)*arb('1e-350')
    assert T<120 and err<arb('1e-28')
    print(bits,T,err)
rows=[x.split() for x in open('tail.log').read().splitlines()[1:]]
data={tuple(x[:4]):x[4:] for x in rows}
deviations=[]
for seed,u,mode,step in data:
    if step!='0.32' or mode!='0': continue
    n,am,env,rat,fb,err=map(arb,data[seed,u,mode,step])
    coarse=arb(data[seed,u,mode,'0.65'][1])
    deviations.append(abs(coarse/am-1))
    assert abs(coarse/am-1)<arb('0.0001')
    if arb(u)<arb('.021'):assert abs(am/env-1)<arb('.004')
print('max disagreement',max(deviations))
for l,r in zip(['0.107','0.07','0.05','0.035','0.025','0.02','0.015','0.01'],['0.07','0.05','0.035','0.025','0.02','0.015','0.01','0.005']):
    a,b=[arb(data['0.0001',p,'0','0.32'][1]) for p in (l,r)]
    print(l,r,'secant',((a/b).log()/(1/arb(r)-1/arb(l))).str(9))
