from laurent import *
zero(fastres(5,b,s.zeros(26,1))-Q)
print('VERIFIED second polynomial implementation on fifth',flush=True)
r6=fastres(6,b,c,s.zeros(26,1))
grad=ex(D.T*r6)
show('sixth gradient',grad)
show('sixth flat',U.T*r6)
print('sixth radial',s.factor(a.dot(r6)),flush=True)
g6=ex(K.T*r6)
shift3=ex(-(s.eye(15)[:,13]*g6[4]+s.eye(15)[:,4]*g6[13])/(2*x*x*y))
cfix=ex(c+K*shift3)
w6=ex(r6+dbK*shift3)
d4=ex(L*w6)
zero(w6-fastres(6,b,cfix,s.zeros(26,1)))
G=r*x*x*v*y*y/9
gF=s.Matrix([G.diff(d) for d in dirs])
zero(U.T*r6-eta*gF)
assert s.expand(a.dot(r6)-6*eta*G)==0
print('VERIFIED sixth family projection equals eta times dG',G,flush=True)
cut={eta:0}
gr=ex(grad.xreplace(cut))
sol=s.solve(list(gr[:3,:]),[S,B,N],dict=True)[0]
show("sol6 S,B,N",s.Matrix([sol[t] for t in (S,B,N)]))
show('remaining',gr.xreplace(sol))
shift=(7*r*y-x*X[8])/2
z=s.Symbol('z')
def red(f):return s.expand(f.xreplace(cut).xreplace(sol).xreplace({H:shift+x*y*z}))
cubic=s.collect(red(grad[3])*3/(4*x*y**5),z).expand()
print('cubic',cubic,flush=True)
assert cubic.coeff(z,3)==1
def mod(f):return s.expand(s.rem(s.expand(f),cubic,z))
zero((w6-J*d4).applyfunc(red).applyfunc(mod))
print('VERIFIED sixth locus',flush=True)
