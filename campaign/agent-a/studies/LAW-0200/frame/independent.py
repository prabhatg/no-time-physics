"""Independent small-box Arb check via direct spectral subtraction."""
from flint import arb as A,ctx
ctx.prec=190
data={}
for row in open('result.log'):
    k,w,l,*pairs=row.split()
    data[k,int(w),int(l)]=list(zip(map(int,pairs[::2]),map(int,pairs[1::2])))
w=16
l=4*w
a=2*A.pi()/w
d=[(2-2*(2*k*A.pi()/l).cos())/a**2 for k in range(l)]
v=[2*(2*k*A.pi()/l).sin()/a for k in range(l)]
def check(k,i,x):
    u,t=data[k,w,l][i]
    assert u<x*10**9<t
def B(x,r,z):
    return (1/r+1/x)/(2*((x+r)**2-z))
def D(x,y,r,z,k):
    if k not in (0,l//2):
        return (B(x,r,z)-B(y,r,z))/(x*x-y*y)
    return -1/(4*x**3*((x+r)**2-z))-B(x,r,z)*(x+r)/(x*((x+r)**2-z))
poles=[A(u+t)/(2*10**9) for u,t in data['lapse',w,l][1::3]]
cost=[A(0),A(0)]
diff=[A(0),A(0)]
slope=[A(0),A(0)]
T=[A(0) for _ in range(7)]
for i in range(l//2+1):
    for j in range(l//2+1):
        m=(2 if 0<i<l//2 else 1)*(2 if 0<j<l//2 else 1)
        c=d[i]+d[j]+1
        for k in range(l//2+1):
            t=m*(2 if 0<k<l//2 else 1)
            r=(c+d[k]).sqrt()
            x=(c+d[k-1]).sqrt()
            y=(c+d[k+1]).sqrt()
            z=v[k]**2/(4*r*r)
            shear=4*(d[i]-d[j])*(d[i]-d[j])
            U=shear/(16*r**5)
            V=v[i]**2/(16*r**5)
            for n,el in enumerate([r,2*(c-1)/r,shear/(4*r**3),U,5*z*U,V,5*z*V]):
                T[n]+=el*t
            half=(k*A.pi()/l)
            M=c+4*(2*A.pi()/l).cos()*(half-A.pi()/l).sin()*(half+A.pi()/l).sin()/a**2+(x*x+y*y)/2
            for b,p in enumerate(poles):
                rest=A([150,199][b])**2/10000
                cost[b]+=t*B(r,r,rest)
                diff[b]+=t*M*D(x,y,r,p,k)
                slope[b]+=t*p*(B(x,r,p)/((x+r)**2-p)+B(y,r,p)/((y+r)**2-p))
for n,el in enumerate(T):
    check('shear',n,el/(l**3))
for i in (3,5):check('shear',7+(i-3)//2,(T[i+1]/T[i]).sqrt())
for b in range(2):
    check('lapse',2+3*b,(-3*cost[b]-2*diff[b])/slope[b])
    check('lapse',3+3*b,cost[b]/l**3)
print('W16 L64 independently enclosed seven frame and light coefficients, two speeds, both contact and response pairs at bracket centers')
