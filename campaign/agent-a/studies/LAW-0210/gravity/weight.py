from flint import arb as A,ctx
ctx.prec=200
def emit(tag,*x):
    print(tag,*[t.str(11) for t in x])
a=1/A('137.036')
p=A('1836.152673426')
Qe=[A('.0019'),A('.0038')]
Qm=[A('.0826'),A('.0859')]
eps=A('.00005')
unit=A('1e-15')
center=-A('1.5')*unit
sd=(A('2.3')**2+A('1.5')**2).sqrt()*unit
def inv(x,y,e):
    return e/(x-y-e*(x+y)/2)
def cap(x,y,r):
    return r/(y-x-2*eps-r*(x+y+2*eps)/2)
for label,lo,hi in [('old',-100*unit,100*unit),('quadrature',center-2*sd,center+2*sd),('sum',center-A('7.6')*unit,center+A('7.6')*unit)]:
    emit(label+' eta',lo,hi)
    for name,(x,y) in [('em',Qe),('mass',Qm)]:
        emit(name+' low high capWithRounding',inv(x,y,hi),inv(x,y,lo),cap(x,y,-lo))
d=cap(*Qe,-center+2*sd)
assert d<A('4e-12')
# fixed constituent masses and leading Coulomb term
def sensitivity(r):
    gap=r/(1+r)*a*a/2
    return -2*gap/(1+r-gap)
ps=sensitivity(A(1))
hyd=sensitivity(p)
emit('Ps H sensitivities, absolute response caps and difference',ps,hyd,d*abs(ps),d*abs(hyd),d*abs(ps-hyd))
# mock warp transfer at Lambda=.113424 MP and Q values .25, 1, 4 in those units
for q in [A('0.25'),A(1),A(4)]:
    emit('Q, curvature variations in mass squared / Lambda^2 for x=1/1024 and 2/1024',q,q/1024,q/512)
