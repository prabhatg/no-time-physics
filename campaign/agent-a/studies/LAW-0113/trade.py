"""Integer-only envelope-independent upper bounds. x is the phase in radians."""
from fractions import Fraction as F
from math import isqrt,comb
from decimal import Decimal as D
# 0 < theta < .005. Rational outward bounds, including the geometric constants.
r=lambda n,m:F(n,m)
def bracket(z):
    scale=10**18
    a=isqrt(z.numerator*scale**2//z.denominator)
    return F(a,scale),F(a+1,scale)
al,ah=bracket(1-r(19,40))
lo,hi=4*(1-ah)+r(6,1000),4*(1-al)+r(6,1000)
s2=lambda a:1-(a-a*a/8)/5
gaplo=bracket(s2(hi))[0]-bracket(s2(lo+r(1,50)))[1]
gaphi=bracket(s2(lo))[1]-bracket(s2(hi+r(1,50)))[0]
nlo,nhi=bracket(r(74,100))
# pi in (3.14159,3.14160), verified with arctan identity.
def series(x,N):return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(N))
pl=16*series(F(1,5),10)-4*series(F(1,239),5)
ph=16*series(F(1,5),11)-4*series(F(1,239),4)
a=gaplo*F(151,190)*pl/nhi
b=gaphi*F(151,190)*ph/nlo
assert 0<a<b<F(1,200)
assert 1-F(8,25)**2/6>F(982,1000)
assert (1-F(16,40000))**2>F(999,1000)
assert F(999,1000)*F(982,1000)**2>F(96,100)
print('theta bounds',float(a),float(b))
# If 1-C <= q times the real visibility loss, then
# |r_d|^2 (128q + .96 d^2) <= 128q. Upper round at one part in a million.
f=open('trade.csv','w')
print('distance,multiplicity,tenthPPM,wholePPM',file=f)
sums=[0,0]
for d in range(129):
    count=comb(256,128+d)*(1 if d==0 else 2)
    upper=[]
    for j,q in enumerate((F(1,10),F(1))):
        z=(128*q)/(128*q+F(96,100)*d*d)
        p=isqrt(10**12*z.numerator//z.denominator)
        if p*p*z.denominator<10**12*z.numerator:p+=1
        assert p*p*z.denominator>=10**12*z.numerator
        sums[j]+=p*count
        upper.append(p)
    print(d,count,*upper,sep=',',file=f)
f.close()
for a in sums:
    print('bound',a,'/',10**6*4**128,'=',float(F(a,10**6*4**128)))
import csv
data=list(csv.DictReader(open('trade.csv')))
with open('Bound.lean','w') as h:
    print('''import Std
namespace Bound
set_option maxRecDepth 20000
set_option maxHeartbeats 5000000
def fac : Nat → Nat | 0 => 1 | n+1 => (n+1)*fac n
def mult (d : Nat) : Nat :=
  (if d = 0 then 1 else 2) * (fac 256 / (fac (128+d) * fac (128-d)))
-- q=10 or 1 is the denominator of the allowed loss fraction
def upper (v : List Nat) (q target : Nat) : Bool :=
  let I := List.range 129
  let test := I.all (fun d => decide (v[d]! * v[d]! * (12800 + 96*q*d*d) ≥ 12800*1000000*1000000))
  let mass := (I.map fun d => mult d).sum
  let budget := (I.map fun d => v[d]! * mult d).sum
  test && decide (mass=4^128) && decide (budget < target*4^128)
''',file=h)
    for name,k,val in [('tenth',10,589423),('whole',1,863443)]:
        print('def '+name+' : List Nat := ['+','.join(z[name+'PPM'] for z in data)+']',file=h)
        print('theorem '+name+'OK : upper '+name+' '+str(k)+' '+str(val)+' = true := by decide +kernel',file=h)
        print('#print axioms '+name+'OK',file=h)
    print('end Bound',file=h)
