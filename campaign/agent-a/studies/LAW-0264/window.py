"""All unit-winding search. Uses the inherited interval flow, not threshold fitting in the solver."""
import itertools, math, contextlib, io
from fractions import Fraction as F
import charges, gauge as g
from interval import A,calc,cv,pi,obstacle
from bound import G,B,f,H
def show(k,*r):print(k,*[A(x).str(11) for x in r])
tags=sorted(set(map(charges.tag,charges.solve())))
quark=[t for t in tags if 'Q' in t]
print('counts',len(charges.solve()),len(tags),'Q',*quark)
with contextlib.redirect_stdout(io.StringIO()):obstacle()
cap=G*(B/5).sqrt().sqrt()
show('individual cap GeV',cap);assert cap<4000000
hi=A(10)**A('15.5');mz=A('91.19')
span=(hi/mz).log()
def pressure(tag):
    # only 1 D, no U, >=2 Q; designated L and the two Q's suffice for a lower bound
    row=[]
    for mask in itertools.product([0,1],repeat=len(tag)):
        b,M=g.exact(''.join(x for x,y in zip(tag,mask) if y))
        neg=sum(min(0,a-b) for a,b in zip(M[1],M[2]))
        row.append(neg)
    bad=-cv(min(row))
    k=tag.count('Q')
    R=F(23,6)
    one=(cv(R)*span+A(2)/3*(k*(hi/4000000).log()+(A(30000)/1100).log()))/(2*pi)
    correction=bad*span/(40*pi**2)
    bottom=one-correction
    drift=(cv(R)+A(2)*k/3)/(2*pi)-bad/(40*pi**2)
    show(tag+' neg one correction x23max drift',bad,one,correction,A('21.25')-bottom,drift)
    assert drift>0 and bottom>A('21.50')
for t in quark:
    nc=t.count('D')+t.count('U')+2*t.count('Q')
    if nc!=7:
        assert t.count('D')==1 and 'U' not in t and t.count('Q')>=2
        pressure(t)
    else: assert t in ['DDDQQL','DUUQQL']
def example(u):
    t='DUUQQL';m=[45000,u,u,45000,45000,1100]
    scale,gap,x,_=g.run(t,m)
    q=A(str(scale)); bounds=['%.12g'%(scale*k) for k in [.99995,1.00005]]
    a,b,c=map(A,(45000,u,1100))
    w=calc(t,[a,b,b,a,a,c],bounds)
    assert w.contains(A(str(gap))) and A(bounds[0])>hi
    cost=(15*a**4+6*b**4+2*c**4)/(2*B*G**4)
    show('U scaleEst gapEst xEst quarticRatio',u,q,A(str(gap)),A(str(x)),cost)
    if u in (200000,300000,400000):assert abs(w)<A('.25') and cost<A('.1')
for u in (150000,200000,300000,400000,500000):example(u)
# One-loop step decoupling. Freeze low-scale inputs and ignore anomalous mass dimensions.
goal=A('2.0071e-15')
def slope(l3,light,prod,total,K):
    z=(l3**27*(light/prod)**2).root(19)
    return z,K*z**3*total/(f*goal)
P=A('.003')*A('.006')*A('.12')
ratios=[]
for k in range(8):
    z,r=slope(A('.4'),P,A(4000000)**k*30000**(7-k),4000000*k+30000*(7-k),10)
    ratios.append(r); show('corner heavyCount threshold ratio',k,z,r)
    assert z<A('.0015') and r<A('.122')
for l3 in ('.2','.3','.4'):
    prod=A(45000)**5*300000**2;tot=45000*5+300000*2
    light=A('.00216')*A('.00467')*A('.093')
    z,r=slope(A(l3),light,prod,tot,1)
    show('DUUQQL L3 L7 ratio Kreq L7/H',A(l3),z,r,1/r,z/H.sqrt())
    # EW unbroken. 6 SM +7 extra massless rather than 7.  b=7/3.
    l13=(A(l3)**27/(A('1.27')*A('4.18')*173*prod)**2).root(7)
    show('unbroken formal L13, L13/H',l13,l13/H.sqrt())
    # test small-field interval where y_U |X| <= 0.1 L7
    show('chiral range Xmax at heaviest U',z*f/3000000)
# Parent slow-roll truncation on negative side, maximal forward displacement until rest.
c=A(5)/7
for v in (A(0),A(1),A(2),A(10)):
    duration=(1+v/c).log()/3
    show('entrySpeed maxEfolds maxDeltaX_GeV',v,duration,A('.002030978105')*(v/3-c*duration))
# Verify monotonicity of x1-x2 in every possible prefix of the displayed example.
# Top correction c1-c2=.2 is bounded using the positive inverse Yukawa in each step.
import interval
original_rhs=interval.rhs
def checked(tag,x):
    v=original_rhs(tag,x)
    if isinstance(v[0],A):assert v[0]<v[1]
    return v
interval.rhs=checked
with contextlib.redirect_stdout(io.StringIO()):
    for u in (150000,200000,300000,400000,500000):example(u)
print('negative gap derivative in every Picard box, all five examples')
