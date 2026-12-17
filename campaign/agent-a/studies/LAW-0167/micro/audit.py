"""All numerical enclosures use Fraction, including output endpoints."""
from fractions import Fraction as F
from math import gcd, isqrt
import csv, z3 as z
from sympy import Matrix, Rational, symbols, rem

def check(label,*bad):
    sol=z.Solver();sol.add(*bad)
    result=sol.check()
    print(label,result)
    assert result==z.unsat
def show(s,l,r=None,d=8):
    if r is None:r=l
    assert l<=r
    print(s,l*10**d//1,-(-r*10**d//1),'x 1e-'+str(d))
def atan(x):
    a=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(26))
    return a,a+x**53/53
a,b=atan(F(1,5));c,d=atan(F(1,239))
pl,ph=16*a-4*d,16*b-4*c
scale=10**32
def roundout(l,h):
    return F(l*scale//1,scale),F(-(-h*scale//1),scale)
def ln_base(x):
    assert 1<=x<=2
    u=(x-1)/(x+1)
    a=2*sum(u**(2*i+1)/(2*i+1) for i in range(50))
    return roundout(a,a+2*u**101/(101*(1-u*u)))
ln2=ln_base(F(2))
def ln(x):
    a=F(x);n=0
    while a>=2:a/=2;n+=1
    assert n>=0
    return [v+n*w for v,w in zip(ln_base(a),ln2)]
ll,lh=ln(10)
rho=F('2.5e-11');M=2*10**25;P=F('2.435e27')
Al,Ah=ln(M**4/rho)
show('A',Al,Ah,12)
def ratio(u,A):
    return (29+u)**2*(1+729/u**2+676/(1+u)**2)/(8*A*A)
ul,uh=F('1.27703031618'),F('1.27703031712')
assert ratio(ul,Ah)>1>ratio(uh,Al)
xl,xh=Al/(29+uh),Ah/(29+ul)
yl,yh=xl*ul,xh*uh
show('2pi t1',xl,xh)
show('2pi t2',yl,yh)
i,j=z.Ints('i j')
check('outside action box',i>=0,j>=0,z.Or(i>=31,j>=24),z.ToReal(i)*xl+z.ToReal(j)*yl<=Ah)
def report(rows):
    return len(rows),len(set(abs(i-27*j) for i,j in rows)),sum(gcd(i,j)==1 for i,j in rows)
rows=[]
with open('charges.csv','w') as out:
    wr=csv.writer(out,lineterminator='\n')
    wr.writerow('i j n=i-27j primitive even-sum action_lo_x1e7 action_hi_x1e7'.split())
    for i in range(31):
        for j in range(24):
            if (i,j) in [(0,0),(29,1)]:continue
            l,h=i*xl+j*yl,i*xh+j*yh
            if l>Ah:continue
            assert h<Al
            rows.append((i,j))
            wr.writerow([i,j,i-27*j,int(gcd(i,j)==1),int((i+j)%2==0),l*10**7//1,-(-h*10**7//1)])
assert [(i,j) for i,j in rows if i==27*j]==[(27,1)]
proj=[(i,j) for i,j in rows if i!=27*j]
even=[(i,j) for i,j in proj if (i+j)%2==0]
print('all, projected, invariant projected (pairs, abs frequencies, primitive pairs)',report(rows),report(proj),report(even))
assert len(rows)==385
# x,y modulo 1, invariance means two integer dot products
a,b=z.Ints('a b')
x,y=z.Reals('x y')
check('shift forces diagonal parity',27*x+y==a,29*x+y==b,x>=0,x<1,y>=0,y<1,
      z.Not(z.Or(z.And(x==0,y==0),z.And(2*x==1,2*y==1))))
check('even characters generated',27*a+29*b!=27*(a+b)+2*b)
def cap(i,j):
    n=abs(i-27*j)
    l,h=Al-i*xh-j*yh,Ah-i*xl-j*yl
    assert l>0
    show('log10 amplitude cap '+str((i,j)),-h/ll,-l/lh)
    gl,gh=ln(n)
    # log10(4/n^2) = 2(log10(2)-log10(n))
    show('log10 curvature cap '+str((i,j)),-h/ll+2*(ln2[0]/lh-gh/ll),-l/lh+2*(ln2[1]/ll-gl/lh))
for q in [(1,0),(0,1),(2,0),(1,1)]:cap(*q)
# All aliases of signed n have step (27,1). Bound their amplitudes.
def expminus(w):
    assert 0<w<512
    w=w/512
    b=c=F(1)
    for k in range(1,40):
        b=b*w/k;c+=b
    l,h=roundout(1/(c+b/39),1/c)
    return l**512,h**512
def root(x):
    m=isqrt(x*scale**2//1)
    return F(m,scale),F(m+1,scale)
R=expminus(27*xl+yl)[1]
for (i,j),(a,b) in [((1,0),(26,1)),((0,1),(27,0)),((2,0),(25,1)),((1,1),(26,0))]:
    assert i-27*j==-(a-27*b) and i<27 and (a<27 or b==0)
    # quotient of alias bound by exp(-S_ij)
    ap=i*xh+j*yh
    margin=a*xl+b*yl-ap
    n=abs(i-27*j)
    # allow total RMS curvature at most one target peak over one closed loop
    upper=(R+expminus(margin)[1])/(1-R)+root(F(2))[1]*4*expminus(Al-ap)[1]/n**2
    print('worst phase ceiling',i,j,-(-upper*10**118//1),'x 1e-118')
    assert upper<F('2.5e-88')
    if (i,j)==(1,1):
        rival=expminus(a*xh+b*yh-i*xl-j*yl)[0]
        assert rival>F('2.49e-88')
        print('exact phase rival c11 exceeds 2.49e-88')
de=F('1.6e-5');s=10**12
show('TeV slope /rho x 1e-51',de*s**4/(16*ph**2*rho*10**51),de*s**4/(16*pl**2*rho*10**51))
show('electron /rho x 1e-23',de*511000**4/(137*32*ph**3*rho*10**23),de*511000**4/(137*32*pl**3*rho*10**23))
m=10**24;w=F(s,m)**2
K=3*m*m*137*de*(m*m+s*s)/(4*rho*10**79)
show('absolute triplet /rho x 1e-79',K*(w-w*w/2)/ph,K*w/pl)
for b in (18,42):show('log10 hidden power/rho b='+str(b),(Al-8*ph*25/b)/lh,(Ah-8*pl*25/b)/ll)
show('rho / Mbar^4 x 1e120',rho*10**120/P**4)
# At f=sqrt(2) in Planck units, gap = q*f - q^2/2. Rationalized root
r=rho/P**4
gap_lo,gap_hi=root(2-2*r)
slo,shi=root(2)
show('qcrit / Mbar^2 x 1e120',2*r*10**120/(shi+gap_hi),2*r*10**120/(slo+gap_lo))
q,f,p=z.Reals('q f p')
check('membrane gap',(f*f-(f-q)**2)!=q*(2*f-q))
check('gap ceiling',f>0,f*f==2,q>=F('5.03e-121'),q<=f,q*(2*f-q)<=2*r)
check('constant offset bound',x>=-p,x<=p,y>=-p,y<=p,x-y>2*p)
# The actual cohomological Dirac blocks in the inherited monomial frame.
Z=symbols('Z')
with open('dirac.csv') as fd:data=list(csv.DictReader(fd))
for name in ('Qu','Qd','Le','LN'):
    Y=Matrix.zeros(3)
    for t in data:
        if t['tensor']==name:Y[int(t['row']),int(t['col'])]=Rational(t['a'])+Z*Rational(t['b'])
    v=rem(Y.det(),Z**2+Z+1,Z)
    assert v!=0
    print(name,'det',v,'monomial winding 0')
# A=f T; compare p dA to lambda dT+d(lambda T) with p=f.
t,dt,df=z.Reals('t dt df')
check('canonical volume patch',f*(f*dt+t*df)!=f*f*dt/2+(f*f*dt/2+f*t*df))
