from flint import arb as A,ctx
import z3 as z
import numpy as np
x,y,u,v,p,q,w=z.Reals('x y u v p q w')
def test(s,c,a=z.unsat):
 b=z.SolverFor('QF_NRA');b.add(*c)
 r=b.check();print(s,r);assert r==a
 if r==z.sat:print(b.model())
test('same_energy',[16*w*((u+v)**2-(u-v)**2)!=64*w*u*v])
test('same_local_claim',[x>0,y<0,100*u>=99*x,100*u<=99*y])
test('matched_local_fit',[x>.0628,y<.0452,100*u>=99*x,100*u<=101*y])
test('minimax15',[x>.0628,y<.0452,100*u>=85*x,100*u<=115*y])
test('matched_total',[x>0,y>0,u!=0,v!=0,x*u+y*v==0],z.sat)
test('lag',[w>=0,w<=z.RealVal('.008')+z.RealVal('.096')*w,w>z.RealVal('.016')])
test('matched_sign_rival',[x>0,y<0,x+y==0,x*x==y*y],z.sat)
for prec in [128,192]:
 ctx.prec=prec
 W=A('.016');M=A(8);C=A(8);T=A(12);H=A('.01')
 B=M+T*C*W
 rem=T*C*(B+W)+H*B
 assert rem<1000 and A(8)/A(1).exp()<3
 print(prec,'thin shell correction upper cap',rem.str(12))
 x,y,a,b=[A(s.split()[4],'1e-8') for s in open('high.log').readlines()[:4]]
 assert x>A('.0628') and y<A('.0452') and a>0 and b<0
 print(prec,'rounded minimax relative error',( (x-y)/(x+y) ).str(10))
z=np.loadtxt('test.log',skiprows=2)
assert max(abs(z[z[:,0]==32,10]))<5e-9
a=z[(z[:,0]==32)&(abs(z[:,2])==.0001)]
assert len(a)==4 and max(abs(a[:,-1]))<.001
a=np.loadtxt('second.log',skiprows=1)
for a0 in [.0003,.001]:
 b=a[(a[:,0]==32)&(abs(a[:,2])==a0)]
 print(a0,'improvements',sum(abs(b[:,5])<abs(b[:,4])),len(b))
