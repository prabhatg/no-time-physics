from mpmath import mp as m
m.dps=70
p=m.mpf('.0086543123993')
c=p/(1-2*p)
v=m.mpf('1.003')
x0=c*(v**3-1)
ref=[x0,v*v*(x0+3*v*(v-1))]
f=ref[1]/sum(ref)
def state(total,k):
    e=[total*(1-f),total*f]
    def eq(x,u,v):
        return [x-c*sum(y**3-1+k*(y-1)**3 for y in [u,v])]+[x+3*y*(y-1)+k*(y-1)**3/y-z/y**2 for y,z in zip([u,v],e)]
    x,u,v=m.findroot(eq,[total*p,1,(1+total/3)**m.mpf('.25')])
    y=[u,v]
    P=[z/a**2 for a,z in zip(y,e)]
    J=[6*a-3+k*(a-1)**2*(2*a+1)/a**2+2*d/a for a,d in zip(y,P)]
    b=[3*c*(a**2+k*(a-1)**2)/j for a,j in zip(y,J)]
    dx=-4*sum(i*d for i,d in zip(b,P))/(1+sum(b))
    n=[a+(-4*d-dx)/j for a,j,d in zip(y,J,P)]
    C=[2+(2+dx/x)*a/h for a,h in zip(y,n)]
    assert min(x,*n,*J)>0
    for a,h,z in zip(y,n,C):
        t=1/h-1
        g=1/a-1
        assert abs(z*x/a**2-3*(t+3*g)-k*(g**3+3*t*g*g))<m.mpf('1e-48')
    assert abs(4*x+dx-c*sum(a**3-1+k*(a-1)**3+3*(h*a*a-1+k*(h-1)*(a-1)**2) for a,h in zip(y,n)))<m.mpf('1e-48')
    return [x,u,v,*n,*C]
print('E/p k x u v n_L n_R C_L C_R delta_C/(E/p)^2')
for E in [m.mpf('1e-9'),m.mpf('1e-7'),sum(ref),m.mpf('1'),m.mpf('10.36560')]:
    a=state(E,0)
    b=state(E,4)
    for k,data in [(0,a),(4,b)]:
        print(m.nstr(E,11),k,*[m.nstr(d,11) for d in data],m.nstr((data[-2]-a[-2])/E**2,11))
    assert b[-2]>0 and b[-1]<0
