from pair import *
def loop(m,a,b):
    from flint import acb
    def atan(t,z):
        return ((1+t*1j).log(analytic=z)-(1-t*1j).log(analytic=z))/(2j)
    def f(t,z):
        y=m*m*t
        c=1-b*b*t*(1-t)
        l=(b*b-a*a)*(1-t)-y
        d=(4*m*m*c-l*l).sqrt(analytic=z)
        return 2*(atan((2*y+l)/d,z)-atan(l/d,z))/d
    return integral(f)
def width(tag,M):
    m=A(tag)/100
    mu=1/A(M)
    d=sum((8*(r*r+1).sqrt()*r*r*2*b/10/A.pi()**2)/(4*(1+r*r)-m*m)**2
          for i in range(10) for b in [A(2*i+1)/20] for r in [2*b*b])
    total=A(0)
    ask(loop(m,A(0),A(0)),2*(m/2).asin()**2/m**2)
    for a,b,n in [(mu,mu,0),(mu,A(1),1),(A(1),A(1),2)]:
        C=loop(m,a,b)
        ask(C,loop(m,b,a))
        g=q*C/(2*A.pi()**2*4**n)
        phase=(m*m-(a+b)**2)*(m*m-(a-b)**2)
        w=(2 if n==1 else 1)*g**2*phase.sqrt()**3/(64*A.pi()*m**3) if tag*(M if n!=2 else 1)>100*([2,1+M,2][n]) else A(0)
        total+=w/d
        print('partial',M,tag,n,*ticks(C,g,w,w/d))
    print('total',M,tag,*ticks(total,total/(2-m)),int(total/(2-m)<A('.01')))
if __name__=='__main__':
    for Q in [A(1)/100,A(1),A(4),A(16)]:
        b=q/(2*A.pi()**2)*integral(lambda x,a:x*(1-x)*(1+Q*x*(1-x)).log(analytic=a))
        ask(b,bubble(Q))
        print('bubble',*ticks(Q,b))
    for M in (2,4,8,16):
        z,p,m=static(M);_,r,y=static(1)
        print('coefficients',M,*ticks(8*q*(p+r/16),8*q*(m+y/16)))
        for tag in [150,199]:width(tag,M)
        for n in [6,10,14]:
            for i in range(n):
                a,b=mixed(M,n,i)
                r=2*(A(2*i+1)/(2*n))**2
                e=(1+r*r).sqrt()
                def test(x,y):
                    Q=4*r*r*x
                    return 1/(Q+A(1)/(M*M))+1/(16*(Q+1))
                expected=q*(2-1/e**2)*e*r*integral(test)/(4*A.pi())
                ask(expected,b)
                print("production",M,n,i,*ticks(a,b))
