from flint import arb as A, ctx
import sympy as sy
import z3 as z
ctx.prec = 180
M3=A('.045556987482','2.22e-13')
M4=A('.0361154272764','4.62e-14')
M5=A('.0300612219676','5.08e-14')
def out(name,*v):
    print(name,*[s.str(13) if isinstance(s,A) else s for s in v])
x,y,u=sy.symbols('x y u')
for n,goal in [(1,2880),(2,3225600)]:
    moment = sy.integrate((x*y*(1-x-y)/16)**n*u**(2*n),(u,-1,1),(y,0,1-x),(x,0,1))
    assert moment==sy.Rational(1,goal)
    print('area moment',2*n,moment)
T=A('1','.01')
r=A('0.01')
b=40
delta=(T*T*b*r/4)**2/2
delta=delta.upper()
g2=A(1).union(1+r*r)
mod=(T**4*b*b*g2/(2*2880)-T**8*b**4*g2*g2/(24*3225600)).lower()-delta
compressed=delta/3
# 8 pi times amplitude sizes
p3=M4*T*T/8
tail=(M5*T**4/192/(1-T*T/48)).upper()
norm=(M3-p3).lower().union((M3-p3+tail).upper())
response=(p3.lower()*mod-2*tail-M3*compressed)/norm.upper()
out('T, boost leakage cap, three-step lower modulation',T,delta,mod)
out('eight pi times open magnitude, three term, tail',norm,p3,tail)
out('absolute compressed cap, resolved floor, gap',compressed,response,response-compressed)
out('remaining gap with .001 error each',response-compressed-A('.002'))
out('diagonal color gap with .001 error each',(response-compressed)*2/3-A('.002'))
assert compressed < A('.0018') and response > A('.0140')
D,R,E,F=z.Reals('D R E F')
for name,scale in [('charge',1),('color',z.Q(2,3))]:
    s=z.Solver()
    s.add(D<=z.Q(18,10000),R>=z.Q(140,10000),E<=z.Q(1,1000),F>=-z.Q(1,1000),
          scale*R+F-(scale*D+E)<=z.Q(5,1000))
    ans=s.check()
    assert ans==z.unsat
    print(name,'outside gap',ans)
a,c,t=z.Reals('a c t')
s=z.Solver()
s.add(a*a-c*c==1,t>=-1,t<=1,z.Or(t*t+a*a*(1-t*t)<1,t*t+a*a*(1-t*t)>1+c*c))
assert s.check()==z.unsat
print('boost spatial range',s.check())
P,W,K=z.Reals('P W K')
s=z.Solver()
s.add(P==z.Q(1,50),K>=0,P==K*1600,W==K*0)
assert s.check()==z.sat
print('possible endpoint factor',s.model())
# Quadratic polarizability held-out field b=240.
high=2*(p3.upper()+tail)/norm.lower()
contrast=response-high/36
out('b=240 signed resolved cap, contrast floor',high,contrast)
out('contrast gap charge, color with .001 error per read',
    contrast-A('.002')*37/36,contrast*2/3-A('.002')*37/36)
assert high < A('.24') and contrast > A('.007')
B,L,H,r,s,k=z.Reals('B L H r s k')
v=z.Solver()
v.add(B==-r+k*40**2,L==-s+k*240**2,r>=0,s<=36*r,B-L/36>0)
assert v.check()==z.unsat
print('quadratic compressed contrast positive',v.check())
