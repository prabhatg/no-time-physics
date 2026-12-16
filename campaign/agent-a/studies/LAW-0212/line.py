from tower import *
ctx.prec=640
m=A('1.52540012842e-24')
a0=4*m*m; g=A('11.6722595627303')
Z=4*A.pi()*A('137.036')
q=16*A.pi()**2/Z
W=A(17)/16
rho=[]
for n,i in ((3,9),(9,4),(9,1)):
 r=A(i)/9
 rho.append((a0,a0+12*r/g,2*n*r,A(0)))
for i,(t,s,d) in enumerate(rows):
 rho.append((A(t),top(i,g),2*A(d),A(s-2*d)/3))
def pr(label,*a):
 print(label,*[v.str(13) for v in a],flush=True)
def at0(a,b,c,d):
 v=(1-a/b).sqrt();p=v.atanh()-v
 return 2*((c+d)*p-d*v**3/3)
N=sum(at0(*k) for k in rho)
def weights(a,b,c,d):
 # J=c beta+d beta^3
 y=(1-a/b).sqrt()
 L=y.atanh()
 R=(y*b/a+L)/2
 T=(y*(b/a)**2+3*R)/4
 # beta, beta^3 weights, then first t moment
 return (2*a*(c*(R-L)+d*(R-2*L+y)),2*a*a*(c*(T-R)+d*(T-2*R+L)))
M0,M1=map(sum,zip(*(weights(*k) for k in rho)))
def value(t,spec):
 a,b,c,d=spec
 y=(1-a/b).sqrt();L=y.atanh()
 if t==0:return at0(*spec)
 if t is a or t==a:return 2*(c*L+d*(L-y))
 if t>0 and t<a:
  k=(a/t-1).sqrt()
  J=2*(L-k*(y/k).atan())
 else:
  k=(1-a/t).sqrt()
  J=2*L+k*(abs(b-t)*a/(b*abs(t)*(y+k)**2)).log()
 return c*J+d*((1-a/t)*J+(a/t)*2*(L-y))
def z(t):return sum(value(t,k) for k in rho)
class Line:
 def __init__(self,j=2,frac='0'):
  self.j=j;self.f=f=A(frac)
  h=A(1)/j**2
  self.h=h
  self.r=(1+h/16)/W
  self.c=(h+1/A(16))/W**2
  self.b=(1-h)**2/(16*W**3)
  self.co=(1-f)/(N*W)
  self.top=self.c+self.co*M0
  self.C=1/self.top if f==0 else A(0)
  self.mass=(self.b+self.co*M1)/self.top**2 if f==0 else W/f
  self.soft=1/h+1/A(16)
 def inv(self,t):
  return self.c-self.b/(self.r-t)-self.f*t/W-self.co*t*z(t)
 def D(self,Q):
  return 1/self.inv(-A(Q))
 def tree(self,Q):
  return 1/(self.h+Q)+1/(16*(1+A(Q)))
 def density(self,t):
  J=sum((c+d*(1-a/t))*(1-a/t).sqrt() for a,b,c,d in rho if a<t<b)
  y=J*t*self.co
  return y/(self.inv(t)**2+(A.pi()*y)**2)
def verify():
 Tg=totals(cut(top,g))[0]+sum(n*(u*(1-a/u).sqrt()**3-3*a*((1-a/u).sqrt().atanh()-(1-a/u).sqrt()))/6 for n,(a,u,c,d) in zip((3,9,9),rho))
 assert abs(N/Z-1)<A('1e-12') and abs(Tg/B-1)<A('1e-12')
 pr('q N ratio stress ratio dilution',q,N,N/Z,Tg/B,Z/(W*N))
 pr('M0 M1',M0,M1)
 for a,b,c,d in rho:pr('cut',a,b,c,d)
 for j in (2,4):
  for f in ('1','.5','.1','.01','0'):
   L=Line(j,f)
   assert L.D(0).overlaps(L.soft)
   pr('model '+str(j)+' '+f+' contact total-weight contact-fraction',L.C,L.mass,L.C/L.soft)
   for Q in (A(1)/4,A(1),A(4),A(16)):
    d=L.D(Q);x=L.tree(Q)
    assert d.overlaps(1/(1/x-(1-L.f)*Q*(1-z(-Q)/N)/W))
    pr('transfer',Q,d,d/x,q*d)
   if L.f<1:
    left=L.inv(a0)
    assert left>0
    pr('left endpoint and gap right limits',left,*[L.inv(k[0]) for k in rho[3:]])
    if L.f==0:
     assert L.inv(2*rho[-1][1])>0
     pr('contact-subtracted finite Q',*[L.D(i)-L.C for i in [0,1,16]])
if __name__=='__main__':verify()
