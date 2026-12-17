from flint import arb as A,ctx
ctx.prec=180
def show(label,*x):print(label,*[v.str(12) if isinstance(v,A) else v for v in x])
p=A.pi()
m=A(3).sqrt()/10
target=24*p
show('target W, target molecule',target,2*p/m)
for name,c in [('unit',A(1)),('bit',A(2).log()),('53 saturated',53*A(2).log())]:
    show(name,'eta',m*c,'equivalent W',12*m*c,'M²',m*c/(2*p))
for w in [1,4,54,63,72,75,76,78,126]:
    show(w,'M²',w/target,'relative mismatch',w/target-1,'nats/edge',w/(12*m))
# Two-level port: reference odds exp(-z), perturbation b. State entropy vs modular energy.
z=A(2).log()
def S(x):return -x*x.log()-(1-x)*(1-x).log()
for i in [2,5,10,20]:
    d=A(1)/2**i
    x=A(1)/3
    show('port',i,(S(x+d)-S(x-d))/(2*d),d*z-(S(x+d)-S(x)))
a=A(2)/5
F=(1-a)**4*(1+2*a)/8
b=a*(1-a)**3*(1+5*a)/4
L=(3*F+b)/b
show('F, -aFprime, Lipschitz',F,b,L)
g=A(63)/100-A(2).sqrt()*L/10
assert g>A(29)/100
for n,fac,d in [(1,2,A(95)/100),(2,6,A(91)/100)]:
    assert (2*A('0.5').sin())**n>d
    LL=d*d*g*g*(A(1)/100-A(1)/400)/(4*p*p)
    for cross in [A(0),A('.02249838199')]:
        coeff=fac*2*(F-cross)/(2*p/3*b*b)
        show('difference',n,'cross',cross,'vacuum floor',LL,'shot',coeff,'crossover',(coeff/LL).sqrt())
