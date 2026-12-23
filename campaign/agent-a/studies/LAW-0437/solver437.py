from z3 import *
def check(name,expr,want=unsat):
    s=Solver()
    s.add(expr)
    v=s.check()
    print(name,v)
    assert v==want
r,f,P,h,S,U,C,F,x,y,g,z=Reals("r f P h S U C F x y g z")
def law(r,f):return And(r>0,2*f*r==r*r+1)
check('trit-positivity',And(x>=-1,x<=1,Or(z==1,z==-1,z==0),1+x*z<0))
check('noise-min',And(law(r,f),f<1))
check('dual-gain',And(law(r,f),r*x==1,Not(law(x,f))))
check('same-matter-different-records',And(law(r,f),law(x,f),r>x),sat)
check('weak-product',And(S>0,8*S*g==U,U*C>=F*F,8*g*S*C<F*F))
check('orthogonal-not-saturated',And(S==1,U==1,C==1,F==0,8*S*g==U,8*g*S*C>F*F),sat)
check('heat-floor',And(law(r,f),P>=93,h>=Q(9,10),P*f*h*Q(999,1000)<=80))
check('filtered-rival',And(P==94,h==Q(9,10),x==Q(1,10),P*h*x<10),sat)
check('cut',Xor(x>720,x/16>45))
check('case-high',And(x>=80,(x-45)*4<3*40))
check('PPT-attack',And(f>=1,f<=Q(101,100),f*f-(f*f+1)*Q(81,100)>=0))
check('Ge-monotonic',And(x>=60000,y>=0,x+y<=576))
I,V,v=Reals('I V v')
check('any-unbiased-positive-channel',And(I>0,V>0,v>0,h>0,I*V>=1,
       I*h*h+4*v*v*V<4*v*h))
check('noiseless-if-direct-phase-supplied',And(I==0,V==0,v==1,h==1,
       I*h*h+4*v*v*V<4*v*h),sat)
