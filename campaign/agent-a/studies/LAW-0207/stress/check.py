from band import *
ctx.prec=320
I=diag([1,1])
J=M([[0,1],[-1,0]])
f=M([[r(2).sqrt()],[1]])
eta=[1,-1,-1,-1]
def dot(p,k):return sum(x*y*w for x,y,w in zip(p,k,eta))
def anti(X,Y):return X*Y+Y*X
def quad(v,A,u):return real((star(v)*A*u)[0,0])
def eig(A):
 tiny(A-star(A))
 a,b,d=real(A[0,0]),real(A[0,1]),real(A[1,1])
 delta=((a-d)*(a-d)+4*b*b).sqrt()
 return (a+d-delta)/2,(a+d+delta)/2
def tick0(x):
 v=real(x)*10**10
 i=int((v.mid()+r('.5')).floor().unique_fmpz())
 assert abs(v-i)<1
 return i
def off(P2,h):
 # Direct density and transverse products from on-shell spin projectors.
 z=P2/4
 H=(1+h*h).sqrt()
 x=(H*H+z).sqrt();y=(1+z).sqrt()
 G=(x*y/H).sqrt()
 R=(1+(1+z)/(x*y))/2
 T=(1+(z-1)/(x*y))/2
 v=h*h-(x-y)*(x-y)
 return -r(2).sqrt()*e2*G*(R*v/(h*h)-T)*(1/(v+r('.25'))+1/(16*(v+1)))
def rot(p,h,g):
 P2=sum(a*a for a in p[1:])
 H=(1+h*h).sqrt()
 x=2*(H*H+P2/4).sqrt()
 y=2*(1+P2/4).sqrt()
 j=g*(off(P2,h)-2*(H+1)*off(r(0),h)/(x+y))/(y-x)
 return M([[j.cos(),j.sin()],[-j.sin(),j.cos()]])
def kin(s,t,Q,P,axis):
 # spacelike wave points in x before boost. Common y=1 only on spacelike off-shell check.
 k=Q.sqrt()
 x=(s-t-Q)/(2*k) if Q>0 else r(0)
 y=r(1) if s==0 else r(0)
 E=(s+x*x+y*y).sqrt()
 a=[E,x,y,r(0)]
 b=[E,x+k,y,r(0)]
 w=P/E
 z=(1+w*w).sqrt()
 for v in (a,b):
  v[0],v[axis]=z*v[0]+w*v[axis],z*v[axis]+w*v[0]
 q=[j-i for i,j in zip(a,b)]
 tiny(dot(a,a)-s);tiny(dot(b,b)-t);tiny(dot(q,q)+Q)
 return a,b,q

def stress(C,h,g,s,t,Q,P,axis):
 p,k,q=kin(s,t,Q,P,axis)
 d,b,a=real(C[0,0]),real(C[1,0]),real(C[1,1])
 u=M([[b/(s-d)],[1]])
 v=M([[b/(t-d)],[1]])
 K=lambda x:x-a-b*b/(x-d)
 A=(K(t)-K(s))/(t-s) if abs(t-s)>r('1e-30') else 1+b*b/((s-d)*(s-d))
 H=s*A-K(s)
 tiny(quad(v,I,u)-A)
 tiny(quad(v,C,u)-H)
 tiny((s*I-C)*u-M([[0],[K(s)]]))
 tiny((t*I-C)*v-M([[0],[K(t)]]))
 n=(quad(v,I,v)*quad(u,I,u)).sqrt()
 B=(J*C-C*J)/10
 tiny(B-star(B))
 R=rot(p,h,g);S=rot(k,h,g);W=S*star(R)
 Cp=R*C*star(R);Ck=S*C*star(S)
 Tu=R*u;Tv=S*v
 T={};Y={};Z={}
 for i,j in product(range(4),repeat=2):
  f=eta[i]*int(i==j)
  x=p[i]*k[j]+p[j]*k[i]-f*dot(p,k)
  y=q[i]*q[j]+Q*f
  T[i,j]=x*I+f*C
  Y[i,j]=y*B
  Z[i,j]=S*T[i,j]*star(R)
  tiny(quad(v,T[i,j],u)-(x*A+f*H))
  tiny(quad(Tv,Z[i,j],Tu)-quad(v,T[i,j],u))
  tiny(quad(Tv,S*Y[i,j]*star(R),Tu)-quad(v,Y[i,j],u))
 def div(M0,j):
  return sum((q[i]*eta[i]*M0[i,j] for i in range(4)),I*0)
 for j in range(4):
  tiny(div(T,j)-(p[j]*(t*I-C)-k[j]*(s*I-C)))
  tiny(div(Y,j))
  tiny(div(Z,j)-(p[j]*(t*I-Ck)*W-k[j]*W*(s*I-Cp)))
 if s==0:return
 tiny(K(s));tiny(K(t))
 if abs(s-t)>r('1e-30'):
  for z in T.values():tiny(quad(v,z,u))
  amp=quad(v,Y[2,2],u)/n
  tiny(abs(amp)-Q*abs(t-s)/10)
  return amp
 for z in Y.values():tiny(quad(v,z,u))
 exact=quad(v,T[0,0],u)/n
 tiny(exact-(2*p[0]*k[0]-Q/2))
 naive=quad(Tv,T[0,0],Tu)/n
 if Q==0:
  tiny(exact-2*p[0]*p[0])
  for i in range(1,4):
   tiny(quad(v,T[i,i],u)/n-2*p[i]*p[i])
 return naive/exact

def study(h):
 d,u,v=band(0,h,r('.5'))
 for P in (0,5,6,8):
  D,U,V=band(P,h,r('.5'))
  tiny(U[0,1]-off(r(P*P),h))
 for l in [r(1),r('.01')]:
  A=d*d+l*anti(d,u)+l*l*(u*u+anti(d,v))
  lo=eig(A)[0]
  for m in (r('1.5'),r('1.99')):
   s=m*m
   tag=[float(h),float(l),float(m)]
   if lo<s:
    print('fail',*tag,'unstable' if lo<0 else 'below_target',tick0(lo))
    continue
   assert lo>s
   cost=quad(f,(A-s*I).inv(),f)
   C=A-f*star(f)/cost
   b,t=eig(C)
   tiny(b-s)
   vec=(A-I*s).inv()*f
   vec=vec/quad(vec,I,vec).sqrt()
   tiny((C-s*I)*vec)
   free=quad(vec,d*d,vec)
   exch=quad(vec,A-d*d,vec)
   contact=quad(vec,C-A,vec)
   tiny(free+exch+contact-s)
   assert free>s and contact<0
   print('cal',*tag,*map(tick0,[cost,t,free,exch,contact]))
   stress(C,h,l,r(0),r(-1),r(1),r(0),3)
   for Q in [r(0),r('.25'),r(1),r(4)]:
    for P in map(r,(0,5,6,8)):
     qtag=[*tag,float(Q),float(P)]
     a=stress(C,h,l,s,s,Q,P,1)
     z=stress(C,h,l,s,s,Q,P,3)
     stress(C,h,l,t,t,Q,P,3)
     if Q==0:
      E=(s+P*P).sqrt()
      print('forward',*qtag,*map(tick0,[E,(free-s)/(2*E),-contact/(2*E)]))
     else:
      amp=stress(C,h,l,s,t,Q,P,3)
      print('wave',*qtag,*map(tick0,[a,z,abs(amp)]),int(abs(a-1)>r('.01')),int(abs(z-1)>r('.01')))
if __name__=='__main__':
 print('h lambda^2 m [Q P] tick=1e-10 abs error <1 tick')
 print('cal: cost excited_squared free exchange contact')
 print('forward: E extra_energy_free extra_energy_no_contact')
 print('wave: naive_00_parallel naive_00_perp transition_yy flags_gt1pct')
 for h in [r(1),r('.5')]:study(h)
