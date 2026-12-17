from z3 import *
def check(tag,cond,expect=unsat):
    s=SolverFor('QF_NRA');s.set(timeout=10000);s.add(*cond)
    r=s.check();print(tag,r)
    assert r==expect
p,q,k,c,F,G,X,Y,D,I,P,R,S,T,A,E,u,v,N,m,x,y,z,a,b=Reals('p q k c F G X Y D I P R S T A E u v N m x y z a b')
cut=[k>0,k<=Q(3,8),p>0,p<=k,q>0]
check('massless_cut',[p>0,q>0,c>=-1,2*p*q*(1-c)>4*p*q])
check('one_soft',[*cut,4*p*q>=1,q<=k])
check('one_price',[*cut,4*p*q>=1,4*k*(p+q)<4*k*k+1])
check('two_price',[*cut,p*q>=1,4*k*(p+q-2)<4*k*k+1])
check('outside_cut',[k==Q(2,5),p==k,q*p==1,4*k*(p+q-2)<4*k*k+1],sat)
counts=[D>=0,I>=0,P>=0,R>=0,F==D-I,G==P-R,X==F+2*G,Y==-2*F-2*G]
check('one_reaction',[*counts,X>0,Y>0,G==0])
check('integrated_counts',[*counts,2*X+Y!=2*G])
known=[*counts,2*G>=.2196,S>=.6505,S<=D+P,E>=2*P+Q(29,20)*S]
check('one_pass',[*known,E<=1])
check('cycling',[*known,E>1,X>0,Y>0,F<0],sat)
check('bypass',[*counts,2*G==.2196,S==.6505,D==0,R==0,S<=D+P+T,T>0,X>0,Y>0],sat)
# Complex singlet-doublet lower bound after the spectral distance estimate.
gap=[T>0,N>m+.01,m>0,x<=y,y<=m+.01,x>0,z==N-m-.01,
     (x-m)*z>=-T,(y-m)*z<=T]
check('gap',[*gap,(y-x)*z>2*T])
check('phase_floor',[T>0,N>0,m>0,-T<=2*p, T*(m*m+N*N)+2*N*m*p<T*(m*m+N*N-m*N)])
check('portal_affine',[A>0,b>0,(u+v/2+A*b/2)-(u+u+v)/2==0])
check('extra_shape',[A>0,b>0,(u+v/2+A*b/2+q/4)-(u+u+v+q)/2==0],sat)
# A clock inferred from phase count, and a spatial density from a raw count.
common=[a>0,b>0,p>0,q>0,x>0,y>0,p*x==q*y]
check('duration_rival',[*common,p!=q],sat)
check('frequency_fixed',[*common,p==q,x!=y])
check('length_rival',[*common,a!=b,a*x==b*y],sat)
check('speed_fixed_dilation',[*common,a==p,b==q,b==2*a],sat)
check('length_mass_fixed',[*common,a*x==b*y,x==y,b!=a])
