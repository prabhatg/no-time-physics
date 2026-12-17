"""Volume normalization, information cost and scalar response."""
import z3 as z
import sympy as sy
import math
def check(label,*cs,expect=z.unsat):
    s=z.SolverFor("QF_NRA")
    s.add(*cs)
    assert (result:=s.check())==expect
    print(label,result)
y,k,m,a,c,h,b,x,w,n,e,j=z.Reals('y k m a c h b x w n e j')
root=3*(y+c-a)*(k+m+y)==a*k
conditions=[y>0,k>0,m>0,c>=0,a>0,root]
check('faster than unscreened maximum',*conditions,3*y>=4*a)
check('growing above static threshold',*conditions,3*(c-a)*(k+m)>=a*k)
check('Jeans control',*conditions,c==0,expect=z.sat)
check('healthy center on low ramp',x>0,a>0,b>0,h>=0,3*h<=1,1-3*h==-h*b*b-2*a*x)
check('cold plateau angular energy',h==1,x>0,4*w==(1-3*z.Q(1,5))*h*x,w<=0)
check('vacuum monitor heating',m>0,b>0,n>0,8*k==3*b*m,3*b*w==2*n*k,4*w!=n*m)
check('efficiency ambiguity',n>0,e>0,n*e==1,n!=1,e<=1,expect=z.sat)
check('same total different spatial information',a>0,b>0,x>0,y>0,a*a+b*b==x*x+y*y,a*x+b*y<a*a+b*b,expect=z.sat)
check('zero heat with nonzero canonical slope',w!=0,e>0,w*w*e<=0)
# Adjoint Lindblad generator on kinetic energy, exact differential operators
s=sy.Symbol('s',real=True)
L=sy.Function('L')(s)
psi=sy.Function('psi')(s)
def H(t):return -sy.diff(t,s,2)/2
assert (L*H(L*psi)-(L**2*H(psi)+H(L**2*psi))/2-sy.diff(L,s)**2*psi/2).expand()==0
print('Lindblad kinetic energy identity exact')
for d in [0,.01,.1,.6]:
    # two cells, swapped means of 100*(1±d)
    print('contrast, total and local visibility',d,1,format(math.exp(-100*(math.sqrt(1+d)-math.sqrt(1-d))**2),'.9g'))
M=2.435e27
age=4.35e17/6.582119569e-16
budget=9.7125e-12
for m in [.0063,.0134,.020]:
    K=3*M*M*m*m/8
    print('m K^1/4 K/me^4 count at 1/m',*(format(v,'.9g') for v in (m,K**.25,K/510998.95**4,math.pi*K/(24*m**4))))
    for Q in [m,10*m,1]:
        heat=m*m*Q**3/(48*math.pi**2)
        print('Q dE/dVdt t_budget_seconds rate_ceiling',*(format(v,'.9g') for v in (Q,heat,6.582119569e-16*budget/heat,budget/heat/age)))
# Exterior Yukawa form factor times exp(-x) and relative force on surface
for x in [.01,1,20,7.05124e13]:
    phi=(x-1+(x+1)*math.exp(-2*x))/(2*x**3)
    print('mR, potential and force ratio',x,format(phi,'.8g'),format((1+x)*phi,'.8g'))
