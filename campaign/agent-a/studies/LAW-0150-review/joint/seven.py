from solve6 import *
bs,cs,ds=map(lambda f:f.applyfunc(red),(b,cfix,d4))
rows=[i for i in range(26) if any(U[i,:])]
R7=fastres(7,bs,cs,ds,rows=rows)
raw=(U.T*R7).applyfunc(lambda f:mod(f.xreplace(cut)))
show('flat',raw)
print('separator',s.factor(v*raw[7]-W*raw[3]),flush=True)
chi,sigma=second[1],second[3]
nc=normal-second[4]*second[5]
u6,u8=X[6],X[8]
R,I,A,V,K0,D0=r/x,u8/y,W*x*v/y**3,x*v/y**2,k/y,u6/y
p0=23*A*R/18-(R-I)**2/4+K0**2/2
l=z*z+p0-chi/(2*y*y)
fx=x*x*y**6/3
pot=fx*(l*l+54*z-16*A-8*R*V**3/27+21*R-6*K0-27*I-54*D0**2/5)+sigma*G+6*x*y*y*u6*nc/5
assert s.expand(z*l+s.Rational(27,2)-cubic)==0
zero(raw-s.Matrix([mod(pot.diff(i)) for i in dirs]))
sep=s.expand(v*raw[7]-W*raw[3])
assert s.expand(sep+8*r*x**4*v**3/27-sigma*G)==0
for h in [jj,kk,normal,*second]:
 print('partial',h,'Mv MW',*(s.factor(raw[i].diff(h)) for i in (7,3)))
pt={u6:0,u8:0,W:0,r:6,k:3,x:1,v:3,y:1,z:-3,normal:0,**dict.fromkeys(second,0)}
assert not cubic.subs(pt)
assert list(raw.subs(pt))==[0,0,0,53,-s.Rational(14,3),7,-s.Rational(149,2),-16,-s.Rational(177,2)]
print('VERIFIED balanced',list(raw.subs(pt)),a.dot(R7).subs(cut).subs(pt),'after sigma=24',list(raw.subs({**pt,sigma:24})))
assert a.dot(R7).subs(cut).subs(pt)==-218
print('VERIFIED nine derivatives and separator')
# Lift the nine projected zeros to a bundle seven-jet by a block rank test.
assert s.factor(gr[:3,:].jacobian([S,B,N]).det())==27*x**6*y**6/275
assert s.expand(red(gr[3])-4*x*y**5*cubic/3)==0
zero(D.T*J)
zero(U.T*J)
zero(U.T*dbK)
assert K[free,:]==s.eye(15)
assert s.factor(D[free,:].extract([1,2,12,10,0,3,5,6,7,8,9,11,14],list(range(13))).det()) in (s.Rational(1,2),-s.Rational(1,2))
assert U[[0,6,8,11,12,14,16,18,24],:]==s.eye(9)
assert P[4,13]==P[13,4]==2*x*x*y
zero(ex(D.T*w6)-grad)
zero((w6-J*d4).applyfunc(red).applyfunc(mod))
print('VERIFIED 11 image, 2 fifth pivots, 3 transverse and simple-root pivot')
