from glue import A,show,parts
def project(t,h,s):
    r=(1+8*h+6*s+3*t)/18
    y=2*(1+8*h-6*s-3*t)/27
    m=4*(1-2*t+r)/9
    return 3*y-2*m,43*m-42*y
def signal(r,t,g,law):
    B,Z=parts(r,t)
    if law=='heat':B,Z=r*t,A(0)
    if law=='center':B,Z=A(0),r*t
    return project((-g*(B+Z)).exp(),(-g*9*B/4).exp(),(-g*(5*B/2+Z)).exp())
for law in ['candidate','heat','center']:
    count=0
    for i in range(5):
        g=A(1)/10**i
        for x in [1,'.5','.1','.01','.001',5,20]:
            R=A(1);T=A(x)
            a=signal(R,T,g,law)[0];b=signal(R,T/2,g,law)[1]
            gap=a-2*b
            if gap>0:count+=1
            else:assert gap<0
            if law=='candidate':
                show('sigma_a² T L 2H gap',g,x,a,2*b,gap)
                if i==4 and x==1:assert gap>0
            else:assert gap<0
    print('positive',law,count)
# Worst error under simultaneous perturbations in each of the six normalized real traces.
from fractions import Fraction as F
zero=[F(0)]*3
base=project(*zero)
coef=[]
for i in range(3):
    z=zero.copy();z[i]=F(1)
    y=project(*z);coef.append([y[j]-base[j] for j in range(2)])
print('coefficients and uniform amplification',coef,sum(abs(x)+2*abs(y) for x,y in coef))
