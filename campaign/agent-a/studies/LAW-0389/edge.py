"""Arb strip trapezoid, static and frequency discriminators. See measurements.md."""
from flint import arb as R,ctx
ctx.prec=200
pi=R.pi()
def G(z):
    return ((z+R(5)/4)**2-1).sqrt()/(R('1.5')*z)+(-z+R(3)/4)/(R('1.5')*z)
r=3*(G(R(1))-1)
A=r/(4*(2*r-1));B=A-R(5)/4
u,v=[(A+j*(A*A-4*B).sqrt())/2 for j in (-1,1)]
w=(v-1)/(v-u)
def rival(f):return (w*f(u.sqrt())+(1-w)*f(v.sqrt()))/3
assert (1+rival(lambda m:1/(1+m*m))).overlaps(G(R(1)))
def show(label,*a):print(label,*[x.str(12) for x in a])
show('u v w G2 difference',u,v,w,R(1)/2+rival(lambda m:1/(2+m*m))-G(R(2)))
mesh={}
def integrate(fun,n=512,T=0):
    if n not in mesh:
        pts=[]
        for i in range(n):
            x=2*pi*i/n
            s=R(5)/4-x.cos()
            pts.append((s.sqrt(),R(2)*x.sin()**2/(3*s*n)))
        mesh[n]=pts
    pad=2*R(200)*(R('.22')*T).exp()/((R(n)/5).exp()-1)
    return sum(weight*fun(m) for m,weight in mesh[n])+R(0,pad.upper())
assert (R(1)/5).cosh()<R('1.021') and (R(1)/5).sinh()<R('.202')
for n in (256,512):
    b=3*integrate(lambda m:m,n)
    show('mean m '+str(n),b)
    assert integrate(lambda m:1,n).contains(R(1)/3)
    assert integrate(lambda m:m*m,n).contains(R(1)/3)
    assert b>R('.96768') and b<R('.96769')
c=R(4)/3*(2/pi).sqrt()
show('tail coefficient',c)
for R0 in [1,3,6,8,10,12,15,20,30,40]:
    x=R(R0)
    f=lambda m:(-m*x).exp()
    g=lambda m:(1+m*x)*f(m)
    val,force=integrate(f),integrate(g)
    assert val>f(b)/3 and val<f(R('.5'))/3
    lead=c*f(R('.5'))/x**R('1.5')
    assert val>lead*(1-R(21)/(8*x)) and val<lead*(1-R(21)/(8*x)+15/x**2)
    show('P-1 spring pair pole lower upper R='+str(R0),val,rival(f),f(R(1))/3,f(b)/3,f(R('.5'))/3)
    show('ratio pair and leading',val/rival(f),val/lead)
    show('F-1 spring pair pole and sigma',force,rival(g),g(R(1))/3,abs(force-rival(g))/3)
for t in [10,40,100,200]:
    f=lambda m:(m*t).sin()/m
    a=integrate(f,1024,t)
    approx=(2*c*(R(t)/2+3*pi/4).sin()+R(6).sqrt()/(R('3.375')*pi.sqrt())*(R('1.5')*t-3*pi/4).sin())/R(t)**R('1.5')
    show('impulse '+str(t)+' band pair pole leading',a,rival(f),f(R(1))/3,approx)
# Two-body absorptive factor below the first two-continuum threshold
for S in map(R,['.4','.5','.55']):
    # s=.25+(S-.25)t^2, integrate real intervals
    d=S-R(1)/4
    n=16384
    I=R(0)
    for j in range(n):
        t=R(j).union(R(j+1))/n
        s=R(1)/4+d*t*t
        I+=2*(d*(R(9)/4-s)).sqrt()*t*(1-s/S)*2*d*t/(R('1.5')*pi*s*n)
    show('I-1 and sigma S=%.2f'%float(S),I,I/3)
    assert I>0
def delta(f):return integrate(f)-rival(f)
show('slope h0',-delta(lambda m:m**3))
assert delta(lambda m:m**3)<0
for x,sign in [('1.04350',1),('1.04352',-1),('3',-1),('5.72456',-1),('5.72458',1)]:
    y=delta(lambda m:m*m*(-m*R(x)).exp())
    show('h '+x,y)
    assert sign*y>0
for x in ['1.04351','5.72457']:
    t=R(x)
    # |Q_diff'| <= (2/3)*t, crude second derivative bound <7 here
    g=delta(lambda m:(1+m*t)*(-m*t).exp())+R(0,'4e-10')
    show('extremal point gap, sigma',g,abs(g)/3)
