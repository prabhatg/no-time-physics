from fractions import Fraction as F
from itertools import product,combinations
from flint import arb as A,ctx
import z3 as z
ctx.prec=180
def out(key,*xs):
    print(key,*[x.str(12) for x in xs])
def test(key,ans,*qs):
    s=z.Solver()
    s.add(*qs)
    assert s.check()==ans
    print(key,ans)
# Four-component Dirac reps. weak dimension, color dimension, Y and 2T_3
fields=dict(D=(1,3,F(-1,3),1),L=(2,1,F(-1,2),0),
            Q=(2,3,F(1,6),1),U=(1,3,F(2,3),1),E=(1,1,F(-1),0))
def info(x):
    w,d,y,t=fields[x]
    charges=[y+i-F(w-1,2) for i in range(w)]
    E=d*sum(q*q for q in charges)
    An=w*t
    b1=F(4,5)*w*d*y*y
    b2=F(d*w*(w*w-1),9)
    b3=F(2,3)*w*t
    assert (E-F(An,3)).denominator==1
    assert E==F(3,4)*(b2+F(5,3)*b1)
    return E,An,b1,b2,b3
for x in fields:print(x,*info(x))
ws=z.Ints('d l q u e')
wd,wl,wq,wu,we=ws
N=sum(info(x)[1]*w for x,w in zip(fields,ws))
E3=sum(int(3*info(x)[0])*w for x,w in zip(fields,ws))
# E3=3E. |anomaly|=1, E/N=2E3/(3A).
test('allWindings',z.unsat,(E3-N)%3!=0)
test('atTwo',z.unsat,N==1,E3==3)
test('threeWalls',z.sat,wd==3,wl==2,wq==0,wu==0,we==0,N==3,E3==3*N)
test('bothSame',z.unsat,wd==1,wq==1,wu==0,N==1)
test('oppositeQ',z.sat,wd==1,wq==-1,wu==0,we==0,wl==0,N==-1,E3==-4)
test('splitL',z.sat,wd==1,wl==-1,wq==0,wu==0,we==0,N==1,E3==-2)
test('SU5',z.unsat,wd==1,wd==wl,wq==0,wu==0,we==0,N==1,E3!=4)
j=z.Int('j'); cc=z.Real('C'); y=z.Q(2,3)+2*j-cc
test('photonFloor',z.unsat,cc>=1.88,cc<=1.96,y*y<z.Q(53,75)**2)
test('fractionalSinglet',z.sat,cc==F(2,3)+2*F(1,4)*2,cc<1.88,cc>1.6)
# enumerate 0,1 or 2 copies of each field with independently 0,+1,-1 windings;
# states collapsed to net windings at common Dirac mass.
print('net windings on the five species, -2 through 2 each')
grid={}
for u in product(range(-2,3),repeat=len(fields)):
    an=sum(w*info(x)[1] for w,x in zip(u,fields))
    if abs(an)!=1:continue
    e=sum(w*info(x)[0] for w,x in zip(u,fields))
    index=(2*e/an-F(2,3))/2
    assert index.denominator==1
    grid[int(index)]=grid.get(int(index),0)+1
print('counts',sorted(grid.items()))
def A0(f):return A(f.numerator)/f.denominator
f=(A('.938272')*A('2.435e18')).sqrt();a=1/A('137.036')
P=a/(2*A.pi()*f)
C=A('1.92')
for name,indices in {'D':[1],'DL':[1,1],'DLminus':[1,-1],'DLbare':[1,0],
                     'DQ':[1,1],'DQminus':[1,-1]}.items():
    rows=[info(c) for c in name[:len(indices)]]
    e=sum(w*r[0] for w,r in zip(indices,rows))
    n=sum(w*r[1] for w,r in zip(indices,rows))
    ratio=2*e/n
    # bare L spectator has no radial response
    sumB=[sum(r[i] for w,r in zip(indices,rows) if w) for i in (2,3,4)]
    # α_Y, α_2, α_3 and dimensions
    width=A(0)
    for b,d,ai,factor in zip(sumB,[1,3,8],['.011','.032','.08'],[F(5,3),1,1]):
        width+=d*(A(ai)*A0(factor*b)*3)**2/(8*A.pi()**2)
    print(name,'2N',n,'E/N',ratio)
    out('gFixedF_a widthRatio',P*abs(A0(ratio)-C),width)
out('minG f0,fmax1,fmax2',*[a/(2*A.pi()*F0)*A(53)/75 for F0 in [f,A('1.561e9'),A('2.207e9')]])
# Yukawa widths. Each member of a doublet couples to one Higgs component.
for states in [1,2]:
    width=A('1e-8')**2*60000/(32*A.pi())*states
    time=A('6.582119569e-25')/width
    out('Higgs channels '+str(states)+' widthGeV tauSeconds',width,time)
    assert time<A('1e-9')
# if D or L fully thermal and decouple while relativistic
out('thermal increment from g*',*[A(4)/7*(A('10.75')/(A('106.75')+b))**(A(4)/3)
  for b in [A(0),A('10.5'),A('17.5'),A('31.5'),A('38.5'),A('59.5')]])
def box(j,n):
    r=abs(A(2)/3+2*j-C)
    return ((r-A('.04'))*(A('75.5')/76)**2/A(n).sqrt(),(r+A('.04'))*(A('75.5')/75)**2/A(n).sqrt())
def sep(a,b):
    low,high=sorted([a,b],key=lambda p:float(p[0]))
    return (high[0]-low[1])/(high[0]+low[1])
primary=list(product([0,1],[1,2]))
for p in primary:out('j,n '+str(p),*box(*p))
pairs=[sep(box(*p),box(*q)) for p,q in combinations(primary,2)]
out('primary worst fractional margin',min(pairs))
assert min(pairs)>0
overlaps=[]
for j,k in product(range(-6,7),repeat=2):
    u=box(j,1);v=box(k,2)
    if u[0]<v[1] and u[1]>v[0]:
        overlaps.append((j,k))
        out('overlap j1,j2 '+str((j,k)),*u,*v)
assert overlaps
