"""Matched positive mixtures. 4 constraints, 5 weights."""
from flint import arb as A,arb_mat as Mat,ctx
ctx.prec=240
p=A.pi()
C=A('.44')
x=(A('1e9')/A('1.22089e19'))**2
r=x*10**12
# solve for weights directly at fixed scales with H=1 and fixed vacuum.
def out(tag,*x):print(tag,*['%.9g'%float(q) for q in x])
h=1/(2*p*C*56)*5/6
t=[x,r,h,2*h,3*h]
fx=[(-x/a).exp() for a in t]
fr=[(-r/a).exp() for a in t]
d=[45+3*u+8*v for u,v in zip(fx,fr)]
B=[[A(1)]*5,fx,[a*m for a,m in zip(t,d)],[a*a*m for a,m in zip(t,d)]]
target=[A(1),sum(fx)/5,1/(2*p*C),sum(B[3])/5]
sol=[]
for w in (A('.26'),A('.14')):
 M=Mat(B+[[0,1,0,0,0]])
 u=M.solve(Mat([[v] for v in target+[w]]))
 weights=[u[i,0] for i in range(5)]
 assert all(q>0 for q in weights)
 out('weights',*weights)
 color=sum(q*f for q,f in zip(weights,fr))
 out('f(x),f(r),G inverse ratio,vacuum',target[1],color,2*p*C*target[2],3*C*target[3]/2)
 sol.append(color)
out('color shift, K3 shift',sol[0]-sol[1],3*C*(sol[0]-sol[1]))
assert 3*C*(sol[0]-sol[1])<A('-.099')
out('single heat gravity, vacuum floor at U=MP',2*p*C*(45+3*(-x).exp()+8*(-r).exp()),3/(16*p*p*C*56))
out('signed census 1,4,12,15',*[j/(12*p) for j in (1,4,12,15)])
