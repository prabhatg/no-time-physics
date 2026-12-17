import csv
from flint import arb as A,ctx
from mesh import stencil
ctx.prec=160
def lo(x):return int((x*10**7).lower().floor().unique_fmpz())
def show(x):return [lo(x),-lo(-x)]
def box(l,h):return (A(l+h)/2+A(0,(h-l)/2))/10**10
def close(x):
 y=abs(x-1)
 assert y<A('.01') or y>A('.01')
 return int(y<A('.01'))
print('W,L,b,q,P,cTlo,cThi,cQlo,cQhi,cIRlo,cIRhi,vLo,vHi,matchLo,matchHi,relativeResidueLo,relativeResidueHi,Nlo,Nhi,speed,static,residue')
out=open('neutral.csv','w')
print('W,L,b,q,P,m,cLo,cHi,Slo,Shi,driveLo,driveHi,kLlo,kLhi,chargeLightNeutral,gap,localized',file=out)
seen=set()
for r in csv.reader(open('cert.csv')):
 W,L,b,q,*ticks=map(int,r)
 key=W,L,b,q
 assert key not in seen;seen.add(key)
 p=A(W)*q/L
 a=2*A.pi()/W
 D=(2*(p*a/2).sin()/a)**2
 omega=(9/(2+(a*p).cos())-2).acosh()/a
 m=[box(l,h) for l,h in zip(ticks[::2],ticks[1::2])]
 pole,Z,M,T,C,tw,K,H,mx,R,U=m[:11]
 assert abs(tw)<M/1000 and C>M>0 and U.overlaps(D*Z/M)
 light=pole.sqrt()/p
 charged=stencil(W,L,q,b)[0].sqrt()/p
 arg=[light,charged,(H/K).sqrt(),mx,U,R*D/omega**2,8/Z]
 label='%.2f'%float(p)
 print(*key,label,*(k for x in arg for k in show(x)),close(light/charged),close(U),close(arg[5]),sep=',')
 if len(m)==11:
  assert b==0 or p>2
  continue
 assert len(m)==18
 for j,r0 in enumerate(['1.50','1.99']):
  E0=A(r0);y,g,d=m[12+3*j:15+3*j]
  assert d>0 and g*99>100*m[11] and T>y
  c=(y-E0**2).sqrt()/p
  B=T.sqrt()-y.sqrt()
  S=B/((4+p*p).sqrt()-(E0**2+p*p).sqrt())
  kl=(1-E0*E0/4).sqrt()*L*a
  v=[light,charged,c]
  joint=all(x<A('1.01')*z for x in v for z in v)
  print(*key,label,r0,*(k for x in [c,S,B/(2-E0),kl] for k in show(x)),int(joint),close(S),int(kl>10),file=out,sep=',')
assert len(seen)==114
