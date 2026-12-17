import sympy as s
from flint import arb as A, ctx
import z3 as z
r=s.sqrt(2); I=s.I
t=s.Symbol('t',positive=True)
x,y,a=s.symbols('x y a',positive=True)
def eq(M):
 assert all(s.simplify(i)==0 for i in M),M
def conj(M):
 return M.conjugate().T
one=s.eye(4)
P=s.Matrix([[1,0,0,0],[0,1/r,1/r,0],[0,1/r,-1/r,0],[0,0,0,1]])
# Gauge Ward test at generic complex link weights
u,v,w,j=s.symbols('u v w j')
L=s.zeros(4)
L[1,0]=u; L[2,0]=v; L[3,1]=w;L[3,2]=j
H=one-t*L+t*t*L**2
G=H*L
eq(H*(one+t*L)-one)
for i in range(4):
 D=s.zeros(4);D[i,i]=1
 tmp=s.zeros(4)
 for m in (u,v,w,j):
    eq(H*L.diff(m)*H-G.diff(m))
    e=L.diff(m)
    tmp+=m*(D*e-e*D) # link Ward variation
 eq(H*tmp*H-(D*G-G*D))
print('four independent vertex identities and edge insertions verified')
for sign in [1,-1]:
 g=G.subs({u:1,v:1,w:1,j:sign})
 K=P*(I*(g-conj(g)))*P
 Y=K**2/(2*s.sqrt(1+t*t)) if sign==1 else r*one
 eq(Y*Y-K**2)
 W=(Y+K)/2
 print('SJ',sign,'source bright dark sink',*(s.simplify(i) for i in W.diagonal()))
 U=(a*one+I*g/a)/r
 V=(a*one-I*g/a)/r
 eq(P*(U*conj(U)-V*conj(V))*P-K)
 D=(U*conj(U)).subs({t:s.Rational(1,2),a:s.sqrt(3/s.sqrt(5))})
 print('fresh',sign,'source arm1 arm2 sink',*D.diagonal())
 # exact sharp construction as Gram factors of two independent charged boson pairs
 R=s.Matrix([[s.sqrt(x),0],[I/r/s.sqrt(x),0],[0,s.sqrt(y)],[0,0]])
 if sign==1:R[3,:]=-R[0,:]-r*t*R[1,:]
 else:R[3,1]=I/r/s.sqrt(y)
 W0=R*conj(R)
 eq(W0-W0.conjugate()-K)
 x0=(1+2*t*t)/(2*s.sqrt(1+t*t))
 y0=t*t/((1+2*t*t)*s.sqrt(1+t*t))
 S=(P*W0*P).subs({x:x0,y:y0}).applyfunc(s.simplify)
 eq((S-P*W*P).diagonal()[:3] if sign==1 else [S[3,3]-1/(2*y0)])
 print('sharp',sign,'source arm1 arm2 sink',*[s.simplify(k.subs(t,s.Rational(1,2))) for k in S.diagonal()])
print('sharp Gram and prefix calibration passed for generic positive t')
# In units of sqrt(5)
p,q,b,o=z.Reals('p q b o')
def check(name,expected,*constraints):
 solver=z.Solver();solver.add(*constraints)
 result=solver.check()
 print(name,result)
 assert result==expected
 if result==z.sat: print(*(str(a)+'='+str(solver.model()[a]) for a in [p,q,b,o]))
C=[2*p==3,q+b==2,o>=0,b>=0,2*p*q>=5,2*b*o>=5]
check('strictly below sharp sink',z.unsat,*C,2*o<15)
check('sharp attained',z.sat,*C,2*o==15)
check('full prefix with dark zero',z.unsat,b==0,2*b*o>=5)
# Passive route: orthogonal sum/difference receiver, one loss channel in each arm
c,d,h=z.Reals('c d h')
check('routing charge violation',z.unsat,c>=-1,c<=1,d>=0,d<=1,h==1-d*d,
      d*d*(1+c)/2+d*d*(1-c)/2+h!=1)
check('unseen charge loss common mode',z.unsat,h>=0,6*d*d+h==1,2*d==1)
ctx.prec=240
B=8*A(2).log()/3
rho=A('.2720096302','2e-10')
for n in [A('4.67328653325'),A('.2720096302')]:
 k=1/(2*A.pi()*(6*n).sqrt())
 t0=k*rho/B
 o=(1+2*t0**2)*(1+t0**2).sqrt()/(2*t0**2)
 a=k*A('.12628')
 N=int(float(1/a))
 assert N*a<1<(N+1)*a
 print('n link t_eff min_sink ratio_to_SJ max_equal_degree',*(z.str(12) for z in [n,k,t0,o,o*A(2).sqrt()]),N)
print('choice t=.5 minus discriminator', (3*A(5).sqrt()/2).str(12),(3*A(10).sqrt()/2).str(12))
for c in [A(2),4/(3*A(10).sqrt())]:
 val=(-64*(c-1-c.log())).exp()
 print('ratio, Chernoff upper',c.str(12),val.str(12))
 assert val<A('1e-5')
