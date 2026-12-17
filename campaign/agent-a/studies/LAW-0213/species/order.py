from scan import *
C2=A('.15678529349682')
def fit(U,a):
 b,z,m,rows=vis(U)
 def w(H):
  v=H.tanh()
  f,g=parts(v,H,A(52)/6,A(0))
  V=a/(1-v*v)
  l,Q=solve_beta((Z*A('.99')-z-charge(v,H,A(104),-A(2)/3))/18,A(2),A(0))
  F,G=parts(l,Q,A(3),A(0))
  x=U*(1-l*l)
  return b+U*F+V*f-L,(x.sqrt()/(2*GeV),V,m+P/2+U*U*G+V*V*g,rows+[(x,U,l,Q,A(3),A(0)),(a,V,v,H,A(52)/6,A(0))])
 l=A('.01');h=A('2')
 for i in range(52):
  t=(l+h)/2
  if w(t)[0]<0:l=t
  else:h=t
 assert w(l)[0]<0<w(h)[0]
 return w(l.union(h))[1]
def check(U,a):
 d=fit(U,a)
 return diff(C2/C*pc(d),d[-1]),d
pr('alternate relative excess at both old closures',C2/C-1)
for a in [A('1')]:
 l=A('.000001');h=A('.005')
 for x in [l,A('.00001'),A('.0001'),A('.001'),h]:
  g,d=check(x,a)
  pr('U,V,a,gap,M_GeV,kc/MP,kg/MP',x,d[1],a,g,d[0],pc(d)*C2/C/MP,crossing(d)/MP)
l=A('.0001');h=A('.001')
for i in range(29):
 t=(l+h)/2
 if check(t,a)[0]<0:l=t
 else:h=t
assert check(l,a)[0]<0<check(h,a)[0]
pr('U limits, gap endpoints',l,h,check(l,a)[0],check(h,a)[0])
for s in [A('.0001'),A('.001'),l,h]:
 g,d=check(s,a)
 m,V,rho,rows=d
 pr('U,V,hlight,hheavy',s,V,rows[-2][3],rows[-1][3])
 pr('M,V,rho,rho/MP^4,kc/MP,kg/MP,Xg4',m,V,rho,rho/MP**4,pc(d)*C2/C/MP,crossing(d)/MP,X(A(4),rows))
def Zlight(u,H):return solve_beta((Z*A('.99')-vis(u)[1]-charge(H.tanh(),H,A(104),-A(2)/3))/18,A(2),A(0))[1]
assert Zlight(A('.001'),A(1))>11
def check_box(l,h,x,y):
 u=l.union(h)
 b,z,m,_=vis(l)
 d,_,r,_=vis(h)
 t=Zlight(l,x).union(Zlight(h,y))
 v=t.lower().tanh().union(t.upper().tanh())
 F,G=parts(v,t,A(3),A(0))
 def heavy(s):
  w=s.tanh()
  f,g=parts(w,s,A(52)/6,A(0))
  V=1/(1-w*w)
  return V*f,V*V*g,V
 S,N,V=heavy(x);T,O,W=heavy(y)
 low=b.union(d)+u*F+S-L
 high=b.union(d)+u*F+T-L
 pr('H bounds, maximum lower stress, minimum upper stress',x,y,low.upper(),high.lower())
 assert low<0<high
 rho=m.union(r)+P/2+u*u*G+N.union(O)
 if h-l<A('.0001'):pr('enclosed M1, V, rho, k/MP',(u*(1-v*v)).sqrt()/(2*GeV),V.union(W),rho,C2*rho.sqrt().sqrt()/MP)
check_box(A('.0001'),A('.001'),A('.8'),A(1))
check_box(l,h,A('.87111133680'),A('.87111133684'))
