from z3 import *
import sympy as S
def certify(name,*cs,expect=unsat):
 s=SolverFor('QF_NRA');s.add(*cs);a=s.check();assert a==expect;print(name,a)
x,y,f,d,m,r,b,p,g,h,c,q,u,v,a,t=Reals('x y f d m r b p g h c q u v a t')
certify('trial Cauchy',x>0,d>=0,2*f*f*x<=d*x*x+f*f*x,d*x<f*f)
certify('retention violates positivity',r>0,b*b*r>1,r*(b*b+y*y)<=1)
certify('imaginary transform',b==1+c*p*x,d==c*p*y,y*b-x*d!=y)
certify('weighted bound',x>0,y>0,x+y<1,f*f<=x*f*f+y*g*g,g*g<=x*f*f+y*g*g,x*f*f+y*g*g>0)
certify('unshared probe control',x>0,x<1,f==0,g==1,h==x*g*g,h>0,f*f>h,expect=unsat)
certify('unshared probe escapes, inducing probe fails',x>0,x<1,f>0,g==1,h==x*g*g,h>0,f*f<=h,g*g>h,expect=sat)
certify('constant correction',r>0,m>0,b>0,r+m+b<=1,1-r<m+b)
certify('spectral pair',q>0,t>0,a>0,c>0,a<t,q*t*(q+a)<=q*a*(q+t))
certify('matrix mixing',a>0,b>0,a*b>c*c,(b*f*f-2*c*f*g+a*g*g)*a<(a*b-c*c)*f*f)
certify('residue',c>0,p>0,h>0,1+c*p*x==0,Or(-x/h<=0,-x/h!=1/(c*p*h)))
certify('uniform charge removal',p>0,b>0,x>0,r>=0,r<=1,r*(b*b+x*x)>1,r<=1/(b*b+x*x))
Q,T,C,D,G,H,U,V=S.symbols('Q T C D G H U V',positive=True)
X=G/(Q+T)+H/(Q+U)
tau=G+H
F=1-Q*X/tau
Y=S.cancel(X/F)
inf=tau**2/(G*T+H*U)
pole=tau*T*U/(G*T+H*U)
res=S.factor(S.cancel((Y-inf)*(Q+pole)))
assert S.cancel(res-G*H*tau*(T-U)**2/(G*T+H*U)**2)==0
print('two-line kernel',res)
assert S.cancel((1-Q*X/tau)**2/(Q*X)+(1-Q*X/tau)/tau-1/(Q*X)+1/tau)==0
# universal vertex dressing at both legs cancels the induced propagator change
assert S.cancel(V**2/(Q*V**2*X)-1/(Q*X))==0
print('vertex cancellation exact')
