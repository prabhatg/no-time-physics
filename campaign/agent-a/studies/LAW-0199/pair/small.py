"""Eight sites. Enumerate individual emitted modes, eliminate each star by its column.
No off-diagonal exchange formula or C++ matrix used in this check."""
from flint import arb as R,ctx,arb_mat
from csv import reader
ctx.prec=144
L=8
I=range(L)
a=R.pi()/4
def disp(i,m):
 return (3*(2+(a*m).cosh())/(2+(i*a).cos())-2).acosh()/a
w=[disp(i,1) for i in I]
u=[disp(i,0) if i else R(0) for i in I]
k=[2*(a*i/2).sin()/a for i in I]
def shells(j):
 for y in I:
  for z in I:
   if not (j or y or z):continue
   s=k[y]**2+k[z]**2
   D=k[j]**2+s
   o=(u[j]**2+u[y]**2+u[z]**2).sqrt()
   yield 1/(8*(a*L)**3*D),s*o/(16*(a*L)**3*D**2)
A=[sum(p for p,t in shells(j)) for j in I]
modes=[]
for j in I:
 for y in I:
  for z in I:
   if not (y or z):continue
   d=k[j]**2+k[y]**2+k[z]**2
   om=(u[j]**2+u[y]**2+u[z]**2).sqrt()
   modes.append((j,om,om*(k[y]**2+k[z]**2)/(16*(a*L)**3*d**2)))
def jet(i):
 t=a*i
 v=3*(2+a.cosh())/(2+t.cos())
 e=w[i]*a
 c=v*t.sin()/(2+t.cos())
 f=v*(t.cos()/(2+t.cos())+2*t.sin()**2/(2+t.cos())**2)
 r=c/e.sinh()
 return r,r*r+e*(f-(v-2)*r*r)/e.sinh()
def J(i,j):
 l=(i-j)%L
 return (w[i]**2-w[l]**2)/(2*(w[i]*w[l]).sqrt()*k[j]) if j else jet(i)[0]
def C(i,j):
 l=(i-j)%L
 return (w[l]**2-w[i]**2)/k[j]**2 if j else jet(i)[1]
def Rho(i,l,s):
 return (w[i]+s*w[l])/(2*(w[i]*w[l]).sqrt())
mass=[]
for i in I:
 f=sum(A[(i-l)%L]*(w[i]/w[l]+w[l]/w[i])/4 for l in I)
 for j,o,b in modes:
  l=(i-j)%L
  f+=b*(C(i,j)/(2*w[i])-J(i,j)**2*(1/(o+w[l]-w[i])+1/(o+w[l]+w[i])))
 mass.append(f)
d=[w[i]+mass[i]-mass[0]/w[i] for i in I]
base=[sum(b*J(i,j)**2*(1/(o+d[(i-j)%L]-d[i])+1/(o+d[(i-j)%L]+d[i])) for j,o,b in modes) for i in I]
def matrix(P,E):
 # Bare zero-photon block and anomalous vacuum block
 H=arb_mat(16,16)
 for i in I:
  s=(P-i)%L
  for l in I:
   t=(P-l)%L
   J0=A[(i-l)%L]
   H[i,l]=H[i+8,l+8]=-J0*Rho(i,l,1)*Rho(s,t,1)
   B=-J0*Rho(i,l,-1)*Rho(s,t,-1)
   H[i,l+8]=H[i+8,l]=B
  for off,z in [(0,E),(8,-E)]:
   H[i+off,i+off]+=d[i]+d[s]+base[i]+base[s]-z
 for i in I:
  s=(P-i)%L
  for j,o,b in modes:
   l=(i-j)%L
   t=(P-l)%L
   # Same signed photon momentum j for either emitter. Orientation stored in k[j].
   x=J(i,j);y=J(t,j)
   B=b*x*y*(1/(o+d[i]+d[l])+1/(o+d[s]+d[t]))
   H[i,l+8]+=B
   H[i+8,l]+=B
   for off,z in [(0,E),(8,-E)]:
    e=d[l]+d[s]+o-z
    assert e>0
    a1=i+off;a2=l+off
    # Overlapping labels at j=0 must be accumulated, including cross terms.
    for r,p in [(a1,x),(a2,-y)]:
     for c,q in [(a1,x),(a2,-y)]:
      H[r,c]-=b*p*q/e
    H[a1,a1]-=b*x*x/(e+2*d[i])
    H[a2,a2]-=b*y*y/(e+2*d[t])
 return H
def inertia(H):
 assert all(H[i,j].overlaps(H[j,i]) for i in range(16) for j in range(16))
 n=0
 for i in range(16):
  assert H[i,i]>0 or H[i,i]<0
  if H[i,i]<0:n+=1
  for j in range(i+1,16):
   for k in range(i+1,16):
    H[j,k]-=H[j,i]*H[i,k]/H[i,i]
 return n
for row in reader(open('levels.csv')):
 L0,W,g,p,h,t,u,l,r,eta=map(int,row)
 if L0!=8 or not h:continue
 T=R(t)/10**10
 assert all(d[i]+d[(p-i)%8]>T for i in I)
 assert any(d[i]+d[(p-i)%8]<R(u)/10**10 for i in I)
 signs=[inertia(matrix(p,R(k)/10**10)) for k in (0,l,r)]
 assert signs==[0,0,1]
 print(p,'bath columns per sheet',3*len(modes)*8,'negative pivots',*signs)
