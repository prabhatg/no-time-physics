from pair import *
from flint import acb
from vertex import dispersive
ctx.prec=152
# J(y,c) = PV integral of log(1-cv)/(v-y)
def J(y,c):
    d=1-c*y
    one=A.pi()**2/6 if c==1 else (c*(1-y)/d).polylog(2)
    return (-one+(-c*y/d).polylog(2)+d.log()*abs((1-y)/y).log()).real
def raw(b,M):
    z=4*M*M-1
    if b==0:
        w=A(z).sqrt()
        return 2*w*w.atan()-(1+w*w).log(),2*A(2).log(),A(0)
    fac=b.atanh()/b
    c=acb(0,A(z).sqrt())
    plus=(J(b,c)-J(-b,c))/b
    minus=sum(J(-b,acb(i))-J(b,acb(i)) for i in [1,-1])/(2*b)
    lp=fac*(1+z*b*b).log()
    lm=-fac*(1-b*b).log()
    return plus+lp,minus+lm,lp+lm
def check():
    for M in (1,2,4):
        for b in (A('.005'),A('.1'),A('.6'),A('.94')):
            v,w,y=raw(b,M);s=4/(1-b*b)
            ask(2*(v+w-y)/s,dispersive(M,s),'1e-20')
def bounds(M,N=4096):
    I0=q/(16*A.pi()**2)*(static(M)[0]+static(1)[0]/16)
    def avg(b):
        return tuple(q/(16*A.pi()**2)*(x+y/16) for x,y in zip(raw(b,M),raw(b,1)))
    B=A(0)
    prev=avg(A(0))
    sums=[[A(0),A(0)] for _ in [150,199]]
    for U in [12,20,36]:
        beta=(1-4/A(U)).sqrt()
        size=N if U==12 else N//4
        for i in range(size):
            left=B+(beta-B)*i/size
            right=B+(beta-B)*(i+1)/size
            after=avg(right)
            a,b,c=(x.union(y) for x,y in zip(prev,after))
            h=2*(1+(left*left).union(right*right))*(a+b-c)+4*I0
            for tag,data in zip([150,199],sums):
                m=A(tag)/100
                x=(left*left).union(right*right)
                den=4-m*m*(1-x)
                weight=4*x/(A.pi()**2*(1-x)*den*den)*(right-left)
                data[0]+=weight
                data[1]+=2*h*weight
            prev=after
        for tag,(free,shift) in zip([150,199],sums):
            m=A(tag)/100
            precise=integral(lambda r,an: 4*beta**3*r*r/(A.pi()**2*(1-beta**2*r*r)*(4-m*m*(1-beta**2*r*r))**2))
            assert free.contains(precise)
            print('elastic',M,U,tag,*ticks(precise,shift,precise+shift),flush=True)
        B=beta
if __name__=='__main__':
    check()
    for M in [2,4]:bounds(M)
