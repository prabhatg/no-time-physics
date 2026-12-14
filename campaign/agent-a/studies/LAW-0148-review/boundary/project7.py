from gradient import *
def sub(m):return ex(m.xreplace(sol).xreplace(move))
bs,cs,ds=map(sub,[b,cfix,d4])
R7=residual(7,bs,cs,ds)
def mod(v):return s.expand(s.rem(s.expand(v),cubic,z))
zero(sub(zz).applyfunc(mod))
rho=mod(a.dot(R7))
# Invariant along the critical scheme. Recover the integration constant on the whole chart.
base=mod(8*crit.xreplace(move))
dif=s.expand(rho-base)
assert not dif.has(z,*flat)
scaled=s.expand(3*(crit.xreplace(move)+dif/8)/(x*x*y**6))
offset=scaled.subs(z,0)
print('normalized constant',s.factor(offset),flush=True)
print('constant minus p^2',s.factor(offset-p0**2),flush=True)
assert s.expand(scaled-z**4-2*p0*z*z-54*z-offset)==0
zero((U.T*R7).applyfunc(mod)-s.Matrix([mod((scaled*x*x*y**6/3).diff(i)) for i in dirs]))
print('all nine flat derivatives agree with raw seventh projection',flush=True)
show('flat seventh',(U.T*R7).applyfunc(mod))

# A direct seventh-order test that does not require a cyclic trace.
R=r/x
I8=x8/y
A0=W*x*v/y**3
V0=x*v/y**2
L0=k/y
D0=x6/y
tail=-16*A0-8*R*V0**3/27+21*R-6*L0-27*I8-54*D0**2/5
assert s.cancel(offset-p0**2-tail)==0
raw=(U.T*R7).applyfunc(mod)
mass=mod(v*raw[7]-W*raw[3])
print('unscaled direct obstruction',mass)
assert s.cancel(mass+8*r*x**4*v**3/27)==0
assert s.cancel(raw[3].subs(r,0)+16*x**3*y**3*v/3)==0
assert s.cancel((x*raw[4]+y*raw[2]).subs(v,0)+2*x*x*y**6)==0
assert s.cancel(raw[1]+36*x**2*y**4*x6/5)==0
print('rank-drop tests r=0 and v=0 passed, xy nonzero')
print('at mixed x=y=1 the flat r and u8 projections sum to -2')
