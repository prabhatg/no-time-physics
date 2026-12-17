"""Use directed output ticks, no inference from the fitted variational midpoint."""
from flint import arb as A,ctx
import csv,sys
ctx.prec=140
def lo(x):return int((x.lower()*10**7).floor().unique_fmpz())
def hi(x):return -lo(-x)
def read(p):return [list(map(int,l.split())) for l in open(p)]
def K(t,g):return g*(2*t-g)/((t*t+4).sqrt()+((t-g)**2+4).sqrt())
def dot(a,b):return 2*sum(x*y for x,y in zip(a[:-1],b[:-1],strict=True))-a[0]*b[0]
I=iter(read('verified.txt'))
origin={l:c for l,_,c in read('origins.txt')}
sums={v[0]:[A(x)/10**13 for x in v[1:5]] for v in read('../images/scores.txt')}
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('L mass variant klLo gap0Lo gap0Hi gap2Lo gap2Hi Slo Shi missingLo spreadHi weight0Lo weight2Lo'.split())
for header in I:
 L,M,mass=header[:3]
 v,a,b=[[A(x)/10**12 for x in next(I)] for _ in range(3)]
 l,m,t,T,u,U=v[0],v[2],v[4],v[7],v[8],v[11]
 X,Y=a[1],b[1]
 r,s=read(f'trial-{L}-{L}-{mass}.txt')
 va,vb=a[7]+a[9],b[7]+b[9]
 overlap=(dot(r,s)/A(dot(r,r)*dot(s,s)).sqrt()-(va*vb).sqrt())/((1+va)*(1+vb)).sqrt()
 radius=(2-2*overlap).sqrt()
 d,D=2-T,2-t
 # Raw inclusive weight. The common source translates both matter indices.
 G=T-l;g=t-X;h=u-Y
 goal=K(A(2),G)
 assert h>goal*A('1.01')
 cut=(h+goal*A('1.01'))/2
 wr=((t-g*9/10-X)/(t-g*9/10-l)).sqrt()-radius
 wm=(u-cut-Y)/(u-cut-m)
 assert wr>0 and wm>0
 for mode in (['raw'] if mass else ['raw','static','charged']):
  c=C=ix=iy=al=ah=bl=bh=A(0)
  if mode!='raw':
   c=A(origin[L]-1)/10**9;C=A(origin[L]+1)/10**9
   # The independent LAW-0196 work correction is at most half of axial.
   cos=[(2*A.pi()*i/L).cos() for i in range(L)]
   def work(u,cloud):
    moment=sum((u[0]+2*sum(u[i]*cos[(i*j)%L] for i in range(1,L//2)))**2*min(j,L-j)**2 for j in range(L))
    ratio=moment/(L**3*dot(u,u))
    return (ratio+cloud/4)/(2*A.pi()*L*4)
   ix,iy=work(r,va),work(s,vb)
  if mode=='charged':al,ah,bl,bh=sums[L]
  # d0,d2 are subtracted from charged energies before the common mass reset
  # (+d0 to both sectors); rest target uses the same calibrated T0.
  z=A(2)+t-T
  x=t-X+c-ix-ah;y=T-l+C-al
  j=u-Y+c-iy-bh;k=U-m+C-bl
  score=j/K(A(2),y)
  kl=(x*(2*z-x)/4).sqrt()*L*A.pi()/4
  assert kl>10 and score>A('1.01')
  if not mass and mode=='raw':assert score>A('1.10')
  speeds=[]
  for E0,F0,E2,F2 in [(z,A(2),u+d+al-bh,U+D+ah-bl),(l+d-C+al,X+D-c+ix+ah,m+d-C+al,Y+D-c+iy+ah)]:
   speeds.extend([((E2**2-F0**2)/4).sqrt(),((F2**2-E0**2)/4).sqrt()])
  speeds.append((A(5)/2).acosh()*2/A.pi())
  spread=max(h.upper() for h in speeds)/min(h.lower() for h in speeds)-1
  out.writerow([L,mass,mode,lo(kl),lo(x),hi(y),lo(j),hi(k),lo(score),hi(k/K(z,x)),lo(j-A('1.01')*K(A(2),y)),hi(spread),lo(wr**2) if mode=='raw' else '',lo(wm) if mode=='raw' else ''])
