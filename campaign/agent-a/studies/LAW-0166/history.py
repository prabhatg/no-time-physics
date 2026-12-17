"""Enclose the continuum boundary-value problem by monotone cell integrals.
All bounds integer in units of 10^-36. No float integration or best-fit angle."""
from math import isqrt
from boxes import Q,Box,pi
S=10**36
def div(n,d,up):return (n+(d-1)*up)//d
def box(l,h):return Box(Q(l,S),Q(h,S))
def cosine(x,up):
 # x in [0,0.6]. Alternating Taylor through degree 10 (lower) or 12 (upper).
 assert 0<=x<=6*S//10
 a=b=k=S
 for j in range(1,6+up):
  den=S*S*(2*j-1)*2*j
  a,b=a*x*x//den,div(b*x*x,den,True)
  k+= (b if up else a) if j%2==0 else -(a if up else b)
 return k
def sine(x,up):
 a=b=k=x
 for j in range(1,6+up):
  den=S*S*2*j*(2*j+1)
  a,b=a*x*x//den,div(b*x*x,den,True)
  k+= (b if up else a) if j%2==0 else -(a if up else b)
 return k
D0=S*69991//100000
def solve(n,count):
 assert n%2200==0
 m=n//1100
 mesh=range(m,n+1)
 Ebase=[0]*m+[3*S*n**3//(10*i**3)+9*S*n**4//(100000*i**4) for i in mesh]
 def inv(D,up):
  # E decreases from one node to the next. Round background in both terms.
  return [0]*m+[isqrt(S**3//(Ebase[i]+D[i]+2*(1-up)))+up for i in mesh]
 # a priori enclosures of D, delta. Tighten by intersection.
 lo=[D0]*(n+1);hi=[D0+S//4]*(n+1)
 dl=[0]*(n+1);dh=[(52*S*i**3)//(100*n**3)+1 for i in range(n+1)]
 for step in range(count):
  A,B=inv(hi,0),inv(lo,1)
  out=[]
  for up in (0,1):
   E=(A,B)[up];opp=(dh,dl)[up]
   P=[0]*(n+1);W=[0]*(n+1)
   for i in range(m,n):
    # integrate a² exactly. delta grows, cos decreases, E^-1 grows.
    c=cosine(opp[i+1-up],up)
    j=E[i+up]*(3*i*i+3*i+1)
    P[i+1]=P[i]+div(7*c*j,10*n**3*S,up)
    W[i+1]=W[i]+div(j,3*n**3,up)
   D=[D0]*(n+1);delta=[0]*(n+1)
   for i in range(n-1,m-1,-1):
    j=i+up
    D[i]=D[i+1]+div(P[j]**2*n**6*((i+1)**6-i**6),6*S*(i*(i+1))**6,up)
   for i in range(m,n):
    j=i+up
    delta[i+1]=delta[i]+div(P[j]*E[j]*n**3*(3*i*i+3*i+1),3*S*(i*(i+1))**3,up)
   out.append((P,W,D,delta))
  for i in mesh:
   lo[i]=max(lo[i],out[0][2][i]);hi[i]=min(hi[i],out[1][2][i])
   dl[i]=max(dl[i],out[0][3][i]);dh[i]=min(dh[i],out[1][3][i])
   assert lo[i]<=hi[i] and dl[i]<=dh[i]
 from boxes import root
 A,B=inv(hi,0),inv(lo,1)
 c=45/(137*pi*pi)
 total=c*box(dl[n],dh[n])
 print('beta degrees recombination',total.show())
 for v,s in (('.35','.14'),('.05','.12')):
  print('target',v,'signed pulls trial, null, opposite',*[((t-Q(v))/Q(s)).show(7) for t in [total,Box(0),-total]])
 w={}
 marks=[]
 # Flat transverse distances X in c/H0 units.
 xmin=[0]*(n+1);xmax=xmin.copy()
 for j in range(n-1,n//3-1,-1):
  xmin[j]=xmin[j+1]+div(A[j]*n,j*(j+1),0)
  xmax[j]=xmax[j+1]+div(B[j+1]*n,j*(j+1),1)
 for z in (0,Q(1,2),1,2):
  a=Q(1)/(1+z)
  i=int(n*a)
  assert i==n*a
  p=box(out[0][0][i],out[1][0][i])/a**3
  D=box(lo[i],hi[i]);I=box(A[i],B[i]);d=box(dl[i],dh[i])
  w[z]=-1+p*p/(3*D)
  pd=3*p-Q('2.1')*I*box(cosine(dh[i],0),cosine(dl[i],1))
  wa=2*p*pd/(3*D)-p*p*p*p/(3*D*D)
  r=c*p*I
  sub=Q('.9')/a**3+Q('.00036')/a**4
  print('z',z,'w, w_n, beta, beta_n, D_n, subtraction factor',*[x.show(10) for x in
    [w[z],wa,total-c*d,r,p*p,1+sub/(p*p)]])
  print('errors 10%, 10% pair ideal, with D_n 5% & E 1%, independent endpoint errors across 0.1 in n (ideal local linear)')
  e=r*root(Q(1,800),2)
  print(*[b.show(12) for b in (r/10,e,r*root(Q(42,80000),2),e/10/root(Q(2),2))])
  X=box(xmin[i],xmax[i])
  if z:
   # Cauchy bound normalized to true inverse coupling squared
   ratio=(D-Dprev)*(X-Xprev)*Iprev*aprev/((dprev-d)*(dprev-d))
   print('endpoint bound ratio',ratio.show(5))
   assert ratio.lo>1
  Xprev,Iprev,Dprev,dprev,aprev=X,I,D,d,a
  def delta_at(a_interval):
   j=int(a_interval.lo*n);k=min(n,int(a_interval.hi*n)+1)
   return box(dl[j],dh[k])
  exp05=sum(Q(1,20)**k/__import__('math').factorial(k) for k in range(15))
  shift=Box(exp05,exp05+Q(1,10**26))
  bias=10*c*(d-delta_at(a/(shift*shift)))/r-1
  print('forward slope relative error',bias.show(6))
  if z:
   bias=10*c*(delta_at(a*shift)-delta_at(a/shift))/r-1
   print('centered slope relative error',bias.show(6))
  marks.append((z,r,e))
  if z==0:assert w[z].lo>-1 and wa.hi<0
 print('z=1 secant wa',(2*(w[1]-w[0])).show(9))
 return marks
if __name__=='__main__':
 for n in [6600,26400,52800]:
  print('mesh',n)
  marks=solve(n,7)
 with open('precision.svg','w') as f:
  def out(s):print(s,file=f)
  out('<svg xmlns="http://www.w3.org/2000/svg" width="850" height="376" viewBox="0 0 850 376"><rect width="850" height="376" fill="#102635"/><g font-family="sans-serif" fill="white">')
  def txt(x,y,s,t=17):out(f'<text x="{x}" y="{y}" font-size="{t}">{s}</text>')
  txt(30,42,'Rotation slows toward higher redshift',26)
  txt(30,74,'Frozen rolling trial   /   angular slope in arcseconds per unit ln(1+z)',17)
  txt(31,114,'z');txt(133,114,'Slope');txt(650,114,'Target 1σ error')
  for i,(z,r,e) in enumerate(marks):
   y=143+46*i
   txt(31,y+6,str(z))
   w=int(440*r.lo/marks[0][1].lo)
   out(f'<rect x="132" y="{y-11}" width="{w}" height="22" fill="#55d1bd"/>')
   txt(145+w,y+6,f'{float(r.lo+r.hi)*1800:.2f}');txt(654,y+6,f'{float(e.lo+e.hi)*1800:.3f}')
  txt(30,350,'Two epochs, 10% on the squared ratio, independent slope errors, expansion held exact.',16)
  out('</g></svg>')
