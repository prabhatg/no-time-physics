"""Existence and exclusion, exact real arithmetic. Scales normalized by the Planck mass."""
import z3 as z
from collections import Counter
R=z.RealVal
a,L,p,d,t,n,h,c,x=z.Reals('a L pi delta tensor nuclear boost counter x')
cnt=Counter()
def check(name,want,*tests):
    s=z.SolverFor('QF_NRA')
    s.add(*tests)
    r=str(s.check())
    print(name,r)
    assert want==r
    cnt[r]+=1
Y,N='sat','unsat'
def within(q,u):return z.And(-R(u)<q,q<R(u))
base=[p>=R('3.14159'),p<=R('3.14160'),a>0,a<R('.25'),L>=0,L<=1,
      h==R('.0012'), t>=R('-3e-15'),t<=R('7e-16'),
      4*a<=R('43e-6'),1-2*a>=R('.94'),1-2*a<=R('1.05'),
      within(d,'5e-15'),d<R('2.5e-20'),within(d*h*h,'1e-21')]
extra=[2*d*1420000000**2 > -4*R('.510999')**2] # photon survival, MeV
nuc=[within(n*h*h,'1e-29')]
fixed=[a==R('1e-5'),t==0,c==0]
M=48*p*(d-c)==-5*a*L**2
F=48*p*(d-c)==7*a*L**2
for key,eq in [('metric',M),('linear',F)]:
    for i in (4,6,8,9):
        b=base+fixed+[eq,L==R('1e-'+str(i))]
        check(key+str(i)+' registered',Y if i>=6 and (eq is M or i>=8) else N,*b)
        check(key+str(i)+' survival',Y if i>=8 else N,*b,*extra)
        check(key+str(i)+' half transfer',Y if i>=9 else N,*b,*extra,*nuc,2*n==d)
    check(key+' all zero',Y,*base,*fixed,eq,L==0,*extra,*nuc,n==0)
    check(key+' free match',Y,*base,a==R('1e-5'),t==0,eq,L==R('1e-4'),d==0,*extra,*nuc,n==d)
    check(key+' independent nuclear',Y,*base,*fixed,eq,L==R('1e-8'),*extra,*nuc,n==0)
    check(key+' joint high width',N,*base,eq,t==0,c==0,a>=R('1e-5'),L>=R('1e-8'),*extra,*nuc,2*n==d)
check('old timing PPN',N,within(8*(R('-.0007475673064'))-4*R('.2230730985e-6'),'43e-6'))
check('k16',N,*base,a==R('1.51237357062e-5'))
check('k20',Y,*base,M,a==R('9.19128033389e-7'),t==0,c==0,L==R('1e-8'),*extra,*nuc,n==d)
check('boost',N,25*t-16*d==9*t,t!=d)
check('split',N,x>0,x<1,4*x*(1+x)**2<=16*x*x)
check('two scales',N,a>0,c+a*x==0,c+a*(x+1)==0)
check('finite match',Y,a>0,c+a*x==0,c+a*(x+1)!=0)
check('common shift',Y,d==0,n==0,t==0,c!=0)
check('GW failure',N,*base,t==R('1e-15'))
check('recoil',N,x!=0,t!=d,x*a+t*c==0,x*a+d*c==0,z.Or(a!=0,c!=0))
check('two stores',Y,x!=0,t!=d,x*a+t*c==n,x*a+d*c==h,n!=h,a!=0,c!=0)
check('two clocks',N,t!=d,t*x+(1-t)*a==0,d*x+(1-d)*a==0,x!=0)
print(sorted(cnt.items()))
