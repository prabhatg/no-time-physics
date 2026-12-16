from dressed import *
from ast import literal_eval
def endpoints(x):
 return [int((x.lower()*10**12).floor().unique_fmpz()),int((x.upper()*10**12).ceil().unique_fmpz())]
data={}
for row in open('real.log'):
 _,M,t,L=row.split(maxsplit=3)
 data[int(M),int(t)]=[A(a).union(A(b))/10**14 for a,b in literal_eval('['+L.replace(') (','),(')+']')]
for j in (2,4):
 for U,L in moments(j):
  if U!=20:continue
  for tag in (150,199):
   m=Model(tag,j,U)
   W=L[tag,1]
   J=[a+b+c/16 for a,b,c in zip(W,data[j,tag],data[1,tag])]
   # Absolute correction to the subtracted real inverse at s=0
   # bounded by n * integral |delta-rho|/(t-n)^2 for t>=4
   q0=sum(z.physical(C(0)) for z in m.channels).real
   bound=q0-m.rest+m.n*J[-1]
   print('spacelike upper',tag,j,bound)
   refined=q0-m.rest+m.n*(1-m.n/U)*J[-1]
   print("refined",tag,j,refined)
   assert refined<0 and q0<m.base
   for Z in [A(x)/100 for x in (1,2,5,7)]:
    x,d=case(m,J,Z)
    ratio=width(x)[1]/(2-m.m)
    print('test',tag,j,Z,*endpoints(ratio))
