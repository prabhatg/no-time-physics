from flint import arb as B,ctx
ctx.prec=64
pi=B.pi()
P=B('2.435e18')
f2=B('.938272')*P
def alpha(T,h):
    T=B(T)
    x=7*(T/B('91.19')).log()-8*(T/30000).log().max(0)/3-(2+B(h)/3)*(T/100000).log().max(0)
    return 1/(B('8.47')+x/(2*pi))
def grid():
    xs=[B(i)/(32*2**j) for j in range(6,0,-1) for i in range(32,64)]+[B(i)/32 for i in range(32,96*32+1)]
    return [(x,x.bessel_k(1)) for x in xs]
def integrate(nodes,z,ann):
    left=z*(1+ann)
    assert nodes[0][0]<left<96
    def w(x):
        if not x>left:return B(0)
        if ann:return 2*x*x*(x/left).acosh()
        p=(z/x)**2
        return (x*x-z*z)*(-p.log()-(1-p)-(1-p)**2/2)
    lo=B(0); hi=B(0)
    y,ky=nodes[0]
    wy=B(0)
    for x,k in nodes[1:]:
        wx=w(x)
        lo+=(x-y)*k*wy
        hi+=(x-y)*ky*wx
        wy,y,ky=wx,x,k
    hi+=2/z*B(-96).exp()*(96**3+3*96**2+6*96+6)
    assert lo>0 and hi>lo
    return lo,hi
def ratio(T,h,low,up):
    # Upper bound on each gas component by either its massless value
    # or the first classical term for a fermion.
    g0=B('107.75')
    gmax=g0+7+h*8
    for n,m in [(48,30000),(36,100000)]:
        z=B(m)/T
        gmax+=n*(15/pi**4*(3*z**2*z.bessel_k(2)+z**3*z.bessel_k(1))).min(B(7)/8)
    gmax+=12*h
    if T<10000 and h:
        z=B(100000)/T
        gmax-=12
        gmax+=12*15/pi**4*(3*z**2*z.bessel_k(2)+z**3*z.bessel_k(1))/(1-(-z).exp())
    coef=alpha(T,h)*P/(2*pi**2*f2*T)
    return low*coef/(gmax*pi**2/90).sqrt(),up*coef/(g0*pi**2/90).sqrt()
def main():
    nodes=grid()
    for T in [537000,100000,30000,10000,5200,4800,3000]:
        low=B(0);up=B(0)
        for n,m in [(4,30000),(3,100000)]:
            for ann in [False,True]:
                l,r=integrate(nodes,B(m)/T,ann)
                print(T,m,'A' if ann else 'C',l.str(6),r.str(6))
                low+=n*m*m*l
                up+=n*m*m*r
        for h in [0,1]:
            l,r=ratio(T,h,low,up)
            print('T hybrid alpha lower upper',T,h,alpha(T,h).str(8),l.str(6),r.str(6))
            if T>=5200:assert l>1
            else:assert r<1
if __name__=='__main__':main()
