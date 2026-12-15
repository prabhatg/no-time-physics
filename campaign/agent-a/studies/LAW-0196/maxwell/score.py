"""All energy and weight decisions use Arb on independent directed ticks."""
import csv,sys
from flint import arb as A,ctx
ctx.prec=160
def lo(x):return int((x.lower()*10**6).floor().unique_fmpz())
def hi(x):return -lo(-x)
def kin(t,g):return g*(2*t-g)/((t*t+4).sqrt()+((t-g)**2+4).sqrt())
def speed(m,n):return ((m*m-n*n)/4).sqrt()
def ball(x,y):return (x+y)/2+A(0,((y-x)/2).upper())
def fit(xs,ys):
 pairs=[(0,1),(1,2),(0,2)]
 b=sum((xs[i]-xs[j])*(ys[i]-ys[j]) for i,j in pairs)/sum((xs[i]-xs[j])**2 for i,j in pairs)
 return (sum(ys)-b*sum(xs))/3,b
def dot(x,y):return 2*sum(a*b for a,b in zip(x[:-1],y[:-1],strict=True))-x[0]*y[0]
rows=iter([list(map(int,r.split())) for r in open('verified.txt')])
cubes={}
data={}
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('L M muL variant klLo klHi gap0Lo gap0Hi gap2Lo gap2Hi ratioLo ratioHi spreadHi weight0Lo weight2Lo'.split())
pitch=A.pi()/4
shifts={l:d for l,r,d in (map(int,l.split()) for l in open('../green/shifts.txt')) if not r}
for header in rows:
 L,M,mu=header[:3]
 a,b=next(rows),next(rows)
 assert a[:2]==[L,0] and b[:2]==[L,2]
 path=f'trial-{L}-{M}-{mu}.txt'
 r,v=[list(map(int,s.split())) for s in open(path)]
 assert len(r)==len(v)==L//2+1
 overlap=dot(r,v)/A(dot(r,r)*dot(v,v)).sqrt()
 ca,cb=A(a[-1])/10**12,A(b[-1])/10**12
 c=(overlap-(ca*cb).sqrt())/((1+ca)*(1+cb)).sqrt()
 assert c>0 and c<1
 dist=(2-2*c).sqrt()
 if mu:
  # Both output intervals contain the independently matched work and force.
  for i in [7,9]:assert max(header[i],data[L][i])<=min(header[i+1],data[L][i+1])
 elif L==M:data[L]=header
 t,T,x,X=[A(q)/10**8 for q in a[2:6]]
 u,U,y,Y=[A(q)/10**8 for q in b[2:6]]
 d,D=2-T,2-t
 z=2+t-T
 ix,iy=A(a[7])/10**12,A(b[7])/10**12
 tests=[('raw',0,0,0,0)]
 if not mu:
  tests.append(('axis',0,0,ix,iy))
  if L==M:
   s=shifts[L]
   tests.extend([('shape',0,0,ix/2,iy/2),
                 ('bulk',A(s-1)/10**9,A(s+1)/10**9,ix/2,iy/2)])
 for name,o,O,f,j in tests:
  # corrected pair floors subtract O, trial ceilings subtract o after
  # including the image bound. No change in the independent charge edge.
  l,h=x-O,X+f-o
  m,n=y-O,Y+j-o
  g,G=t-h,T-l
  q,Q=u-n,U-m
  assert g>0 and q>0
  kl=(g*(2*z-g)/4).sqrt()*pitch*L
  kh=(G*(4-G)/4).sqrt()*pitch*L
  s,S=q/kin(A(2),G),Q/kin(z,g)
  photon=(9/(2+(2*pitch).cos())-2).acosh()/pitch/2
  al,ah=speed(u+d,A(2)),speed(U+D,z)
  bl,bh=speed(m+d,h+D),speed(n+D,l+d)
  low=min(k.lower() for k in (photon,al,bl))
  high=max(k.upper() for k in (photon,ah,bh))
  assert kl>10 and low>0
  wr=(t-g*9/10-h)/(t-g*9/10-l)
  assert wr.sqrt()>dist
  wr=(wr.sqrt()-dist)**2
  cut=(q+min(q*99/100,kin(A(2),G)*101/100))/2
  wm=(u-cut-n)/(u-cut-m)
  assert wr>0 and wm>0
  if M==L and not mu:
   assert s>A('1.01') and cut>A('1.01')*kin(A(2),G)
   cubes.setdefault(name,[]).append((ball(1/kh,1/kl),ball(s-1,S-1),2/(kl+kh),s-1))
  if name=='bulk':
   w=(3*(pitch.cosh()+2)/(2+pitch.cos())-2).acosh()/pitch
   v=(2+(pitch*w).cosh())*pitch.sin()/((2+pitch.cos())*(pitch*w).sinh())
   assert 0<v<A(4)/5
   target=kin(A(2),G)
   need=(q-target*101/100)/O
   speedcap=(q-O*16/25)/target
   assert speedcap>A('1.01')
   print('soft',L,'v',lo(v),hi(v),'need at least',lo(need),'remaining ratio at least',lo(speedcap),file=sys.stderr)
  out.writerow([L,M,mu,name,lo(kl),hi(kh),lo(g),hi(G),lo(q),hi(Q),lo(s),hi(S),hi(high/low-1),lo(wr),lo(wm)])
for name,col in cubes.items():
 x,y,p,q=map(list,zip(*col))
 assert len(x)==3 and all(u.contains(A('.10')) and u.contains(2*v) for u,v in zip(y,x))
 for label,z in [('outer',fit(x,y)),('floors',fit(p,q))]:
  print(name,label,*[f'[{lo(h)},{hi(h)}]' for h in z],file=sys.stderr)
