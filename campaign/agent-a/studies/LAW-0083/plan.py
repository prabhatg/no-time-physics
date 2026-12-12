from itertools import product
import math,cmath,json
def cases():
    for (mass,c,beta),o,sig,a,mode in product([(4,.6,.37),(7,.8,-.51),(5,1.,0.)],
            [1,-1],[1,-1],[0.,.6,.8],['memory','open','sham','undo','swap','full']):
        yield [mass,c,beta,o,sig,a,mode]
def predict(z,k,l):
    mass,c,beta,o,sig,a,mode=z
    t,u=2*k-1,2*l-1
    w=2+(t+u)**2
    x,y=a,math.sqrt(1-a*a)
    if mode in ['sham','undo']:x,y=1,0
    if mode=='swap':y=0
    if mode=='full':x,y=0,0
    v=cmath.rect(1,o*beta)
    d=sig*o*math.sqrt(1-c*c)
    return dict(prob=w/16,H=t*u*x/w,HJ=t*u*y/w,C=v*c,CJ=v*d,
                F=t*u*v*(x*c+y*d)/w,success=.1,weighted=v*(x*c+y*d)/4)
if __name__=='__main__':
    print(json.dumps([dict(case=z,writer=[k,l],forecast=predict(z,k,l))
          for z in cases() for k,l in product(range(2),repeat=2)],
          default=lambda w:[w.real,w.imag],separators=(',',':')))
