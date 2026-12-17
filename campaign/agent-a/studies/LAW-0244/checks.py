from z3 import *
def test(label,cons,answer=unsat):
    s=SolverFor('QF_NRA')
    s.set(timeout=10000)
    s.add(*cons)
    result=s.check()
    print(label,result)
    assert result==answer
r,x,y,z,b,h,q,l,u,v,a,d,t=Reals("r x y z b h q l u v a d t")
test('one percent incoming energy, amplitude .02',[x*x+y*y<=.01,(x+.02)**2+y*y>=1])
test('coherent state restores 20 meV linear surrogate',[x==.98,y==0,(x+.02)**2+y*y==1],sat)
test('calibrated free state can cancel',[x*x+y*y==1,(x+1)**2+y*y==0],sat)
test('at fixed abundance mass shift hidden by free amplitude',[x!=0,5*x+2*y==0],sat)
test('both temporal and static spectra swapped',[a==1,b==.25,u==b,v==a,a!=u,a+b==u+v,a*b==u*v],sat)
test('positive residues capped speed',[a>0,b>0,u<=1,v<=1,a*u+b*v==a+b,Or(u<1,v<1)])
test('cosmological constant separate',[r>0,x>0,y>0,x!=y,x*r+2*x*(2*z-r)==0,y*r+2*y*(2*z-r)==0],sat)
test('target area ratio',[x>=0,x<.00001,y>=0,y<.00001,.01*(1+x)**2>.010001*(1-y)**2])
# Divide the positive constraint by r, take h=t sqrt(r) and V/sqrt(r)=z.
for t0,sign in [(.99,-1),(1.01,1)]:
    test('constraint '+str(t0),[y*y<=.001**2,z*z<=.001**2,u*u<=.006**2,
        t==t0,sign*((1+y)*t*t+t*z-1-u*u/4)<=0])
# Residual coefficient bounds scaled by r^3. Limits for the cubic model.
test('cubic residual',[x>=0,x<=150, y>=0,y<=1,z>=0,z<=2.01,
    u>=0,u<=2,v>=0,v<=.6,a>=0,a<=.131,b>=0,b<=17,
    x+y*z+(u*v+a*b)/2>160])
# Compare E' + 3hE to the claimed norm derivative coefficients.
# |3h' wz| <= (4.5 r + .75 L)L², |2z+3hw| <= 2.02 L
test('quadratic envelope',[0<=h,h<=.0052,0<=l,0<=r,
    (4.5*r+.75*l)+2.02*(3*r+11*r*h) > 2*.99*.99*(10*r+l)])
test('short transfer bound',[x>=0,x<=1.1,z>=0,z<=.005,y>=1,y<=1.04,(x+z)*y>1.15])
