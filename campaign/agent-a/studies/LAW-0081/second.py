import json,cmath,math
from itertools import product
def predict(case):
    a,b,c,h,L,sig,p,chi=case
    r=math.sqrt(1-c*c)
    d=c/math.sqrt(2)
    w=cmath.rect(1,2*math.pi/3)
    z=cmath.rect(1,a+b)
    u=sig*chi*math.sqrt(p*(1-p))
    return dict(K=d*z,J=p-.5,flag=.5,upper=.5,excess=c*r*u,
      coincidence=(c*c*(1-p)+r*r*p)/2+c*r*u,
      B=h*h*z*z*(d*(p*w*w+(1-p)*w)+(w-w*w)*r*u/math.sqrt(2)),
      divert=(1-h**4)/2)
def settings():
    for f,sig in product([(.37,-.22,4/5,.9,5),(-.49,.13,5/13,1,6)],[-1,1]):
        for p,x in [(1,0),(0,0)]+list(product([.13,.39,.72],[0,1,-1])):
            yield [*f,sig,p,x]
if __name__=='__main__':
    print(json.dumps([dict(case=z,forecast=predict(z)) for z in settings()],
       default=lambda x:[x.real,x.imag],indent=1))
