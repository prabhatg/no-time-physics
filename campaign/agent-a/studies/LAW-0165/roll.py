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
 P=box(out[0][0][-1],out[1][0][-1])
 T=box(out[0][1][-1],out[1][1][-1])
 d=box(dl[n],dh[n])
 assert P.lo>0 and P.hi<Q('0.86')
 beta=d*45/(137*pi*pi)
 L=box(lo[m],hi[m])-Q('.7')
 kinetic=P*P/6
 potential=Q('.7')*(1-box(sine(dl[n],0),sine(dh[n],1)))
 assert (potential+kinetic+L).lo<=Q('.69991')<=(potential+kinetic+L).hi
 print('cells,iterations',n-m,count)
 def emit(label,b):print(label,b.show(10))
 emit('delta',d);emit('P',P);emit('T H0/V0',T);emit('mean cos',P/(Q('2.1')*T))
 emit('offset fraction',L);emit('kinetic',kinetic)
 emit('1+w DE',2*kinetic/Q('.69991'))
 emit('1+w axion',2*kinetic/(potential+kinetic))
 emit('beta degrees z=1099',beta)
 for z in (7,1):
  early=box(dl[n//(z+1)],dh[n//(z+1)])
  emit('beta degrees z='+str(z),(d-early)*45/(137*pi*pi))
  emit('early difference / total z='+str(z),early/d)
  emit('early degrees z='+str(z),early*45/(137*pi*pi))
 emit('anomaly coefficient to reach 0.35',Q('.35')/beta)
 emit('nominal residual / quoted error',(Q('.35')-beta)/Q('.14'))
 emit('today d beta / d ln(1+z), degrees',P*45/(137*pi*pi))
 return beta
if __name__=='__main__':
 for n in [2200,8800,35200]:
  b=solve(n,7)
  assert b.hi<Q('.07')
