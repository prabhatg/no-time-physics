from sympy import Symbol, Rational as R, Poly,cancel,fraction
p=Symbol("p",positive=True)
x=Symbol("x",positive=True)
alpha=R(1000,137036);k=alpha/2;J=R(3141593,10**6)
L=R(16,100000);S=R(19,100)
y=p**2+k*k
H=10**11
h=R(3)
phi=1/y**2+h/y
def check(a,b,E):
    t=a+x if b is None else (a+b*x)/(1+x)
    n,d=fraction(cancel(E.subs(p,t)))
    if d.subs(x,0)<0:n,d=-n,-d
    r=Poly(n,x)
    for f in [Poly(d,x),r]:
        assert f.eval(0)>0
        if any(i<0 for i in f.all_coeffs()):
            print("mixed",a,b,f.intervals(eps=R(1,10**6)))
            assert not any(ll[0]>=0 for ll,m in f.intervals(eps=R(1,10**12)))
    print('positive',a,b)
def low(u):
    return ((p*p-p**4/4+R(101,100)*k*k)*phi-(1+p*p/2)*(1/y+L)-(2*h+R(1,2))*alpha*(u+S))
check(0,k,low(1/k))
u=J/(2*p)-k/y
assert low(u).subs(p,R(1,50))<0
print("coarse failure at 1/50")
check(k,1,low(u)+h*alpha*((1-p*p/2)*(u+S)-1-S))
check(1,10,2*p*p/(2+p)*phi-2*(1/y+L+h*alpha*(J/(2*p)+S)))
check(10,10**7,(2*p-2)*phi-2*(3/y+R(175,H**2)+h*alpha*(3*J/(2*p)+R(175,H))))
check(10**7,None,(2*p-2)*phi-180/y-h*alpha*90*(J/(2*p)*R(1709,1000)+R(4,3)*1000/(p-1000)**2))
# Post-score, uncut conservative upper bound zet=4 with f+11(1/p+1/q)<.930
print("uncut zeta=4")
check(10**7,None,(2*p-2)*phi-350/y-h*alpha*175*(J/(2*p)*R(930,1000)+R(4,3)*1000/(p-1000)**2))
