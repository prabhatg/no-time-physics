import z3 as z
def check(name,*args,ans=z.unsat):
    s=z.SolverFor('QF_NRA'); s.add(*args); r=s.check()
    print(name,r); assert r==ans
a,b,c,d,e,f,g,h,i,j,u,v,x,y=z.Reals('a b c d e f g h i j u v x y')
Q=z.Q
check('scalar invariant in diamond T2g',a==-a,b==-b,c==-c,a*a+b*b+c*c>0)
check('non-centrosymmetric longitudinal overlap',a>0,b>0,a*b!=0,ans=z.sat)
check('bulk exceeds basis estimate',d==Q(1,5),a==1,b==9,g==a*d-b*(1-d),g*g>(a+b)**2*d*d,ans=z.sat)
check('reversed cell',e==1-d,(a*d-b*e)**2!=(b*e-a*d)**2)
check('two relaxations',a>0,b>0,d==b/(a+b),a*d!=b*(1-d))
check('Schur positive',a>0,c>=0,b*b<=a*c,h*a==b*b,h>c)
check('pressure matched cancellation',u==2,v==1,u*a+v*b==1,u*c+v*d==1,a+b==0,c+d==2,ans=z.sat)
check('mean square drift bound',a>=0,b>=0,c>=0,a+b+c==1,4*(a*b+b*c+c*a)>Q(4,3))
check('dark direction',a>=0,b>=0,c>=0,a+b+c==1,a*b+b*c+c*a==0,a*b>0)
check('refit positive',1-a+Q(3,10)*a*a<Q(1,6))
check('edge budget',a>=0,b>=0,c>=0,d>=c,e>=c,d*a+e*b<=1,(a+b)*c>1)
check('log mass mismatch',a>0,b>0,c*(a+b)==a*b,z.Or(c>a,c>b))
check('constant scalar free rescaling',a>0,b>0,c>0,a*c*b!=b*c*a)
check('uncontrolled kinetic sign',a>200000000,b>=0,x>=200,a+b*(x*x-40000)<=0)
check('continuous crossing interval',a==400000000,x==200,2*a/3-x*x>197800000,ans=z.sat)
