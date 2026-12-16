import z3 as z
from sympy import symbols,simplify,expand
def prove(label,*conditions):
 s=z.SolverFor("QF_NRA");s.add(*conditions);assert s.check()==z.unsat;print(label,'unsat')
t,b,x,y,s,a,r,c,m,l,d,p,q,h,u,v,w=z.Reals('t b x y s a r c m l d p q h u v w')
prove('weights',t>=9,s>0,(t-4)*(9+s)<5*(t+s))
prove('ceiling',t>=9,s>0,t-4>=t+s)
prove('third reading',t>=9, (t-4)*(16-2)==(16-4)*(t-2),t!=16)
prove('passive slope',t>=9,x<y,y<9,(x-t)*(y-t)<=0)
prove('elastic flux',u*u+v*v>0,w>=0,v>=0,u*u+(v-w)**2>u*u+(v+w)**2)
prove('root sign',x<y,b>=a,q>p,b-p<=a-q)
prove('residue correction',x>0,y>0,(x+y)*m==1,x*m>=1)
prove('cross kinetic',a>=0,b>=0,c>0,2*a*b*c>a*a*c*c+b*b)
prove('split',l>=0,h>=0,c>=0,x>=0,y>=0,x*x<=c*l,y*y<=h,a>0,a*(x+y)**2>(a+1)*c*l+(a+a*a)*h)
prove('energy',c>=0,c<1,101*c<1,(1-c)*x<=1,100*x>101)
prove('Gaussian smearing',a>=0,a<=1,x>=0,y>=0,a*(x+y)>x+y)
prove('trial',x>0,a>0,b>0,x>2*b/a,x*b-a*x*x>=-b*x)
t,s,E,d,a,b,x,k,q,c,h,y=symbols('t s E d a b x k q c h y')
F=lambda E:b+d*(t-4)*(E-1)/(E-t)
for f in [F(1)-b,F(4)-(b-3*d),F(-s)-b-d*(1+s)*(t-4)/(t+s),
 F(E).diff(E)+d*(t-4)*(t-1)/(E-t)**2,
 (x+y)/(1+h*(x+y))-x/(1+h*x)-y/((1+h*x)*(1+h*(x+y))),
 (x+y)/(1+h*(x+y))-x/(1+h*x)-y+h*y*(2*x+y+h*x*(x+y))/((1+h*x)*(1+h*(x+y))),
 (1/q+x)/(1+h*q*x)-1/q-(1-h)*x/(1+h*q*x)]:
 assert simplify(f)==0
print('Exact functions verified')
