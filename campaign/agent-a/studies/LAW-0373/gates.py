"""Exact real feasibility. Astronomical inputs are individual screens."""
import z3 as z
from collections import Counter
R=z.RealVal
a,L,p,d,t,u,v,x,y,k,r,b,m,n,q=z.Reals('a L pi d tensor u v x y k r b m n q')
cnt=Counter()
def check(name,expect,*tests):
    S=z.SolverFor('QF_NRA')
    S.set(timeout=12000)
    S.add(*tests)
    f=str(S.check())
    print(name,f)
    assert f==expect
    cnt[f]+=1
Y,N='sat','unsat'
pair=2*R('.510999')**2/1420000000**2
crab=R('2.5e-20')
base=[a>0,a<R('.5'),L>0,L<=1,p>=R('3.14159265358979'),p<=R('3.14159265358980'),
      t==0,t>=R('-3e-15'),t<=R('7e-16'),4*a<R('43e-6'),
      1-2*a>=R('.94'),1-2*a<=R('1.05'),
      d<R('5e-15'),d>R('-5e-15'),d>-pair,d<crab]
pulsar=[-4*a>=R('-35e-6'),-4*a<=R('33e-6')]
for c,limit,lo,hi in [(-5,pair,'8.83e-7','8.84e-7'),(7,crab,'2.32e-7','2.33e-7')]:
    joint=base+[48*p*d==c*a*L**2]
    check('exceeds exact product '+str(c),N,*joint,abs(c)*a*L**2>=48*p*limit)
    check('Planck small a',Y,*joint,*pulsar,L==1,a==R('1e-20'))
    for i in (5,7,9):
        case=joint+[a==R('1e-'+str(i))]
        f=10**((i-5)//2)
        check('conditional below '+str((c,i)),Y,*case,L==R(lo)*f)
        check('including pulsar',Y if i>5 else N,*case,*pulsar,L==R(lo)*f)
        check('above',N,*case,L>=R(hi)*f)
        check('Planck',N,*case,L==1)
    for size in (256,1024,2048):
        expected=Y if (size==2048 or (size==1024 and c<0)) else N
        check('locked leading proper '+str((c,size)),expected,*joint,*pulsar,L*size==1,a*p*size**4==3)
    check('linear independent matter cancellation',Y,*base,*pulsar,L==1,a==R('1e-7'),48*p*(d-b)==c*a*L**2,d==0)
check('strong-field transfer differs',Y,*base,a==R('1e-5'),L==R('1e-8'),v==-3*a,v>=R('-35e-6'),48*p*d==-5*a*L**2)
for size in (500000,600000,800000):
    # Exact rational K enclosure. Old model has no cosmological continuation here.
    ff=[k>R('.766271975'),k<R('.766271976'),p>R('3.14159'),p<R('3.1416'),6*p*size**3*d==-k,d>-pair,32*k<R('43e-6')*size]
    check('forward leading orbit and survival',Y if size>500000 else N,*ff)
    check('forward plus pulsar',Y if size>600000 else N,*ff,32*k<=R('35e-6')*size)
check('spin sign',N,u>0,u<1,v>0,v<=R('.25'),1+4*v+(16*u-12)*v*v<=0)
check('derivative same at fixed normalization',N,a>0,b==a,b==a*(1+k**2),k!=0)
check('derivative changes excess',Y,a>0,b==a*(1+k*k),b==2*a)
check('nongravitational twin',Y,a>0,b==0,b+k==a,k>0)
check('mimic with efficiency',Y,u>0,v>0,u!=v,x>0,x<1,y>0,y<1,x*u==y*v)
check('identical physical angle',N,r>0,b>0,2*r*b*x==2*r*b*y,x!=y)
check('same angular and missing records',Y,k>1,u>0,v>0,x==k*u,k*y==v,x*y==u*v,x!=u)
check('interior calibration',N,u>0,k*u==u,k!=1)
check('density rival',Y,r==R('1.01'),b>0,b*r**4==1,b!=1)
check('fixed density length',N,x>0,y>0,x**4==y**4,x!=y)
check('known latency',N,x>0,y==R('1.01')*x,x+d==y+d)
check('unknown latency',Y,x>0,y==R('1.01')*x,x+d==y+t,d>0,t>0)
check('phase hidden direction',Y,k>1,x==k*k,y==k,x==y*y)
check('closed two recoil',N,x!=y,m+x*n==0,m+y*n==0,z.Or(m!=0,n!=0))
check('two stores',Y,x!=y,m+x*n==a,m+y*n==b,n!=0,m!=0,a!=b)
check('naive R above BPS bound',N,a>0,a<R('.5'),r>=1,a*r**4<=1,p>3,8*p*(1-a/2)<=a*r**2)
for c in (-5,7):
    for aa,ok in [('5.705e-8',N),('3.56e-9',Y)]:
        check('half BPS '+str((c,aa)),ok,*base,*pulsar,a==R(aa),32*p*(1-a/2)*L**2==a,48*p*d==c*a*L**2)
print(sorted(cnt.items()))
