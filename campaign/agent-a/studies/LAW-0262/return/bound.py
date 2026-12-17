from flint import arb as R,ctx
import z3 as z
a,b,c,x,y,u,v,j,p,w,h,s,r = z.Reals('a b c x y u v j p w h s r')
def check(name,expected,*args):
    q=z.SolverFor('QF_NRA');q.add(*args)
    assert q.check()==expected
    print(name,expected)
check('nonzeroAngularMomentum',z.unsat,x==0,y==0,j==x*v-y*u,j!=0)
check('counterflow',z.sat,x==0,y==1,u==1,v==0,j==x*v-y*u,j!=0,s+j==0)
check('grazing',z.sat,x==0,y==0,u==1,v==0,j==x*v-y*u,j==0)
check('bothDirections',z.unsat,(x*x+y*y+u*u+v*v)**2<(2*(x*v-y*u))**2)
check('stableBand',z.unsat,x*x>=7.84,r>=0,x*x-8*r*(1-r*r)<=4.76)
check('arcProduct',z.unsat,a>0,b>0,c>b,x>=c,(x+a)*x*(c-b)**2>c*(c+a)*(x-b)**2)
ctx.prec=175
t=R(621)
H=(R('.938272')/(3*R('2.435e18'))*(1+R('1e-24'))).sqrt()
U=1+(1+R('1e-24')).sqrt()
B=8*U.sqrt()*(U-1)
A=16/(3*R(3).sqrt())
print('H U B A',H,U,B,A)
for low,high in [('2.8','2.86'),(R(8).sqrt(),R(8).sqrt()),('2.75','2.86')]:
    x=R(low)**2;y=R(high)**2
    tv=x*(x+B)/(x-A)**2
    dr=H*t*t*y/(x-A).sqrt()
    cap=tv*dr.exp()
    print('k0 k1 TVfactor driftExponent cap',low,high,tv,dr,cap)
    if x>7.8: assert cap<7
check('occupation',z.unsat,r>=1,r<=s,s>=1,r+1/r>s+1/s)
check('pair',z.unsat,r>0,s>0,r*s==1,a==(r+s-2)/4,b==(r-s)/4,b*b!=a*(a+1))
x=R('2.8')**2;y=R('2.86')**2
cap=x*(x+B)/(x-A)**2*(H*t*t*y/(x-A).sqrt()+3*H*t).exp()
n=(cap+1/cap-2)/4
wf=R(1555850)**2/(R('.938272')*R('2.435e18'))
energy=(y*y-x*x)*wf**2*n/(8*R.pi()**2)
print('canonicalGain nCap shellEnergy',cap,n,energy)
assert n<R('1.2') and energy<R('1e-13')
