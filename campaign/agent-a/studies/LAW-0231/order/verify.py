import math as m
import mpmath as mp
import z3 as z
def check(name, target, *eqs):
    solver=z.Solver()
    solver.add(*eqs)
    answer=solver.check()
    print(name,answer)
    assert answer==target
    if answer==z.sat:
        M=solver.model()
        print(' '.join(f'{k}={M[k]}' for k in sorted(M,key=str)))
a,b,c,d=z.Reals('a b c d')
check('identical arrivals',z.sat,a==2.5,b>=0,2+a==4+b)
check('known latency',z.unsat,a==b,2+a==4+b)
check('density drift',z.sat,a>0,a*16==1)
# known front speed unit and known R=1 for control. Can R=2 predict same excess time?
check('equal channels',z.unsat,a>=0,(1+a)**2==2,(2+a)**2==5)
# 1st range tagged .2 later than second? exact witness equalizes both off-axis delay differences.
check('unequal channels',z.sat,a>=0,b>=0,c>0,d>0,(1+a)**2==2,(1+b)**2==5,
      2+a>c,2+b>d,(2+a-c)**2==5,(2+b-d)**2==8)
# front check, G=1, scalar normalized 4π=1. Factor known delay before inversion.
mp.mp.dps=55
s=mp.mpf('13.177929')
p=mp.mpf('.0086543124')
t=s/(1-2*p)
for Q in [0,1]:
    for R in [1,2]:
        for sign in [1,-1]:
            def kernel(w):
                def term(mass2):
                    l=mp.sqrt(w*w+mass2)
                    x=l*R
                    y=w*R
                    P=1
                    if Q:
                        C=mp.mpf(4)/3 if mass2 else 1
                        P=(C*(x*x+3*x+3)+2*y*y*(1+x)+y**4)/y**4
                    return P*mp.exp(-R*mass2/(w+l))/R
                return term(0)+(sign*t*term(s)+s*term(t))/(t-s)
            lead=1/p if sign>0 else s*t*R*R/8-Q/(mp.mpf(3)*R**2)
            N=2 if sign>0 else 6
            A=(lead/R)**2/mp.factorial(N)
            line=[Q,R,sign,N,float(A),float((mp.mpf('1e-12')/A)**(mp.mpf(1)/N))]
            for u in [".001",".0001"]:
                lag=mp.mpf(u)
                ans=mp.invertlaplace(lambda w:kernel(w)**2/(w*(w+1)**2),lag,method='dehoog',degree=55)
                line.append(float(ans/(A*lag**N)))
            print('Q R sign order amplitude leading-threshold-lag ratios',*line)
            assert abs(line[-1]-1)<.002
            if Q:
                for lag in map(mp.mpf,[".00005",".02"]):
                    val=mp.invertlaplace(lambda w:kernel(w)**2/(w*(w+1)**2),lag,method="dehoog",degree=55)
                    print("lag, signal",float(lag),float(val))
def h(x):
    v=((m.sqrt(x*x+4)-x)/2)**2
    return v*v*(3-v)/(1+v)
def inv(x):
    l,r=0,2
    for i in range(55):
        mid=(l+r)/2
        if h(mid)>x:l=mid
        else:r=mid
    return (l+r)/2
def f(r):return (r*r-4)/(2*m.sqrt((4-r)*(r*r-r)))
def F(u):return f((u[2]-u[0])/(u[1]-u[0]))
# Count budget in add.md
e=m.sqrt(3*m.log(6400)/(h(1)*1e12))
b=((1+e)/(1-e))**.25
lo,hi=inv(h(1)*b**4)/b,inv(h(1)/b**4)*b
print('relative count error, d bounds',e,lo,hi)
for R in [1,2]:
    T=[R+.5+m.hypot(i,R) for i in range(3)]
    U=[T[0]]+[(2*t**4-T[0]**4)**.25 for t in T[1:]]
    Delta=T[1]-T[0]
    D=T[2]-T[0]
    j=.00005
    err=2*(j+(max(T)+j)*(b-1))
    rl=f((D-err)/(Delta+err))
    rh=f((D+err)/(Delta-err))
    print('R, T, worst count clock error, ratio, ratio range, spatial range, doubled after center',
          R,T,err/2-j,F(T),rl,rh,rl*lo,rh*hi,F(U))
    assert abs(F(T)-R)<1e-12
    assert rl*lo>.99*R and rh*hi<1.01*R
for w in [.25,2.5,3.5,4]:
    t=2*m.pi/w
    x=t/(b*(t+j))
    y=t*b/(t-j)
    print('w, local relative frequency factors',w,x,y)
    assert .999<x<=y<1.001
assert .999<lo<hi<1.001
# Exploratory correction for causal dispatch, common dispatch 1.5 and B latency 1
for R in [1,2]:
    T=[R+2.5+m.hypot(i,R) for i in range(3)]
    err=2*(j+(max(T)+j)*(b-1))
    delta=T[1]-T[0]
    D=T[2]-T[0]
    lower=lo*f((D-err)/(delta+err))
    upper=hi*f((D+err)/(delta-err))
    print('causal dispatch, R, lower, upper',R,lower,upper)
    assert lower>.99*R and upper<1.01*R
