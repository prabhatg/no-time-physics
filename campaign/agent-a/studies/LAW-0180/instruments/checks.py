import z3 as z
x,y,w,p,c,d,a,b,u,v,n,m,k=z.Reals('x y w p c d a b u v n m k')
sums=[]
def check(name,expected,*assumptions):
    s=z.SolverFor('QF_NRA')
    s.add(*assumptions)
    status=s.check(); assert status==expected
    print(name,status)
    sums.append(status)
check('pair-sum',z.unsat,3*(x*y+y*w+w*x)>(x+y+w)**2)
check('resolvent',z.unsat,x>=0,4*x<=3,(1+4*x)*(1-x)<1)
check('electric-work',z.unsat,n*512<=1,6*p<=5,2*w==3-2*n-2*p,8*w<=5)
check('frequency cap',z.unsat,0<=x,x<=4,0<=y,y<=1,y*x*x>16)
check('variance',z.unsat,x>=0,x<=4,y>=0,y*x*x>4*y*x)
check('neutral fourth',z.unsat,2*k==45+3*6,2*k!=63)
t=z.RealVal(1)/40
c3=z.RealVal(3)/2*(2+w)
c4=z.RealVal(45)/2+z.RealVal(3)/2*(6+8*w+w*w)
gap=(c3-3)*t**3/6-(c4+z.RealVal(63)/2)*t**4/24
check('imaginary separation',z.unsat,8*w>=5,2*w<=3,gap<=z.RealVal(1)/10**6)
check('same second distinct third',z.sat,x==1,y==0,2*u==3,2*v==3,2*a==3*(2+x),2*b==3*(2+y),u==v,a!=b)
check('node orbital',z.unsat,x+y==0,u==0,v==0,z.Or(u+x+y!=0,x+y+v!=0))
check('same calibration shear',z.sat,2*x==1,1-x*x>0,p==169+24*x,w==169-24*x,p==181,w==157)
check('two mark inversion',z.unsat,x>0,a>0,16*x*y==a*(16-x),16*w==a,p*(w+y)==16*w,p!=x)
check('period pair',z.sat,a==1,b==2,b-a==1,b!=a)
print(z.get_version_string(),sums.count(z.unsat),'unsat',sums.count(z.sat),'sat')
