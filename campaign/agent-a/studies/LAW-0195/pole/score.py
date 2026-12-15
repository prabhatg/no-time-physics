"""Outward endpoints. At small size the kinematic score is a diagnostic only."""
from flint import arb as A,ctx
import csv,sys
ctx.prec=120
rows=[list(map(int,s.split())) for s in open('verified.txt')]
big=[list(map(int,s.split())) for s in open('big.txt')]
assert [r[:2] for r in big]==[[L,p] for L in (384,512) for p in (0,2)]
trials=[list(map(int,s.split())) for s in open('trial.txt')]
assert len(trials)==4
def dot(x,y):return 2*sum(a*b for a,b in zip(x,y,strict=True))-x[0]*y[0]
for n in [0,2]:
 u,v=trials[n:n+2]
 c=dot(u,v)/A(dot(u,u)*dot(v,v)).sqrt()
 full=(c-A('.005').sqrt()*A('.001').sqrt())/A('1.005').sqrt()/A('1.001').sqrt()
 assert full>A('.97') and (2-2*full).sqrt()<A('.25')
rows.extend([[8,*r] for r in big])
def lo(x):return int((x.lower()*10**6).floor().unique_fmpz())
def hi(x):return -lo(-x)
def kin(t,g):return g*(2*t-g)/((t*t+4).sqrt()+((t-g)**2+4).sqrt())
def speed(m,n):return ((m*m-n*n)/4).sqrt()
def bounds(x,y):return lo(x),hi(y)
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('W L klLo klHi gap0Lo gap0Hi gap2Lo gap2Hi kineLo kineHi speedLo speedHi spreadHi weakLo weakHi weight0Lo weight2Lo sep0Lo sep2Lo'.split())
for a,b in zip(rows[::2],rows[1::2],strict=True):
 W,L=a[:2]
 small=L<=64
 assert a[:2]==b[:2] and a[2]==0 and b[2]==(2*L//W if small else 2)
 t,T,x,X=[A(v)/10**8 for v in a[3:7]]
 u,U,y,Y=[A(v)/10**8 for v in b[3:7]]
 # Restore the common offset 2 - T_projected(0). Both that projected
 # and the full rest edge are inside [t,T]. The projected one is higher.
 d,D=2-T,2-t
 g,G=t-X,T-x
 h,H=u-Y,U-y
 z=2+t-T
 assert g>0 and h>0
 kl=(g*(2*z-g)/4).sqrt()*2*A.pi()*L/W
 kh=(G*(4-G)/4).sqrt()*2*A.pi()*L/W
 s,S=h/kin(A(2),G),H/kin(z,g)
 tor=2*A.pi()/W
 photon=(9/(2+(2*tor).cos())-2).acosh()/tor/2
 al,ah=speed(u+d,A(2)),speed(U+D,z)
 bl,bh=speed(y+d,X+D),speed(Y+D,x+d)
 assert al>0 and bl>0
 low=min(q.lower() for q in (photon,al,bl))
 high=max(q.upper() for q in (photon,ah,bh))
 if small:
  assert kh<10
  e0,e2=(a[7]-a[6]),(b[7]-b[6])
  assert min(e0,e2)>180000
  wt=(e0//10,e2//10)
  sep=(e0//100,e2//100)
  weak=bounds(A(2).sqrt()*(b[-2]-1)/(a[-2]+1),A(2).sqrt()*(b[-2]+1)/(a[-2]-1))
 else:
  assert kl>10 and s>A('1.01')
  # For trial expectation <= upper and spectrum >= lower, bound the
  # projection below edge - deficit. Same translated moving trial at rest.
  wr=(t-A('.0018')-X)/(t-A('.0018')-x)
  wm=(u-A('.00149')-Y)/(u-A('.00149')-y)
  assert wr>A('.6') and wm>A('.0002')
  assert (wr.sqrt()-A('.25'))**2>A('.25')
  assert A('.00149')>A('1.01')*kin(A(2),G)
  wt=(250000,200)
  sep=weak=('','')
 out.writerow([W,L,*bounds(kl,kh),*bounds(g,G),*bounds(h,H),*bounds(s,S),lo(low),hi(high),hi(high/low-1),*weak,*wt,*sep])
