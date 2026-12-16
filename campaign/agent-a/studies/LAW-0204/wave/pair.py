from scores import *
from form import F
ctx.prec=320
def matrices(n,N,P,allv):
 states=modes(n,N,A(P),A(0),A(2)); B=len(states)
 D=arb_mat(B,B); f=arb_mat(B,1)
 opts=[('pole',0),('joint',.5),('joint',1)]
 if allv:opts.extend([('split',.5),('split',1)])
 Vs={t:arb_mat(B,B) for t in opts}
 for i,si in enumerate(states):
  x=si[0];p,E,H=x[:3]
  D[i,i]=E+H;f[i,0]=x[7]*(x[3]*len(si)).sqrt()
  for j in range(i+1):
   sj=states[j];g=(A(len(si))/len(sj)).sqrt()
   terms={t:[] for t in Vs}
   for y in sj:
    if x is y:continue
    q,G,J=y[:3]
    d=norm(sub(p,q));v=d-(E-G)*(E-G);w=d-(H-J)*(H-J)
    K=sum(kernel(x,y,A(0),'base'))
    for t in terms:
     a,l=t
     if not l:factor=1
     elif a=='joint':factor=F((v+w)*(l*l/2))
     else:factor=(F(v*(l*l))+F(w*(l*l)))/2
     terms[t].append(K*factor)
   for t,V in Vs.items():V[i,j]=V[j,i]=g*sum(terms[t])
 return D,f,Vs
def inner(x,y):return (x.transpose()*y)[0,0]
def value(H,f,e,V):
 b=a=c=A(0)
 for sign in (1,-1):
  M=arb_mat(H)
  for j in range(M.nrows()):M[j,j]-=sign*e
  spd(M)
  y=M.solve(f)
  a+=inner(f,y)
  b+=sign*inner(y,y)/(2*e)
  c-=inner(y,V*y)
 return a,b,c
def trial(n,N,Ps):
 rest=matrices(n,N,0,n==10)
 for P in Ps:
  D,f,V=matrices(n,N,P,n==10)
  T=A(P*P+4).sqrt()
  for (t,l),U in V.items():
   B,h,W=rest
   Z=W[t,l]
   for tag in [150,199]:
    m=A(tag)/100;e=(m*m+P*P).sqrt()
    a,b,c=value(B,h,m,Z);x,y,z=value(D,f,e,U)
    assert a.overlaps(x) and b.overlaps(y)
    slope=(z-c)/(2*e*y*(T-e))
    if (n,P,tag,l)==(10,2,199,0):assert A('.025717022')<slope<A('.025717023')
    a,b,_=value(B+Z,h,m,Z)
    pole=pole_energy(D+U,f,a,True)
    _,der,_=value(D+U,f,pole,U)
    S=(T-pole)/(T-e);R=b/der
    assert all(abs(o-1)<A('.01') or abs(o-1)>A('.01') for o in (S,R))
    print(n,N,P,tag,t,l,*[i for v in (slope,T,pole,S,R,a) for i in tick(v)],int(abs(S-1)<A('.01')),int(abs(R-1)<A('.01')),sep=',',flush=True)
if __name__=="__main__":
 print('n,N,P,m100,rule,L,slope0,slope1,T0,T1,pole0,pole1,S0,S1,R0,R1,contact0,contact1,gap,res')
 trial(10,26,[1,2,3])
 trial(6,14,[2])
 trial(14,26,[2])
