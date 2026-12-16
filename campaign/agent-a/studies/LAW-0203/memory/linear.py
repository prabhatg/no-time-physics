from dynamics import *
def slope(S,E):
 # scale all e² terms by s. Coefficient of B at s=0, at fixed E.
 f=S.f
 slope=A(0);bare=A(0);lab=A(0);d=A(0);v0=A(0)
 for sign in (1,-1):
  z=E*sign
  y=(S.D-S.I*z).solve(f)
  v0+=inner(y,f)
  d+=sign*inner(y,y)/(2*E)
  lab-=inner(y,S.lab*y)
  base=-inner(y,(S.C+S.N)*y)
  slope+=base-inner(f,S.G*y)
  bare+=base
  for i,j,r,g,h,l,t in S.rec:
   yi=y[i,0];yj=y[j,0]
   x=yi+l*f[i,0];w=yj+t*f[j,0]
   bare+=yi*(g*yi+h*yj)/(r-z)
   slope+=x*(g*x+h*w)/(r-z)
 assert (lab-slope).contains(0) and abs(lab-slope)<A('1e-25')
 return v0,d,bare,lab
rest=Sector(10,26,0,0)
print('P,m,bareLo,bareHi,cloudLo,cloudHi')
for P in (1,2,3):
 S=Sector(10,26,P,0)
 for tag in (150,199):
  m=A(tag)/100
  E=(m*m+P*P).sqrt()
  x=slope(rest,m);z=slope(S,E)
  for j in (0,1): assert (z[j]-x[j]).contains(0)
  q=[(z[j]-x[j])/(2*E*z[1]*(S.T-E)) for j in (2,3)]
  assert all(v>0 for v in q)
  print(P,tag,*[a for v in q for a in tick(v)],sep=',')
