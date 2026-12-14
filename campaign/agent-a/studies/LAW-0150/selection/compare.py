"""Exploratory local comparison. All physical normalizations are inputs."""
import sympy as s
from z3 import Reals,Or,And,SolverFor,unsat,sat
x=s.symbols('x0:26')
z,t,k,y,d=s.symbols('z t k y d',real=True)
q0=-2*x[16]*x[23]+x[17]*x[22]+x[15]*x[24]+x[21]*x[25]-x[24]*x[25]
q1=-2*x[15]*x[20]-2*x[16]*x[21]+x[14]*x[22]+x[19]*x[23]-x[22]*x[23]
# Phase-compatible illustrative block metrics. Unit tangent norms per basis vector.
for name,q,n,support,partners in [
 ('0111',q0,26,[12,13,16,17],[22,23]),
 ('1110',q1,24,[12,13,15,16],[20,21]),
 ('pure 0111',q0,26,[16],[22,23])]:
 Q=s.hessian(q,x[:n])
 v=sum((s.eye(n)[:,i] for i in support),s.zeros(n,1))
 w=Q*v
 assert v.dot(w)==0 and Q.rank()==8
 H=s.zeros(n+9)
 H[:n,n]=w
 H[n,:n]=w.T
 assert H.rank()==2
 G=s.eye(n)
 for i in partners:G[i,i]=k if n==26 else 1
 norm=v.dot(G*v)
 slope=s.factor(w.dot(G.inv()*w)/norm)
 L=H[:,n].row_join(s.eye(n+9)[:,n])
 # Canonical mass squared from dual metric on both slots.
 Ginv=s.diag(G.inv(),s.eye(9))
 M2=Ginv*H*Ginv*H/norm
 assert M2.rank()==2 and M2*M2==slope*M2 and s.cancel(M2.trace()-2*slope)==0
 print(name,'gradient',w.todok(),'rank',H.rank(),'leading nullity',n+7,'squared slope',slope)
 assert s.expand((v.T*Q*v)[0])==0
 assert H*s.Matrix.vstack(v,s.zeros(9,1))==s.zeros(n+9,1)
 # Use exchanged central supports and exchange the kinetic metric.
 perm=list(range(n))
 pairs=[(i,i+6) for i in range(12,16)]+[(16,23),(17,22),(24,25)] if n==26 else [(i,i+5) for i in range(12,17)]+[(22,23)]
 for i,j in pairs:perm[i],perm[j]=j,i
 R=s.eye(n)[perm,:]
 assert R.T*Q*R==Q and R*R==s.eye(n)
 assert s.simplify((R*w).dot((R*G*R.T).inv()*(R*w))/norm-slope)==0
def shape(B):return s.cancel((B[2]**3+B[3]**3)/sum(q**3 for q in B))
for B in ([0,1,1,t],[1,1,t,0]):
 I=shape(B)
 print('diagonal control',B,'I(1)',I.subs(t,1),'slope',I.diff(t).subs(t,1))
 assert I.diff(t).subs(t,1)!=0
 assert all(s.cancel(shape([q*k for q in B])-I)==0 for k in [2,3,-1])
r,l,a=s.symbols('r l a',real=True)
V=l*(r**2-a)**2
assert s.expand(V.diff(r,2).subs(a,r**2)-8*l*r**2)==0
assert V.diff(r,2).subs(r,0)==-4*a*l
print('lifted radial curvature at r^2=a',8*l*a,'origin',-4*l*a)
def query(label,expect,*expr):
 q=SolverFor('QF_NRA');q.add(*expr);q.set(timeout=10000)
 out=q.check();print(label,out);assert out==expect
K,D,R,A,L,B,C,Z=Reals('K D R A L B C Z')
query('metric 0111 lighter',sat,K>0,5<8*K)
query('metric 1110 lighter',sat,K>0,5>8*K)
query('metric tie',sat,K>0,5==8*K)
query('classical energy selects a branch',unsat,B==0,C==0,B!=C)
query('classical amplitudes distinct at equal energy',sat,B==0,C==0,R>0,A>0,R!=A,R<1,A<1)
V0=(2-3*D)**2
V1=(1-3*D)**2
query('shape-only bias picks 0111',sat,3*D==2,V0<V1)
query('shape-only bias picks 1110',sat,3*D==1,V1<V0)
query('identical bias at midpoint',unsat,2*D==1,V1!=V0)
query('arbitrary positive lift with fixed minimum',unsat,L>0,A>0,R>=0,L*(R*R-A)**2<=0,R*R!=A)
query('origin remains stable with positive preferred radius',unsat,L>0,A>0,-4*A*L>=0)
query('only undeformed radial minimum for negative target',unsat,A<0,L>0,R>0,L*(R*R-A)**2<=L*A**2)
query('unmeasured slope and scale ambiguity',sat,R>0,A>0,A!=R,K>0,Z>0,K*R==Z*A,K!=Z)

# Both reference points remain stationary in the tested two real directions.
x,y,lam,bias=s.symbols('x y lam bias',real=True)
W=lam*(x*x+y*y)*((x-1)**2+y*y)+bias*(x*x+y*y)*(3-2*x)
for x0 in (0,1):
    pt={x:x0,y:0}
    assert all(W.diff(i).subs(pt)==0 for i in (x,y))
    assert W.subs(pt)==x0*bias
    H=s.hessian(W,(x,y)).subs(pt)
    assert H[0,1]==0
    print('stationary input',x0,'energy',W.subs(pt),'Hessian',H.diagonal())
query('negative shape curvature under positive bound',unsat,L>3*B,L> -3*B,Or(L+3*B<=0,L-3*B<=0,L+B<=0))
query('stable lower endpoint zero',sat,L>3*B,L> -3*B,B>0)
query('stable lower endpoint one',sat,L>3*B,L> -3*B,B<0)
