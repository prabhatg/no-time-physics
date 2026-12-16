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
  for (tag,i),W in L.items():
   m=Model(tag,j,U)
   add=[a+b/16 for a,b in zip(data[j,tag],data[1,tag])]
   assert 0<add[0]<W[0]
   J=[x+y for x,y in zip(W,add)]
   for Z in [A(0),A('.04')]:
    print('prescription',i)
    x,d=case(m,J,Z)
    e,g=width(x);r=1/d
    assert abs(d*r-1)<A('.01')
    # derivative omitted entirely, or radiation kept without the charged dressing
    free=m.free*r;only=sum(z[1] for z in m.components(x))*r
    print('ticks',tag,j,i,int(Z>0),*[k for y in (e-m.m,g,g/(2-m.m),r.real,r.imag,abs(1-free),abs(1-only)) for k in endpoints(y)])
    if i==1 and Z==0:
     for P in [0,5,6,8]:
      E,G=width(x,P)
      # normalized soft tensor T00 divided by 2E², full complex energy
      Y=(x+P*P).sqrt()
      assert (d*r*Y*Y).overlaps(x+P*P)
      print('moving',tag,j,P,*endpoints(E),*endpoints(G))
