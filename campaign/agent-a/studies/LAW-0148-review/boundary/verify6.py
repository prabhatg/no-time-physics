from gradient import *
print('order-six residual rows at direct test')
test={u:0 for u in (*X,*params)}
test.update({x:1,y:1,r:1,v:3})
sample=s.zeros(26,1)
for line in open('sample.log'):
 if line.startswith('trace'):
    _,i,j,q,t,l=line.split()
    assert i=='6' and t==l=='0'
    sample[int(j)]=s.Rational(q,12**6)
assert sample==r6.xreplace(test)
show('sample',sample)
zero(a.T*db*K)
print('radial insensitive to free kernel at fourth order')
zero(U.T*db*K)
print('all flat rows insensitive to fourth kernel')
print('first critical locus',s.factor(s.discriminant(cubic,z)))
A0=H-shift
J0=N-4*(v*flat[6]+x*flat[7]-x*v*flat[8]/y)/(3*y)
terms=s.Matrix([
 y*y*(A0**2+p0*x*x*y*y-3*x*x*(S+k*k)/2),
 x*x*y*y*(-273*B+222*J0+1614*y*x6)/550,
 3*x*x*y*y*(37*B-18*J0-116*y*x6)/275,
 2*y*y*A0*(S+k*k)+18*x*y**5])
rebuild=s.Matrix([sum(g*t.diff(p) for g,t in zip(terms,[S,B,J0,H])) for p in params])
zero(grad-rebuild)
print('four-row chain rule over 13 variables passed')
change=s.zeros(13,9)
change[4:,:]=s.eye(9)
change[2,6]=4*v/(3*y)
change[2,7]=4*x/(3*y)
change[2,8]=-4*x*v/(3*y*y)
zero(U-D*change)
zero(U.T*zz)
zero(U.T*db*K)
zero((D.T*zz).jacobian(params)-grad.jacobian(params))
zero(grad.jacobian(params)*change)
print('all nine tangent directions are null shifts of the second addition')
# Exhaustiveness of the second and third additions, at all xy != 0
assert s.factor(D[free,:].extract([1,2,12,10,0,3,5,6,7,8,9,11,14],list(range(13))).det()) in (s.Rational(1,2),-s.Rational(1,2))
for q in K.columnspace():
    zero(K.T*sum((q[i]*restrict(s.hessian(p[i],X)) for i in range(26) if q[i]),s.zeros(26))*K)
zero(K.T*db*D)
zero(U.T*J)
zero(D.T*J)
zero(K.T*zz-K.T*w)
print('rank 13 minor, quadratic kernel and image checks passed')
