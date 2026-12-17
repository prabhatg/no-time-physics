"""The conditional bound. Exact signs from Z3, real balls from python-flint."""
from flint import ctx,arb as A
import z3 as z
ctx.prec=160
def check(label,vars,claim,expect=z.unsat):
    sol=z.SolverFor("QF_NRA")
    sol.add(*vars,claim)
    value=sol.check()
    print(label,value)
    assert value==expect
    if value==z.sat:print(sol.model())
c,h,u,g,r,t,w,L,b,d,a,x,y=z.Reals('c h u g r t w L b d a x y')
# r=d/L. At boundary r=1/(g-1), outward flux cannot be positive.
check('dust quotient identity',[L>0,d==r*L],
      (c*L-(3*h+g*u)*d)*L+d*c*L != L*L*(c-(3*h+g*u-c)*r))
check('upper barrier',[g>1,u>0,c>=0,c<=u,h>=0,(g-1)*r==1],
      c-(3*h+g*u-c)*r>0)
check('lower barrier',[r==0,c>=0],c-(3*h+g*u-c)*r<0)
check('vacuum veto',[b>0,L*100>=b,d>=0],100*(L+d)<b)
check('upper cut',[b>0,L>=0,g>1,d>=0,(g-1)*d<=L,100*g*L<(g-1)*b],
      100*(L+d)>=b)
check('conditional g',[b>0,L>=0,1000000*L<=1348*b,1000*g>=1156],
      100*g*L>=(g-1)*b)
check('large g alone insufficient',[b==1,L*100>=b,L*50<b,d>=0,(g-1)*d<=L,g==100],
      100*(L+d)>=b,z.sat)
check('interference',[],(x+t)**2+(y+w)**2 != x*x+y*y+t*t+w*w+2*(x*t+y*w))
# Independent rounding box enclosing the tabulated central density.
rho=A("34.503425 +/- .000005")*170**4
b=rho*A('1e36')/(3*(A('2.435e27')*A('.00543157422'))**2)
print('b',b)
for us,xs in [('0.10','173'),('0.15','137.5')]:
    ua,xa=A(us),A(xs)
    q=ua**2*(1+A(-8).exp())/b
    L=q/(1+(ua*xa-8).exp())
    print('u x L/b necessary_x_min',us,xs,L,(8+(100*q-1).log())/ua)
    if us=='0.10':assert L>A('.01665')
    else:
        assert L<A('.001348')
        print('sufficient g above',1/(1-100*L))
        y=(8*A.pi()*ua*A('1.156')*A('.00543157422')/A('1e11')).sqrt()
        print('100 GeV massless-pair Yukawa threshold',y)
        assert y<A('4.87e-7')
