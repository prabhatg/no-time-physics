import csv,z3 as z
from flint import ctx,arb as A
def query(name,result,*args):
 s=z.SolverFor("QF_NRA")
 s.add(*args);got=s.check()
 print(name,got)
 assert got==result
 if got==z.sat:print(s.model())
x,p,u,b,e,w,t,g=z.Reals("x p u b e w t g")
query('rate',z.unsat,16*p*p+(1-x**4)**2<=5,(x**3*p)**2>=z.RealVal('.853')**2)
query('concentration',z.sat,16*p*p+(1-x**4)**2<=6,x**3*p>.95)
query('exchange',z.unsat,u>=-1,u<=1,-2*u*e*b>e**2+b**2)
query('correlation',z.sat,e**2+b**2==1,2*e*b>0.9)
query('gradient',z.unsat,x>=.199999,x<=.200001,x**2*(1-x**4)**2>=z.RealVal(".15")**2*(2-x**4))
query('passive',z.unsat,t>=0,w>=0,e**2+b**2<=w,u*u<=t*t,-2*u*e*b>t*w)
for bits in [128,192]:
 ctx.prec=bits
 seed=(A('10.7819495619')/1500)**4/(8*A.pi()**2)
 target=A('28817604345.770935')/1500**4
 print(bits,*(a.str(10) for a in [seed,target,seed*A('17.06').exp(),target/A('1.36e-10')]))
 assert seed<A('3.381e-11') and seed*A('17.06').exp()<target
def load(name):
 with open(name+'.log') as f:return [type('Row',(),{k:float(v) for k,v in r.items()}) for r in csv.DictReader(f,delimiter=' ')]
r=load('line');s=load('passive');assert len(r)==32 and len(s)==24
for group in [r,s]:
 assert max(q.drift for q in group)<1e-7
 assert all(13.7<q.zreturn<14 for q in group)
 print('max drift, concentration, excess',*(format(a,'.8g') for a in [max(q.drift for q in group),max(q.maxScalar for q in group),max((q.peakRatio-1)*q.seed for q in group)]))
for i in range(0,len(r),8):
 x,y,u,v,a,b,d,m=r[i:i+8]
 g=[q.gainMagPlusElectric for q in [x,y,u,v]]
 print('drift per seed',*[format(abs(g[j]-g[j+1]),'.7g') for j in range(3)])
 assert abs(g[2]-g[1])<.05 and abs(g[3]-g[2])<.05 and b.gainMagPlusElectric==1
 assert v.magneticBias*d.magneticBias<0
for a,b in zip(s[::2],s[1::2]):
 assert max(abs(a.heat-b.heat),abs(a.magneticBias+b.magneticBias),abs(a.zreturn-b.zreturn),abs(a.gainMagPlusElectric-b.gainMagPlusElectric))<1e-8
