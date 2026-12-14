from family import *
r6=residual(6,b,c)
grad=ex(D.T*r6)
show('G',grad)
print('a.R6',s.factor(a.dot(r6)),flush=True)
assert grad.jacobian(params)==grad.jacobian(params).T
g=ex(K.T*r6)
adj=ex(-(K[:,13]*g[4]+K[:,4]*g[13])/(2*x*x*y))
cfix=ex(c+adj)
w=ex(r6+db*adj)
zero(J*cfix-Q)
zero(D.T*w-grad)
d4=ex(L*w)
zz=ex(w-J*d4)
assert not zz[free[4]] and not zz[free[13]]
zero(D.T*zz-grad)
tau=s.Symbol('tau')
E=s.expand(s.integrate(s.Matrix(params).dot(grad.subs({j:j*tau for j in params})),(tau,0,1)))
assert all(E.diff(u)==G for u,G in zip(params,grad))
print('potential up to constant',s.factor(E))
M=grad[:3,:].jacobian([S,B,N])
print('det M',s.factor(M.det()))
assert s.factor(M.det())==27*x**6*y**6/275
u0=ex(-M.inv()*grad[:3,:].subs({S:0,B:0,N:0}))
show('solved',u0)
sol=dict(zip([S,B,N],u0))
crit=s.expand(E.xreplace(sol))
print('eliminated',s.collect(crit,H))
show('remaining rows',ex(grad.xreplace(sol)))
assert s.expand(crit.diff(H)-grad[3].xreplace(sol))==0
shift=(7*X[12]*y-x*X[8])/2
Z=s.Symbol('Z')
depressed=s.collect(s.expand(crit.subs(H,Z+shift)),Z)
print('center',shift,'depressed',depressed)
print('centered derivative',s.factor(depressed.diff(Z)))
x0,x6,x8,W,r,k=X[0],X[6],X[8],X[11],X[12],X[14]
dirs=[x0,x6,x8,W,r,k,x,v,y]
U=a.jacobian(dirs)
zero(U.T*r6)
z=s.Symbol('z')
move={H:shift+x*y*z}
p0=23*W*r*v/(18*y**3)-(r/x-x8/y)**2/4+k*k/(2*y*y)
cubic=z**3+p0*z+s.Rational(27,2)
assert s.expand(crit.diff(H).xreplace(move)-4*x*y**5*cubic/3)==0
criticalB=ex(b.xreplace(sol))
phi4=x/(55*y)*(31*(h[2]-h[1])*y**2-32*(h[11]*x+h[9]*v)*y+24*h[12]*y**2+32*h[14]*x*v+239*x6*y**3)
assert s.factor(phi4.xreplace(sol))==6*x*y*y*x6/5
print('normal shape on sixth locus',s.factor(phi4.xreplace(sol)))
print('stationarity',cubic)
