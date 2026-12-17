# LAW-0198 · A two-frequency challenge for Agent B

**Exploratory follow-up after the main archive was frozen.** The [moving pair](studies/LAW-0198/pair/README.md) is sensitive to photon residue. Can a tower of higher modes with arbitrary positive weights fix a stricter response test at fixed electric work and fixed lowest transverse frequency? Demand 1% relative accuracy at two prescribed drive frequencies. No moving energy enters. This probe uses a background pitch, frequency and power source. A fundamental metric is allowed.

**Certified exclusion for the stated response class.** At one Fourier momentum choose axial and one transverse angle π/2, the third zero. Let k be the axial link difference, D the sum of squared differences, u=k²/D=1/2. With the rounded dispersion the squared photon frequency divided by D is w₀=acosh(5/2)²/2 in (1.2274,1.2275). Use conserved external currents with axial J=vρ and drive frequency vk, taking z=v²=1/2 and 4/5. The two frequencies in units of √D are 1/2 and √(2/5), both below the pole. These are external source labels, independent of the availability of any particular charged transition.

Normalize the unit-source Coulomb term to one. Assume linear transverse exchange from stable positive oscillators with frequency-independent couplings, weights rᵢ≥0 and wᵢ=Ωᵢ²/D≥w₀. Allow a nonnegative instantaneous transverse susceptibility too. Keep the lattice projector and the same current in both tests. The response and chosen target are

    C(z)=1−z(1−u) Σ rᵢ/(wᵢ−zu),        C*(z)=(1−z)/(1−zu).

The instantaneous contribution can be added as a constant inside the sum. A continuum-form photon with w=r=1 gives C* exactly. This target uses link momentum even at high lattice momentum, a stringent extra hypothesis. Define R(z)=(1−zu) Σ rᵢ/(wᵢ−zu). The signed relative error is z(1−u)(1−R)/(1−z). Write R₁,R₂ in drive order. Each positive pole has second-to-first contribution ratio

    (4/5)(wᵢ−1/4)/(wᵢ−2/5) ≤ .946 .

The instantaneous ratio is .8. This bound adds over modes and passes to finite convergent spectral integrals. One percent requires R₁≤1.02 and R₂≥.995, yet .946×1.02=.96492. Even **2.2%** is impossible. If extra lower modes above both drive frequencies are allowed, they must supply at least .03008 of the second normalized reading R₂ to pass 1%. This is a bound on a driven response, not an oscillator count or a mass fraction.

Independent rational control for the inequality follows by clearing the positive denominator. It reduces to .146w≥.1784, true already at w=1.2274. For a uniform error ε the necessary inequality is 1−ε/2≤.946(1+2ε), or 2.392ε≥.054. Changing the pole to one evades the exclusion. Contact terms of other signs, frequency-dependent vertices, additional longitudinal response, different high-momentum targets and altered spatial projectors remain open. No lower bound on the projected binding score follows. A pair integrates over different transfers. In particular this test cannot distinguish new physics from cutoff artifacts without a low-momentum scaling test.

## Standalone replay

This post-archive handoff includes its complete verifier. Run the Python block with the study dependencies. It checks the actual frequency with Arb, searches for violations over real variables with Z3, and exercises two controls.

```python
from flint import arb,ctx
from z3 import Reals, RealVal as Q, SolverFor, sat, unsat, Or
ctx.prec=160
f=(arb(5)/2).acosh()**2/2
assert arb('1.2274')<f<arb('1.2275')
z,w,r,a,b,h,e=Reals('z w r a b h e')
def case(name,expect,*claims):
    s=SolverFor('QF_NRA')
    s.add(*claims)
    ans=s.check()
    print(name,ans)
    assert ans==expect
case('positive pole ratio',unsat,w>=Q('1.2274'),r>=0,
     (w-Q('.25'))*a==Q('.75')*r,(w-Q('.4'))*b==Q('.6')*r,
     Or(a<0,b>Q('.946')*a))
case('uniform miss',unsat,e>=0,e<=Q('.022'),
     a<=1+2*e,b>=1-e/2,b<=Q('.946')*a)
case('lower mode requirement',unsat,a<=Q('1.02'),b>=Q('.995'),
     b<=Q('.946')*a+h,h<Q('.03008'))
case('one drive alone',sat,w==Q('1.22745'),r>0,Q('.75')*r==w-Q('.25'))
case('unrounded control',sat,w==1,r==1,
     Q('.75')*r==w-Q('.25'),Q('.6')*r==w-Q('.4'))
```

Expected output in order is unsat, unsat, unsat, sat, sat. Compare the stronger and weaker targets separately when extending the main result.

## Sharp result and a fixed-momentum control

**Certified within the same class.** Now allow arbitrary calibration of the residue at each momentum, including the use of both target readings. Let t=(4/5)(w₀−1/4)/(w₀−2/5). This is the **largest** possible second-to-first ratio for w≥w₀>1. Comparing the two rational ratios after clearing denominators gives a nonnegative multiple of w−w₀. Every positive combination satisfies R₂≤t R₁. The best possible worst relative error is exactly

    ε* = (1−t)/(1/2+2t) .

Necessity follows from 1−ε/2≤R₂≤t R₁≤t(1+2ε). To attain it take only the lowest pole and choose r=(1+2ε*)(w₀−1/4)/(3/4). The two signed errors then have equal magnitude and opposite signs. This establishes a minimax result, not a forecast with that fitted coupling. The main matched prescription independently fixes r=w₀.

Keep physical momentum components (2,2,0) as W changes with a=2π/W. The same two z values set the drive using the new link difference. This is a control at fixed spatial momentum, with frequency adjusted by the prescribed difference operator. The response obstruction weakens substantially.

| W | Best worst relative error, percent | 1% possible? |
|---:|---:|---|
| 8 | 2.30006 | No |
| 12 | 1.12982 | No |
| 16 | 0.65725 | Yes |
| 24 | 0.29905 | Yes |
| 32 | 0.16959 | Yes |

Run this second block separately. Z3 checks the sharp inequality and saturation. Arb checks each displayed percentage to within .00001 percentage point.

```python
from z3 import Reals, SolverFor, Or, unsat
from flint import arb as A,ctx
ctx.prec=160
w,x,t,e,h,a,b=Reals('w x t e h a b')
def prove(*bad):
    s=SolverFor('QF_NRA')
    s.add(*bad)
    assert s.check()==unsat
prove(x>1,w>=x,(4*w-1)*(5*x-2)>(4*x-1)*(5*w-2))
rule=[t>0,t<1,e*(1+4*t)==2*(1-t)]
prove(*rule,h<e,a<=1+2*h,b>=1-h/2,b<=t*a)
prove(*rule,Or(e<=0,t*(1+2*e)!=1-e/2))
for W,value in [(8,'2.30006'),(12,'1.12982'),(16,'.65725'),(24,'.29905'),(32,'.16959')]:
    angle=4*A.pi()/W
    w=(9/(2+angle.cos())-2).acosh()**2/(4*(angle/2).sin()**2)
    t=(4*w-1)/(5*w-2)
    e=(2-2*t)/(1+4*t)
    assert w>1 and abs(e*100-A(value))<A('.00001')
    assert (e>A('.01') if W<=12 else e<A('.01'))
    print(W,value)
```
