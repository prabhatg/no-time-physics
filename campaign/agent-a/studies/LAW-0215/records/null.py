import z3 as z
def check(name,*terms):
    s=z.SolverFor('QF_NRA')
    s.add(*terms)
    a=s.check()
    print(name,a)
    assert a==z.unsat
x,y,u,v,c=z.Reals('x y u v c')
t=(x+y)/2;r=(y-x)/2
T=(u+v)/2;R=(v-u)/2
check('angular cap identity',(T-t)**2-r*r-R*R+2*r*R*c!=(u-x)*(v-y)-2*r*R*(1-c))
check('predecessor requires monotone null coordinates',0<=x,x<=y,0<=u,u<=v,T>=t,-1<=c,c<=1,
      (T-t)**2>=r*r+R*R-2*r*R*c,z.Or(x>u,y>v))
p,q,a,b=z.Reals('p q a b')
check('single cross interval loss of uniqueness fixed by opposite cross',p>0,q>0,(1+a)**2-p*p==(1+b)**2-q*q,
      (1-a)**2-p*p==(1-b)**2-q*q,z.Or(a!=b,p!=q))
check('thinning challenge',z.Q(2,5)!=z.Q(125,128)*z.Q(4,5)**4)
