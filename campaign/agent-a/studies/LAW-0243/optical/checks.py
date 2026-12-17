"""ZnO conventional proper piezoelectric tensors, µ-free rational arithmetic."""
from fractions import Fraction as F
from math import sqrt
import z3 as z
def log(tag,*xs):print(tag,*('%.11g'%float(x) for x in xs))
def test(tag,*conds,expect=z.unsat):
    q=z.SolverFor('QF_NRA')
    q.add(*conds)
    r=q.check()
    print(tag,r)
    assert r==expect
# Units GPa, C/m², nF/m. 1 (C/m²)^2/(nF/m) = 1 GPa.
eps0=F('0.0088541878128')
el,st=F('5.12'),F('10.27')
d,k=eps0*(st-el),eps0*el
E0,P0=F('.37'),F('-.75')
E,P=F('-.67'),F('1.28')
a,b=E-E0,P-P0
s,t=2*a+b,2*E0+P0
ee=2*E+P
def strength(d,k,s,t):return (s-t*d/k)**2/(d*(1+d/k))
B=s*s/d
BD=strength(d,k,s,t)
assert BD==B+t**2/k-ee**2/(k+d)
log('dielectric nF/m electronic ionic',k,d)
log('piezo clamped total ionic',t,ee,s)
log('strength E D GPa',B,BD)
bar=[305,107,77,333]
rel=[226,139,123,242]
fix=[231,144,114,260]
h=lambda c:2*(c[0]+c[1])+4*c[2]+c[3]
log('isotropic printed bar relaxed D',h(bar),h(rel),h(fix))
log('hydro strength fraction short open',B/h(bar),BD/(h(bar)+t**2/k))
for title,x,y in [('sum11and12',2*a*a/d,2*E*E/(k+d)),('13',a*b/d,E*P/(k+d)),('33',b*b/d,P*P/(k+d))]:
    i=0 if title=='sum11and12' else (2 if title=='13' else 3)
    observe=lambda r:r[0]+r[1] if i==0 else r[i]
    obs=observe(bar)-observe(rel)
    obsD=observe(fix)-observe(rel)
    log('E D differences pred measured '+title,x,obs,y,obsD)
    assert abs(x-obs)<2 and abs(y-obsD)<2
w=390*sqrt(st/el)
wexp=380*sqrt(8.91/3.78)
log('LO cm−1 pred theory exp-mode-pred exp1 exp2',w,548,wexp,574,579)
assert abs(w/548-1)<.02
for v in [0.,.001]:
    eff=k-eps0*F(str(v))**2
    # transverse on-shell k/ω=v, along crystal x with optical polarization z
    log('v transverse frequency scaled strength',v,sqrt(1+d/eff),strength(d,eff,s,t))
Q=lambda t:z.RealVal(str(t))
x,y,u,v,w0,w1=z.Reals('x y u v w0 w1')
eh,ei=z.Reals('eh ei')
D=Q(eps0)*(eh-ei)
K=Q(eps0)*ei
A=x-u
H=y-v
I=2*A+H
C=2*u+v
j=2*x+y
zero=(I*K==C*D)
def slot(a,b,h):return [a>=Q(b-h),a<=Q(b+h)]
bx=sum((slot(i,jj,F(1,200)) for i,jj in zip([x,y,u,v,eh,ei],[E,P,E0,P0,st,el])),[])
test('zero E vertex',*bx,I==0)
test('E outside interval',*bx,z.Or(I*I<Q('.0087')*D,I*I>Q('.141')*D))
test('zero D piezo only',*bx,zero,expect=z.sat)
test('LST exact table',*bx,*slot(w0,390,F(1,2)),*slot(w1,548,F(1,2)),w1*w1*ei==w0*w0*eh)
test('LO two percent',*bx,z.Or(390**2*eh<=(Q('0.98')*548)**2*ei,390**2*eh>=(Q('1.02')*548)**2*ei))
# Explicit nuisance variables for elastic tensors
cbox=[]; ctab=[]
for tag,means,diff in [('el',bar,99),('tot',rel,44),('dis',fix,44)]:
    row=z.Reals(' '.join(tag+str(j) for j in range(5)))
    ctab.append(row)
    for i,jj in zip(row,means+[diff]):cbox.extend(slot(i,jj,F(1,2)))
    cbox.append(row[0]-row[1]==2*row[4])
cbox.append(ctab[1][4]==ctab[2][4])
for U,V,i in [(2*A*A,2*x*x,0),(A*H,x*y,2),(H*H,y*y,3)]:
    B0,R0,W0=[row[i]+(row[1] if i==0 else 0) for row in ctab]
    cbox.extend([(B0-R0)*D==U,(W0-R0)*(K+D)==V])
def pin(vals):
    return [zv==Q(vv) for zv,vv in zip([x,y,u,v,eh,ei],vals)]
null=pin([F(-341,512),F(657,512),F(187,512),F(-12367,16384),F(657,64),F(262143,51200)])
pos=pin([F(-43,64),F(41,32),F(47,128),F(-3,4),F(657,64),F(262143,51200)])
test('D null rounded',*bx,*cbox,*null,zero,expect=z.sat)
test('D nonzero rounded',*bx,*cbox,*pos,z.Not(zero),expect=z.sat)
# Two-mode ambiguity in the A1 optical subspace, nonpolar second component
Q1,Q2=z.Reals('Q1 Q2')
test('two modes same piezo different strength',Q1==1,Q2==1,Q1*Q1+Q2*Q2!=1,expect=z.sat)
test('longitudinal identity',x>0,y>0,(u+v)**2*x*y+(u*y-v*x)**2!=u**2*y*(x+y)+v**2*x*(x+y))
# DFT level ZnO unit cell density with fixed conventional inputs
from math import pi
amu=1.6605390666e-27
cell=sqrt(3)/2*3.197**2*5.166e-30
density=2*81.38*amu/cell
hc=1.239841984332e-4 # eV cm
log('cell density',cell,density)
for tag,delta,nu in [('E',B,390),('D',BD,w)]:
    omega=nu*hc
    tuned=omega/(1+.75e-6)
    for m in [.02,tuned]:
        hit=m*(1+.5e-6)<omega<m*(1+1e-6)
        per=.0050760736731*float(delta)*1e9/(density*5000**2)*(.02/m)**2
        log(tag+' mass resonance rate',m,omega,hit*per)
M=65.38*16/81.38*amu
Z=2.163*1.602176634e-19
dobserved=2*Z**2/(cell*M*(2*pi*29979245800*390)**2)*1e9
log('ionic dielectric from Born Zn effective charge vs printed',dobserved,d)
# Central frequency pole and precision witness on same dielectric pair
for label,xx,yy,uu,vv in [('null',-341,657,187,F(-12367,32)),('positive',-344,656,188,-384)]:
    hh,ii=F(657,64),F(262143,51200)
    tt=(2*uu+vv)/F(512)
    ss=(2*xx+yy)/F(512)-tt
    val=strength((hh-ii)*eps0,ii*eps0,ss,tt)
    assert (val==0)==(label=='null')
    log(label+' D weight',val)
