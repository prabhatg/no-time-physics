import math, cmath, json
from itertools import product
def fixtures():
    for a,b in [(math.pi/8,0),(0,-math.pi/7)]:
        yield [a,b,1,'clean',0,0,0,1]
    for (a,b,n),h in product([(.31,-.31,2),(-.24,.58,5),(.71,.19,9)],[1,.8]):
        for k,r in [(0,0)]+list(product(range(3),[.5,1])):
            yield [a,b,h,'bath',k,r,0,n]
        yield [a,b,h,'bath',0,0,math.pi/3,n]
        yield [a,b,h,'clean',0,0,0,n]
        yield [a,b,h,'dark',0,0,0,n]
        yield [a,b,0,'bath',0,0,0,n]
def E(t): return cmath.rect(1,t)
def predict(z):
    a,b,h,m,k,r,c,n=z
    t=a+b
    u=dict(clean=1,dark=0,bath=.25)[m]
    v=u*u+9/16*r*E(2*math.pi*k/3)
    x=h*u*E(a)
    y=h*u*E(b)
    s=h*h*v*E(t+c)
    d=h*h*u*u*E(a-b)
    return dict(A=x,C=y,D=d,S=s,H2=h*h*v.conjugate()*E(2*t),H1=h*h*v*E(2*t),
      X=math.sin((t-c)/2)**2,Z=0.,failA=(1-h*h)/2,failB=(1-h**4)/2,
      failPair=1-((1+h*h)/2)**2,refuse=min(abs(x),abs(y),abs(s))<.02,span=n)
if __name__=='__main__':
    print(json.dumps([dict(case=z,expected=predict(z)) for z in fixtures()],
        default=lambda x:[x.real,x.imag],indent=1))
