"""Rounded rational projection. No likelihood multiplication."""
from z3 import RealVal as Q, Reals, SolverFor, sat, unsat
def test(name,expected,*items):
    s=SolverFor('QF_NRA')
    s.add(*items)
    result=s.check()
    print(name,result)
    assert result==expected
def box(f,y,s):
    return [Q(y)-2*Q(s)<=f,f<=Q(y)+2*Q(s)]
x,y,z,w,p,q,a,b,c,t,h,u=Reals('x y z w p q a b c t h u')
test('one mode',unsat,x==a*p,y==a*q,z==b*p,w==b*q,x*w!=y*z)
test('rank deficient zero pivot',sat,x==0,y==0,z==2,w==11,x*w==y*z)
test('pure calibration holdout',unsat,x!=0,x*w==y*z,x*t==y*z,w!=t)
test('screening',sat,a*b*p*q!=0,t==2,(a*p)*(b*q*t)!=(a*q)*(b*p))
test('thermal mimic',sat,p!=0,q!=0,a!=0,b!=0,t==4,(a*p+t*a*q)*b==(b*p+t*b*q)*a)
test('two aligned',unsat,x==(a+c)*p,y==(a+c)*q,z==(b+t)*p,w==(b+t)*q,x*w!=y*z)
test('two invisible at calibration',sat,x==1,y==1,z==1,w==-1,x*w!=y*z)
# Table 3, units 10^-13. Unknown systematic covariance, not a combined confidence set.
ew=box(x,'.3','1.8')+box(y,'-3.1','4.7')+box(z,'-.7','1.3')+box(w,'-5.2','4')
test('zero',sat,*ew,x==0,y==0,z==0,w==0)
test('rank one possible',sat,*ew,x==1,y==1,z==-1,w==-1)
test('rank two possible',sat,*ew,x==1,y==1,z==-1,w==1)
test('unstable pivot',sat,*ew,x==0,y==0,z==1,w==-10)
# D=d^2; unforced annual gradient, 10^-18/yr trend and g_Cs model as in 0374
D,S,field,dm,annual=Reals('D S field dm annual')
for mode in range(2):
    H=Q('44.8798950513') if mode else Q(0)
    def f(x):return Q(x)+H*(1-Q(x))
    be,ti,al,ta,pa,E,L=map(f,['.28116975495033','.28675752301669','.28524611034903','.28667192089274','.28888919448594','.28533517','.28'])
    T=[be-ti,be-al,ta-pa,-Q('66899')/90000*(1-H),Q('.003099')*(1-H),
        Q('.71205483')*(1-H),Q(0),Q(0)]
    U=[2*D*E,2*D*L,field,dm,S]
    M=[[v*s for s in U] for v in T]
    m=M[2][0]
    # M entries are first-order normalized responses. Keep denominator for MICROSCOPE.
    norm=1+D*E*(ta+pa)
    rules=[D>=0,x==M[0][0]*10**13,y==M[0][1]*10**13,z==M[1][0]*10**13,w==M[1][1]*10**13,
           *ew,m>=-Q('7.508e-15')*norm,m<=Q('4.508e-15')*norm,annual==M[3][1],
           M[6][2]==0,M[7][4]==0,field==0,dm==0]
    if mode:rules += [S==0]
    else:rules += box(M[3][4],-42,33)+box(M[3][4],-31,34)+box(M[4][4],'-1.2','1.8')
    tag=str(mode)
    test('long joint '+tag,sat,*rules,D==Q('1e-16'),S==0)
    test('example '+tag,[sat,unsat][mode],*rules,D==Q('1e-12'),S==0)
    test('above nominal '+tag,unsat,*rules,D>=Q(['2.436e-6','2.676e-8'][mode])**2)
    test('held out '+tag,unsat,*rules,D>0,x*w!=y*z)
    test('BeAl reversal '+tag,unsat,*rules,D>0,x*w==-y*z)
    test('static recoil-clock '+tag,unsat,*rules,M[3][0]*M[5][1]!=annual*M[5][0])
    if not mode:
        test('drift allowed',sat,*rules,D==Q('1e-12'),S==10)
        test('drift too high',unsat,*rules,S==150)
test('outside spectral cone',unsat,p>=0,q>=0,p+q==1,a>=0,b>=0,p*a+q*b<0)
test('tail',unsat,h>0,x>=0,y>=0,x*h<=y,x>y/h)
test('signed escape',sat,p+q==1,q<0,a>0,b>0,p*a+q*b<0)
test('mass dilation',unsat,p*q!=0,a*p==b,a*q==c,b*q!=c*p)
test('tilt channel',sat,p==Q(1)/3,a==1,b==0,a*p*(1-p)!=b*p*(1-p))
test('saturation',unsat,p==Q(1)/3,1-a*(1-p)>=0,a>Q('1.5'))
test('jacobi',unsat,h>=0,x>=0,c*c<=x*h,x<=y,c*c>y*h)
test('clock hidden',sat,p>0,q>0,t==2,p==q*t**4,p!=q)
test('ruler hidden',sat,p>0,q>0,t==3,p==q*t**4,p!=q)
test('reciprocal',unsat,((x-a)+(y-b)-((y-a)-t)-((x-b)-t))!=2*t)
test('positive excursion',unsat,a>=0,x*x+a*x< -a*a/4)
