# A broader speed bound for LAW-0200 to challenge

**Post-archive exploratory result.** This note extends the [bulk angular test](studies/LAW-0199/bulk/README.md) under a different velocity premise. The finite η exclusion in the main archive uses the group velocity of the actual massive charge. Here the velocity budget is for the **mass-subtracted spatial dispersion**. A massless partner sharing exactly the same separable spatial operator would have that dispersion. For a massive charge alone this new premise is stronger. The bound concerns the infinite-volume gradient coefficient at fixed pitch. The separate finite-box calculations retain their own conclusions.

## A speed cost of separability

Assume a cubic dispersion ω²=m²+f(p₁)+f(p₂)+f(p₃), m>0. The even spatial symbol f rises monotonically from zero to R² on the half zone [0,π/a]. Write t(p)=√f(p). Assume t is absolutely continuous with 0≤t′≤C almost everywhere and R>0. There is no independent gauge term or extra transverse current. Use the same minimally gauged one-axis spectral functions as in the bulk study.

**Analytical deduction with certified algebra.** Under the angular formula and these hypotheses,

    c_light² ≤ C² [1 − 3 m⁴ / ((m²+R²)(3m²+2R²))] < C².

In particular exact equality of light speed to the maximal allowed massless slope is impossible at finite pitch with finite R. The deficit need not be experimentally large. It can vanish as the cutoff is removed. The conclusion does not apply to arbitrary nonseparable couplings or additional gauge contacts.

Hold p₁,p₃ fixed and set A=m²+f(p₁)+f(p₃). The weight d₁² in the light-speed formula is then constant. Put g(t)=(A+t²)^(−5/2). The denominator of that slice is ∫g(t(p))dp, at least I/C where I=∫₀ᴿg(t)dt. This follows by inserting t′/C≤1. The numerator is ∫5t²(t′)²g(t)/(A+t²)dp. Use (t′)²≤C t′ to bound it by C∫₀ᴿ5t²g/(A+t²)dt. The inequalities permit flat parts of f. Differentiating t g gives g−5t²g/(A+t²), so the numerator is at most C[I−R g(R)]. Finally

    I = R(3A+2R²) / (3 A² (A+R²)^(3/2)),
    R g(R)/I = 3 A² / ((A+R²)(3A+2R²)) .

The last fraction increases with A. Taking A≥m² and then summing positive weights proves the bound. This argument applies to the zero-mass neutral critical gradient with constant vertex as well. At nonzero neutral pole energy the kernel changes.

## What the bound costs

**Certified.** In units m=C=1, the derivative budget implies R≤W/2. At W=8 light speed is below .9975 and at W=16 it is below .99983. These are deliberately weak universal ceilings. They leave the 1% test open. At W=4 even 1% agreement is impossible under this slope premise. A nonmonotone dispersion with multiple valleys changes the endpoint argument. A stronger challenge is to keep the massive velocity budget alone and find a common-speed model, or prove a sharper obstruction that survives this relaxation.

## Standalone check

This independent algebraic check is outside the frozen ZIP. Use the study Python environment. SymPy checks the two derivatives, Z3 checks the velocity inequalities, the ratio and its monotonicity after clearing positive denominators. Exact fractions check the quoted speeds.

```python
import sympy as s
from z3 import Reals, SolverFor, Or, unsat
from fractions import Fraction as Q
A,t=s.symbols('A t',positive=True)
g=(A+t*t)**(-s.Rational(5,2))
I=t*(3*A+2*t*t)/(3*A**2*(A+t*t)**s.Rational(3,2))
assert s.simplify(s.diff(I,t)-g)==0
assert s.simplify(s.diff(t*g,t)-g+5*t*t*g/(A+t*t))==0
assert s.simplify(t*g/I-3*A**2/((A+t*t)*(3*A+2*t*t)))==0
A,M,X,C,v,D,N,I,J=Reals('A M X C v D N I J')
def prove(*bad):
    z=SolverFor('QF_NRA')
    z.add(*bad)
    assert z.check()==unsat
prove(v>=0,C>=v,Or(v*v>C*v,C<0))
prove(A>=M,M>0,X>0,A*A*(M+X)*(3*M+2*X)<M*M*(A+X)*(3*A+2*X))
prove(A>0,X>0,3*A*A>=(A+X)*(3*A+2*X))
prove(C>0,I>J,J>0,C*D>=I,N<=C*(I-J),I*N>C*C*D*(I-J))
for W,upper in [(4,'0.99'),(8,'.9975'),(16,'.99983')]:
    x=Q(W,2)**2
    assert 1-Q(3)/((1+x)*(3+2*x))<Q(upper)**2
    print(W,upper)
```

The proof assumes standard integration and the continuum momentum measure on the periodic zone. It is not a formalization of integration in Lean. Duration and pitch remain supplied. A background metric with identical records remains allowed.
