from pole import *
ctx.prec=132
def cell(a,b):return a.union(b)
def atanhc(z):
 if z<=0:return A(1)
 r=z.sqrt()
 return r.atanh()/r
def compute(M,N):
 mu=1/A(M);t=mu*mu
 base=2+mu
 W=e2/(256*pi**4)
 tot={tag:[A(0)]*5 for tag in (150,199)}
 # v=4+y*b; s=E²; b=(E-mu)²-4. Exact rectangular enclosure.
 ys=[(A(i)/N,A(i+1)/N) for i in range(N)]
 span=(A(20).sqrt()-base)/N
 for i in range(N):
  L=base+i*span;R=L+span
  E=L.union(R);s=E*E
  bl=(L-mu)*(L-mu)-4;br=(R-mu)*(R-mu)-4
  if i==0:bl=A(0)
  b=bl.union(br)
  total=A(0)
  for y,z in ys:
   vl=4+y*bl;vr=4+z*br
   v=vl.union(vr)
   dl=(1-z)*bl;dr=(1-y)*br
   u=(dl+2*L*mu).union(dr+2*R*mu)/2
   ll=dl*(dl+4*L*mu);lr=dr*(dr+4*R*mu)
   beta2l=y*bl/vl;beta2r=z*br/vr
   # lambda/(4u²) = 1 - s*t/u²
   rl=(beta2l*ll/(4*(dr/2+R*mu)**2)).lower()
   rh=(beta2r*(1-L*L*t/(dr/2+R*mu)**2)).upper()
   assert rh<1
   I=atanhc(rl).union(atanhc(rh))
   J=(I+1/(1-rl).union(1-rh))/2
   f=8*(2*u*u+2*u*v+v*(v-t))/(u*u)*I-16*(t+2)*s/(u*u)*J
   assert f.upper()>0
   F=max(A(0),f.lower()).union(f.upper())
   total+=(ll*beta2l).sqrt().union((lr*beta2r).sqrt())*F
  for tag,T in tot.items():
   m=A(tag)/100
   v=total*W*(2*span/N)*b/(E*(s-m*m)**2)
   T[-1]+=v
   for k in range(4):
    T[k]+=v;v=v/(s-m*m)
 return tot
if __name__=='__main__':
 import json
 data={}
 for M in (1,2,4):
  res=compute(M,160)
  for tag,L in res.items():
   assert all(x.is_finite() for x in L)
   print('real',M,tag,*[(int((x.lower()*10**14).floor().unique_fmpz()),int((x.upper()*10**14).ceil().unique_fmpz())) for x in L],flush=True)
