from flint import arb as A,ctx
ctx.prec=180
m=A('9059.32');M=A('2.435e18');G=A('1555848.307')
rho=G**4/2;H=(rho/3).sqrt()/M
pi=A.pi()
vac=m**3/(32*pi*M*A('.938272'))
a=A('.59');r=A('.4')
v2=3*(A('.2581')-A('.2'))/r
P=m*(v2/(1-v2)).sqrt()
E=(m*m+P*P).sqrt()
def show(tag,*x):print(tag,*[A(v).str(9) for v in x])
show('m P E H Gamma0 Gamma/H',m,P,E,H,vac,vac/H)
lo=(E-P)/2;hi=(E+P)/2
def width(l,u):return max(A(0),min(hi,u)-max(lo,l))/P
for delta in ['.5','.25','.1']:
    low=(1-A(delta))*m/2
    high=(1+A(delta))*m/2
    f=a*rho*8*pi**2/(high**4-low**4)
    f1=width(low,high)
    f12=width(max(low,E-high),min(high,E-low))
    show('delta Fa single both',delta,f,f1,f12)
    for w in map(A,['.1','1']):
        decay=r*(1+2*f1*f)
        back=w*P**3/(2*pi**2)*E/rho*f*f*f12
        scale=vac*m/E
        show('width back/decay J/H J/m',w,back/decay,scale*(decay-back)/H,scale*(decay-back)/m)
Ta=(30*a*rho/pi**2).root(4)
Yg=A('1.202056903159594')*Ta**3/pi**2
Yp=a*rho/(m/2)
show('Ta n_hot n_shell ratio',Ta,Yg,Yp,Yg/Yp)
