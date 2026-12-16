from flint import arb as A,ctx
ctx.prec=103
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,w):return tuple(x*w for x in a)
def star(a):return a[0],-a[1],-a[2],-a[3]
def mul(a,b):
 s,x,y,z=a;t,u,v,w=b
 return (s*t-x*u-y*v-z*w,s*u+x*t+y*w-z*v,s*v+y*t+z*u-x*w,s*w+z*t+x*v-y*u)
def norm(a):return sum(x*x for x in a)
def polar(a):
 r=norm(a).sqrt()
 return scale(a,1/r),r
def derivatives(I,J,M,second):
 u,r=I;v,s=J
 # Polar V=U' and W=U'' without the local A'' that cancels in shear.
 m=star(M)
 def der(a,b):return scale(add(M,scale(mul(mul(a,m),b),-1)),1/(r+s))
 x=der(u,v)
 if not second:return 2*x[0]
 y=der(v,u); z=add(x,star(y))
 l=mul(x,m)
 w=-(mul(mul(x,scale(star(v),s)),y)[0]+mul(l,u)[0]+mul(mul(u,m),y)[0])/r
 return norm(z),2*w
def test(t,L,n,masses):
 c=(A.pi()*n/L).cos()
 Q=4*t*t*(A.pi()*n/L).sin()**2
 def sn(i):return (A.pi()*i/L).sin()
 S=[sn(2*i) for i in range(2*L)]
 F=[4*sn(i)*sn(i) for i in range(2*L)]
 Z=[4*sn(l)*sn(l+n) for l in range(L)]
 U=[sn(2*l+n) for l in range(L)]
 vals=[[A(0)]*6 for _ in masses]
 for i in range(L//2+1):
  for j in range(i+1):
   mult=(1 if i==j else 2)*(1 if i%(L//2)==0 else 2)*(1 if j%(L//2)==0 else 2)
   h=F[i]+F[j]
   M=(F[j]-F[i],-S[i],S[j],A(0))
   V=2*M[0]*t*t
   P=[polar(((h+F[l])/2-1,S[i],S[j],S[l])) for l in range(L)]
   for l,X in enumerate(P):
    k=(l+n)%L
    Y=P[k]
    a0,w0=derivatives(X,X,M,True)
    a1,w1=derivatives(X,Y,M,True)
    b=derivatives(X,Y,(2*Z[l]-h*c,-c*S[i],-c*S[j],2*U[l]),False)
    for mm,v in zip(masses,vals):
     g=t*t-mm/4
     x=(mm+g*(2+2*X[0][0])).sqrt()
     y=(mm+g*(2+2*Y[0][0])).sqrt()
     v[0]+=mult*g*(g*(a1/(x*y*(x+y))-a0/(2*x*x*x))-(w1-w0)/x)
     v[1]-=mult*2*g*b/(x+y)
     v[2]-=mult*2*x
     x=(mm+t*t*(h+F[l])).sqrt()
     y=(mm+t*t*(h+F[k])).sqrt()
     v[3]+=mult*V*V*(x-y)*(x-y)*((x+y)**2+x*y)/(8*(x*y)**3*(x+y))
     v[4]+=mult*t*t*(4*Z[l]-2*h*c)*(1+Q/(4*x*y))/(x+y)
     v[5]+=mult*x
 return [[(v/(L**3))*(1 if j%3==2 else t**3/Q) for j,v in enumerate(row)] for row in vals]
def out(name,t,L,n,parts):
 a,b,v=(sum(x[j]*c for x,c in parts) for j in range(3))
 R=b/a
 def ticks(z):
  return [int((z*10**8).lower().floor().unique_fmpz()),int((z*10**8).upper().ceil().unique_fmpz())]
 assert abs(R+1)<A('.01') or abs(R+1)>A('.01')
 print(name,t,L,n,*[i for q in (a,b,R,v/t) for i in ticks(q)],int(a>0 and abs(R+1)<A('.01')),sep=',',flush=True)
def run(t,L,n):
 s,a,b,c,d,e=test(t,L,n,[A(1)/2,A(1),A(2),A(4),A(8),A(9)])
 out('signed',t,L,n,[(a[3:],5),(c[3:],-8),(e[3:],3)])
 out('physical',t,L,n,[(a[3:],5),(c,4),(e[3:],3)])
 out('towerMin',t,L,n,[(s[3:],64),(a,64),(b[3:],84),(c,11),(d[3:],2)])
if __name__=='__main__':
 print('name,t,L,n,A0,A1,B0,B1,R0,R1,energy0,energy1,pass')
 for t in (2,4,8):
  for L in (8,16,32):
   for n in (1,2):run(t,L,n)
