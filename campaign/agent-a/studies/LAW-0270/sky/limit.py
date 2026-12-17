from flint import arb as A,ctx
ctx.prec=144
def row(k,*x):print(k,*[y.str(10) for y in x])
f=A('.60133')
g0=A('106.75')
gmax=A('207.25')
dmin=A('106.75')
# entropy factor ge<=gs+1
k=43*A(1)/7*(A('10.75')/gmax)**(A(1)/3)*(dmin/(dmin+1))**(A(4)/3)
F=k/(k+A('.226'))
q=A('.01274')
a=((1-f)/(2*q*q))**(A(1)/3)
D=f+(1-f)*a
s0=A(2).log()/12
budget=A('.1874414')
s=s0+(D*F*g0/gmax).log()/4
amax=((4*(budget-s0)).exp()*gmax/(g0*F)-f)/(1-f)
qmin=((1-f)/(2*amax**3))**A('.5')
row('K Fmin amin Dmin smin amax qmin',k,F,a,D,s,amax,qmin)
assert s>budget and qmin>q
# The bound below omits the dust prelude entirely
row('smin_no_prelude',s-s0)
assert s-s0>budget
# Endpoint sharpened inequality using g_s/g_rho >= 3/4 and g_e >= g_s dmin/(dmin+1).
penalty=(A(4)/3).log()/4+(1+1/dmin).log()/3
s2=(D*F).log()/4-penalty
qmin2=((1-f)/(2*(((4*(budget+penalty-s0)).exp()/F-f)/(1-f))**3))**A('.5')
row('penalty no_prelude with_prelude qmin_with_prelude',penalty,s2,s2+s0,qmin2)
# Generator diagnostic only. An Arb certificate on decimal inputs cannot validate a numerical trajectory.
from pathlib import Path
shifts=[A(l.split()[3]) for l in Path('../transport/summary.log').read_text().splitlines()[1:] if l.strip()]
assert len(shifts)==9 and all(u>A('.4164') for u in shifts)
transport=A('.4164')+F.log()/4-penalty
row('transport_if_shift_ge_0.4164 no_prelude with_prelude',transport,transport+s0)
assert transport>budget
