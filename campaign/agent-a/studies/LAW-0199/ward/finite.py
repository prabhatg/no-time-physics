from flint import arb as A,ctx
ctx.prec=180
for row in open('hol.log'):
 W,L,twist,curv=map(int,row.split())
 a=2*A.pi()/W
 c=A(0);d=A(0)
 for j in range(L):
  t=2*A.pi()*j/L
  z=3*(2+a.cosh())/(2+t.cos())
  f=(z-2).acosh()
  c-=((f/a)**2-1)*t.cos()/L
  d+=(2*f*z/(a*a*(2+t.cos())*f.sinh()))*t.sin()*t.sin()/L
 M=(1+3*(((3*(2+a.cosh())-2).acosh()/a)**2-1)).sqrt()
 C=5*c*c*(d if d<c else c)**2/(128*M**7)
 assert c>0 and d>0 and (c<d or d<c)
 print(W,L,*[int((x*10**10).floor().unique_fmpz()) for x in (c,d,C)],'all' if curv>0 else 'partial')
