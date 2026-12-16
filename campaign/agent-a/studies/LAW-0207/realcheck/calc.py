import numpy as np
I=np.eye(4,dtype=complex)
Z=np.zeros((2,2))
G=[np.diag([1,1,-1,-1])]
for sigma in (np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])):
 G.append(np.block([[Z,sigma],[-sigma,Z]]))
G=np.array(G)
G5=1j*G[0]@G[1]@G[2]@G[3]
eta=np.array([1.,-1.,-1.,-1.])
def dot(x,y):return sum(x*y*eta)
def slash(x):return np.einsum('i,ijk->jk',x*eta,G)
def explicit(s,v,m,c):
 E=np.sqrt(v)/2
 P=np.sqrt(E**2-1)
 p=np.array([E,P*np.sqrt(1-c*c),0,P*c])
 q=np.array([E,-p[1],0,-p[3]])
 w=(s-v-m*m)/(4*E)
 k=np.array([w,0,0,np.sqrt(w*w-m*m)])
 assert abs(dot(p+q+k,p+q+k)-s)<1e-12
 A=m*m+2*dot(p,k);B=m*m+2*dot(q,k)
 def mat(e):
  return ((2*dot(p,e)*I+slash(e)@slash(k))/A-(2*dot(q,e)*I+slash(k)@slash(e))/B)@G5
 assert abs(mat(k)).max()<2e-13
 out=[]
 for e in (np.array([0.,1,0,0]),np.array([0.,0,1,0]),np.array([k[3],0,0,k[0]])/m):
  assert abs(dot(k,e))<1e-12 and abs(dot(e,e)+1)<1e-12
  a=mat(e)
  z=np.trace((slash(p)+I)@a@(slash(q)-I)@G[0]@a.conj().T@G[0])
  assert abs(z.imag)<1e-12 and z.real>=-1e-12
  out.append(z.real)
 return out
def lam(s,v,m):
 return (s-v-m*m)**2-4*v*m*m
def reduced(s,v,m,c):
 t=m*m
 L=np.sqrt(lam(s,v,m)*(1-4/v))
 x=(s-v-t-L*c)/4
 y=(s-v-t+L*c)/4
 w=v/2-1
 a=2/(t+2*x);b=-2/(t+2*y)
 r=(a-b)/2
 aa=a*a+b*b*(1+t+2*y)+2*a*b*(w+x)
 ap=a+b*(w+x)
 aq=a*w+b*(1+y)
 ak=a*x+b*(y+t)
 return -4*(aa*(w+1)+2*r*(ap*y-x*aq+(w+1)*ak)+r*r*(-4*x*y+2*t*w+4*t))
def quad(m,n):
 c,z=np.polynomial.legendre.leggauss(n)
 u=np.pi*(1+c)/4
 f=np.sin(u)**2
 h=np.sin(2*u)*np.pi*z/4
 lo=(2+m)**2
 s=(lo+(20-lo)*f)[:,None]
 upper=(np.sqrt(s)-m)**2
 v=4+(upper-4)*f[None,:]
 jac=(20-lo)*h[:,None]*(upper-4)*h[None,:]
 angle=sum(w*reduced(s,v,m,y)/2 for w,y in zip(z,c))
 assert np.min(angle)>0
 return np.sum(jac*angle*np.sqrt(lam(s,v,m)*(1-4/v))/s/(s-1.99**2)**2)*.49969810429996/(256*np.pi**4)
for m in (.25,.5,1.):
 print('m',m,'s v c transverseX transverseY longitudinal total')
 for s,v in [(16,6),(20,5)]:
  for c in [-1,-.4,0,.7,1]:
   a=explicit(s,v,m,c);t=sum(a)
   assert t>0
   for d in (c,-c):
    assert abs(reduced(s,v,m,d)/t-1)<1e-10
   print(s,v,c,*['%.10g'%x if abs(x)>1e-13 else '0' for x in a+[t]])
 for n in [16,32,64,128]:
  r0=quad(m,n)
  print('integral',m,n,'%.13g'%r0,flush=True)
  if n==128:assert abs(r0/prev-1)<1e-7
  prev=r0
