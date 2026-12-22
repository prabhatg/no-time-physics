"""Historical conditional consistency check only. Inputs are printed central values."""
from flint import arb as A, ctx
from decimal import Decimal as D,getcontext
from pathlib import Path
from math import sqrt, log, erfc
ctx.prec=192
getcontext().prec=50
lines=Path("ame.txt").read_text().splitlines()
def mass(row):
    v=lines[row].split()
    return A(v[-3])+A(v[-2])/10**6
m,n=mass(1),mass(2)
assert [i.split()[:2] for i in lines[5:8]]==[['870370','870370'],['1330550','870370'],['1330550','1330550']]
vm,cv,vn=[A(i.split()[2]) for i in lines[5:8]]
assert vm*vn>cv**2
m0,n0=A("86.9091805291"),A("132.9054519585")
r,c=A("4.59135925890"),A("3.0023694721")
u=A(".65")/r
v=A("1.2")/c
def show(name,*args):
    # Assert outward enclosure by a fixed +/- 1e-8 around each printed value.
    print(name,*(f"{float(a):.9f}" for a in args))
    for a in args: assert abs(A(f"{float(a):.9f}")-a)<A('1e-8')
def compute(rb,cs,ar,ac,co):
    d=(c*cs/(r*rb)).log()*10**9
    um=(ar/rb**2+ac/cs**2-2*co/(rb*cs)).sqrt()
    se=(um**2+u**2+v**2).sqrt()
    show('log_ppb mass_SD total_SD pull inflated_pull',d,um,se,d/se,d/(se*A("2.5")))
    return d,se,um
show("2022 Rb Cs u",m0,n0)
a,b,_=compute(m0,n0,A("6.5")**2,A("8.6")**2,A(".1032")*A("6.5")*A("8.6"))
show("2026 Rb Cs u",m,n)
show("Rb Cs SD nano-u and correlation",vm.sqrt(),vn.sqrt(),cv/(vm*vn).sqrt())
d,se,sm=compute(m,n,vm,vn,cv)
show("change ppb and old SD",d-a,(d-a)/b)
# Allow one last printed unit for each mass, independently, without guessing rounding convention.
dl=(c*(n-A('1e-9'))/(r*(m+A('1e-9')))).log()*10**9
dh=(c*(n+A('1e-9'))/(r*(m-A('1e-9')))).log()*10**9
show('print guard min max ppb',dl,dh)
assert dl>a-b and dh<a+b
sr=(u**2+v**2).sqrt()
show("recoil-only SD and total SD for extreme mass vs recoil correlations",sr,sr-sm,sr+sm)
show("required Cs-only OR Rb-only mass change nano-u", (m*r/c-n)*10**9,(n*c/r-m)*10**9)
show("absolute binding error eV for 1ppb mass error Rb Cs",m*A(".93149410372"),n*A(".93149410372"))
# Separate decimal implementation of the new central shift and its standard error.
x,y=D("86.909180528"),D("132.905451957")
q,p=D("4.59135925890"),D("3.0023694721")
z=(y*p/x/q).ln()*10**9
err=(D("42.467896")/x**2+D("74.920227")/y**2-2*D("6.4535747")/x/y+(D(".65")/q)**2+(D("1.2")/p)**2).sqrt()
assert abs(d-A(str(z))) < A("1e-35") and abs(se-A(str(err))) < A("1e-35")
print('decimal and arb agree, printed mass guard satisfies lock')
