from flint import arb as A,ctx
ctx.prec=170
pi=A.pi()
def say(tag,*v):
    print(tag,*(x.str(10) for x in v))
g=A('86.25')
m=A(1100)
N=A('9059.320649')
y=A('.02549897756')
s=((N-m)**2+2*y*y*246**2).sqrt()
l=(N+m-s)/2
d=(1+(N-m)/s)/2
def eq(x):
    return 45*10*x*x*A(x).bessel_k(2)/(4*pi**4*g)
h1=pi*(g*(1+A('.0394'))/90).sqrt()*l*l/A('2.435e18')
sig=2*pi*pi*g*l**3/(45*h1)
X=2*pi*pi*g*l**3/(45*pi*(g/90).sqrt()*l*l/A('2.435e18'))
A0=(3*A('.65')**4+2*A('.65')**2*A('.36')**2+A('.36')**4)/(256*pi*m**2)
c=A0/4+A('.65')**2*A('.36')**2/(256*pi*m*m)
say('m d eq29 eq46',l,d,eq(29),eq(46))
heavy=(8**2)*(-A(29)*7).exp()
assert m<1101 and (N+m+s)/(2*l)>8
assert  heavy<A('.001')
# w_max for a charged state is at most .25 because both neutrals lighter.
amin=A0*d*d*((1-A('.001'))**2-A(1)/8)
say('A0 amin ks sig_min sig_max',A0,amin,c,sig,X)
assert amin>A('5.e-10') and c>A('2.2e-10') and c<A('2.3e-10')
# All nonzero matrix entries bounded by 4e-9. qcd coefficient <.03.
W=A('.65')**2;B=A('.36')**2
q=A(1)/((A('8.47')+7*(m/A('91.19')).log()/(2*pi))*pi)
b=((A('6.25')+A('4.5')*q)*W**2+(A('10.25')+A('5.5')*q)*B**2)/(128*pi*m*m)
ap=4*W*B/(256*pi*m*m);bp=2*(A('6.25')+A('4.5')*q)*W**2/(128*pi*m*m)
assert b>A0 and (ap+bp)/2>A0 and (ap+bp)/2<A('4e-9') and A0+b<A('4e-9')
Z=A('2e-11')
h=A('5e-10')*A('2.2e-10')/A('7.2e-10')
eff=h-(A('4e-9')+c)*(eq(29)/Z)**2
upper=1/(sig*eff*(A(1)/29-A(1)/46))
say('harmonic effective comparison_at_46',h,eff,upper)
assert upper<Z
conv=(3*W**2+B**2)/(1024*pi*m*m)
# scalar at 46-50. Take K1/K2 >= 1/(1+2/x).
dec=l*d*A('1e-14')/(16*pi)*46**2/h1/(1+A(2)/46)
prod=X/46*(conv*4/(pi.sqrt()*A(46)**A('1.5'))*Z**2+c*eq(46)**2)
rem=Z*(-dec*(A(50)/46).log()).exp()+prod/dec+eq(46)
om=rem*A('2.742e8')*l
say('dec_min prod_max Y50 envelopeOmega',dec,prod,rem,om)
assert om<A('.001')
# Maxwell-averaged first-Born wavefunction and common screening mass
a1=(3*W+B)/(16*pi)
a3=(W-B)/(16*pi)
f1=6*W**2+(43+22*q)*B**2
f3=(75+54*q)*W**2+12*W*B
c1=3*W**2+B**2
c3=6*W*B
def screened(screen,temp):
    T=l/27
    J=m*m/(m*m+temp*(3*W+B)*T*T/16)
    mu=((screen*A('.65')*123)**2+11*W*T*T/6).sqrt()
    z=mu*A(27).sqrt()/(2*m)
    L=(pi*27).sqrt()*(z*z).exp()*z.erfc()
    S=1+a1*L
    R=1-a3*L
    ff=J*(S*f1+R*f3)/(f1+f3)
    cc=J*(S*c1+R*c3)/(c1+c3)
    say('x27 mu L S1 S3 J f c k',mu,L,S,R,J,ff,cc,J**A('1.75'))
    assert R>A('.9') and S<A('1.3')
    assert ff>A('.98') and ff<1 and cc>1 and cc<A('1.2')
for screen in [A('.5'),A(1),A(2)]:screened(screen,1)
Lmax=2*m/(A('.5')*A('.65')*123)
Jmin=1/(1+2*(3*W+B)/(16*29**2))
L46=(pi*46).sqrt()
assert 1-a3*Lmax>A('.67') and 1+a1*Lmax<A('2.55')
assert amin*Jmin*(1-a3*L46)>A('5e-10')
assert a1*c1>a3*c3 and c*Jmin>A('2.2e-10')
assert (1+a1*L46)<A('1.5')
eff2=h-(A('6e-9')+A('6e-10'))*(eq(29)/Z)**2
upper2=1/(sig*eff2*(A(1)/29-A(1)/46))
assert eff2>0 and upper2<Z and c*A('2.55')<A('6e-10')
prod2=X/46*(conv*4/(pi.sqrt()*A(46)**A('1.5'))*Z**2+A('6e-10')*eq(46)**2)
om2=(Z*(-dec*(A(50)/46).log()).exp()+prod2/dec+eq(46))*A('2.742e8')*l
say('Lmax Jmin_29 Rmin Smax upper2 Omega50+',Lmax,Jmin,1-a3*Lmax,1+a1*Lmax,upper2,om2)
assert om2<A('.000312')
# Scaled sign checks at equilibrium boundaries, including equal yields.
for F0,S0 in [(1,1),(1,2),(5,2)]:
    for aa,bb in [(1,1),(1,3),(3,1),(2,4)]:
        u,v=F0*aa,S0*bb
        flux=u*u*S0*S0-F0*F0*v*v
        du=(F0**2-u**2)-flux
        dv=(S0**2-v**2)+flux+(S0-v)
        assert du+dv<=0 and (aa>1 or du>=0) and (bb>1 or dv>=0)
        if aa==bb==1:assert du==dv==0
# Fermion comparison, nominal and screened. A common leading
# doublet norm with the unit probabilities put back for the upper.
U=(A0+b)/2
V=(ap+bp)/2
fmax=(U+V)/2
assert V>U and a1*f1<a3*f3
def k(x):
    return conv*4/(pi.sqrt()*A(x)**A('1.5'))
z25=((A('1100.344')*25/l)**2+2*(3*W+B)/16).sqrt()
eq25=45*8*z25**2*z25.bessel_k(2)/(4*pi**4*g)
Fmin=1/(1/eq25+X*(fmax+k(25))/25)
Z31=1/(sig*eff2*(A(1)/29-A(1)/31))
assert Z31>Z
d31=l*d*A('1e-14')/(16*pi)*31**2/h1/(1+A(2)/31)
p31=X/31*(k(31)*Z31**2+A('6e-10')*eq(31)**2)
S35=Z31*(-d31*(A(35)/31).log()).exp()+p31/d31+eq(31)
say('eq25 Fmin Z31 S35',eq25,Fmin,Z31,S35)
# Lower f on finite bins, discard last interval except conversion.
K=A(0)
points=[35,40,50,60,80,100,150,200,300,450,700,1000,1500,2500,4000,7000,10000]
for left,right in zip(points,points[1:]):
    y0=(-A(right)*A('.347')/l).exp()
    v0=y0/(1+y0)
    dn=1-(-A(right)*A('.003')/l).exp()
    base=U+2*(V-U)*v0*(1-v0)-(b-A0)/2*dn**2
    L=min(Lmax,(pi*right).sqrt())
    low=base*(A('.999')*d)**2*Jmin*(1+(a1*f1-a3*f3)*L/(f1+f3))
    assert low>0
    K+=low*(A(1)/left-A(1)/right)
loss=(fmax*(eq(35)/Fmin)**2+25*k(35)*(S35/Fmin)**2)/35
assert K>loss
Omin=Fmin*l*A('2.742e8')
Omax=l*A('2.742e8')/(sig*(K-loss))
say('K loss F_Omega_bracket',K,loss,Omin,Omax)
assert Omin>A('.1087') and Omax<A('.1674')
assert m + A('.344')-l < A('.347') and m-l < A('.003')
assert (N+m+s)/2 > 8*(l*l+2*(3*W+B)/16*(l/29)**2).sqrt()
extra=(A('.03541726')+A('.0072289521'))*A('128.49227')/(A('.95735379')*g)*(g/A('127.52345'))**(A(4)/3)
assert 0<extra<A('.0394')
