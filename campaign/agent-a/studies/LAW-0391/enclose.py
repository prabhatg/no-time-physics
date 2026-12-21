"""Arb proof by forward/backward inclusions on log scale factor, no ODE solver."""
from flint import arb as R,ctx
ctx.prec=160
hbar=R('6.582119569e-25')
H0=R('67.4')*hbar/R('3.0856775814913673e19')
om=R('.315');vac=1-om
ob=R('.049');on=R('.05')/(R('93.14')*R('.674')**2)
O=[ob,on]
mb=R('.938272');mn=R('5e-11')
qb=3*ob*R('1e-44')/(mb**2*H0)
qn=3*on*R('1e-61')/(mn**2*H0)
def show(tag,*a):print(tag,*(v.str(11) for v in a))
show('H0 GeV qB qNu',H0,qb,qn)
show('heating per Hubble GeV',qb/ob*mb,qn/on*mn)
show('fraction rest',qb/ob,qn/on)
def integral(z):return 2*((om*(1+z)**3+vac).sqrt()-1)/(3*om)
tags=list(map(R,['2.33','1.484','1.321','.934','.706','.510','.295','0']))
for z in tags:
    show('reference %g'%float(z),*(q*integral(z)/vac for q in [qb,qn,qb+qn]))
A=1/(1+tags[0])
C=2/om.sqrt()*((A**R('-1.5')-1)/R('1.5')-A**R('2.5')*(A**(-4)-1)/4)
show('B contraction derivative',C,C/20,(C/20)/(1-C/20))
assert C<R('6.70') and qb+qn<R('.1') and (C/20)/(1-C/20)<R('.504')
assert vac-R('.1')*integral(tags[0])>R('.15')
for rate in ['7e-30','1.46e-29']:
    cap=R(rate)*mb*hbar/(3*R('.07'))
    show('Leo T k f and baryon fractional ceiling f',cap,cap*R('1e44')*qb*integral(tags[0])/vac)
def bracket(x,n=6):
    a=int((x.lower()*10**n).floor().unique_fmpz())
    b=int((x.upper()*10**n).ceil().unique_fmpz())
    return f'[{a},{b}]e-{n}'
def solve(qs,N,general=False):
    # U decreases to 0. Each initial bin contains all possible values.
    Q=sum(qs)
    T=[-(1+z).log() for z in tags]
    grid=[(x+(y-x)*i/N,(y-x)/N) for x,y in zip(T,T[1:]) for i in range(N)]
    cells=[((-3*x).exp().union((-3*(x+d)).exp()),d) for x,d in grid]
    U=[R(0).union(C*Q)]*len(cells)
    for step in range(9):
        y=[R(0),R(0)]
        rows=[]
        for (b,h),u in zip(cells,U):
            inv=1/(om*b+vac+u).sqrt()
            f=R(0)
            for i,(q,o) in enumerate(zip(qs,O)):
                if q.is_zero():continue
                # Any internal value lies between y exp(-2h) and y+qh since E≥1
                box=(y[i]*(-2*h).exp()).union(y[i]+q*h)
                r=R(1).union(R(2)) if general else 1+o/(o+box)
                if general==2:r=R(1).union(1+o/(o+box))
                # variation of constants with bounded integrated damping
                f+=(3+r)*box
                y[i]=y[i]*(-h*r).exp()+q*h*inv*((-2*h).exp().union(R(1)))
            rows.append((b*f*h,Q*b*inv*h))
        tot=dv=R(0)
        values=[]
        for j in reversed(range(len(rows))):
            extra,d=rows[j]
            U[j]=tot.union(tot+extra)
            tot+=extra
            dv+=d
            if j%N==0:values.append(dv)
    today=vac-sum(y)
    assert today>0
    print('cells per tag',N,'free r',general,'V0',bracket(today),'ΔV',bracket(dv),'Δ/ref',bracket(dv/vac),'Δ/today',bracket(dv/today))
    print('Δ/ref ascending z',*(bracket(v/vac) for v in values))
    if general==2:
        from power import power
        power(U,cells,N,tags,om,vac)
    return dv/vac
for n in [128,512]:
    d=solve([qb,R(0)],n)
    assert d>R('.0088') and d<R('.0092')
    d=solve([qb,qn],n)
    assert d>R('.74') and d<R('.77')
solve([qb,qn],512,True)
solve([qb,qn],512,2)
