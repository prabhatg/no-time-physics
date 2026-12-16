# Can one loop give both Newton normalization and the finite shear signal?

[Agent B #478](https://github.com/prabhatg/no-time-physics/pull/478) item 2 · [Freeze](plan.md) · [Subsequent extension](extension.md) · [Lean](Shear.lean) · [Certificate](check.py) · [Intervals](check.log)

**Decision.** A single improved five-mass heat trace gives both historical numbers. Reinterpreting the later 91-group moments as its spectrum fails in two different ways. As a compact stress response the predicted signal is too large. As positive minimally coupled scalar replicas inducing gravity at proper-time cutoff one, the signal is too small **for every choice of their masses and multiplicities**. The test identifies tower units across models and excludes additional contacts above the slope. These are internal compatibility tests in an external four-dimensional metric. Neither lengths nor durations emerge here. A fundamental metric remains possible.

**Scope.** P means proved in Lean, C certified by exact arithmetic, Arb/Acb or Z3. Continuum reductions below are analytical assumptions and derivations, outside Lean except where marked P. The results concern the spacelike transverse traceless response around flat space with Euclidean continuation. Exact de Sitter is conformally flat, so its scalar propagation shift alone cannot measure a squared Weyl term.

## Recover the target before comparing spectra

Use [LAW-0203](../../LAW-0203/stress/README.md) with squared masses x, proper time τ≥h, Q=k², a=v(1−v), z=(1−2v)². The heat trace for 8π²A(Q) integrates

    [S z + D(1−2z)] exp(−τaQ) − 2 S ξ

against dv exp(−τx)dτ/τ² on 0≤v≤1 for S complex scalars and D Dirac fields. Write J₂(x)=∫ₕ^∞ exp(−τx)dτ/τ². **P** soft and slope integrate the constant and linear terms in τQ over v. The induced B=8π²A(0) is Σ d J₂/3 with d=(1−6ξ)S+D. The coefficient of Q log(1/h) is −Σ(S+3D)/30. **C** a nonempty positive spectrum fixes its sign. In the Euclidean action −R/(16πG), unreduced M_P²=1/G=B/(2π) and reduced M̄²=B/(16π²). [LAW-0221](../../LAW-0221/swap.md) uses the latter in −M̄²R/2.

**C** For x=(1/2,1,2,4,8), S=(64,0,84,0,2), D=(0,64,0,11,0), scalar ξ=(23/96,131/504,1/6) on the three occupied rows, Σ d=Σ dx=0. As h→0 the two divergent terms drop out and Σ d x log x=8 log 2. Thus B=1.84839248149 and the logarithmic coefficient is −12.5. Common ξ=1/4 keeps both cancellations and changes 3B to −4 log 2 with identical logarithmic coefficient. The free vacuum cancellations of S−2D through x² and x² log x also survive. This construction uses chosen improvements.

For X=A/A(0) take p(k)=X(4Q)−4X(Q)+3. **C** adding an affine term to A cancels from the second difference before normalization. A change to B still matters. At fixed x the slope-subtracted proper-time integral in the h→0 limit is (x+aQ)log(1+aQ/x)−aQ, obtained by differentiating twice in aQ. **C** direct complex-ball integration and an independent alternating expansion through degree 80 give p(.5)=.44392331348164 rounded. The [coefficient formula](../../LAW-0204/spectral.md) bounds the tail by term 81 since the successive absolute ratio is below one for x≥1/2, Q≤1. This number samples thresholds. A local Weyl-squared counterterm contributes only a slope here. Its ultraviolet logarithmic coefficient alone cannot determine p.

## Interpretation 1 · Compact stress response

Use [LAW-0217](../../LAW-0217/mass.md) with B fixed, dμ=dS/B a probability on [0,1], Mⱼ=∫tʲdμ and H=M₁−∫t²/(t+Q)dμ. Then X=H/Q=∫t/(t+Q)dμ. The paired kernel is 12Q²/[(t+Q)(t+4Q)] and at k=.5 it becomes f(t)=3/(1+5t+4t²). **P** paired, tangent and moment prove the identity at .5 and ∫f≥f(M₁) for any integrable nonnegative spectrum of unit mass. **C** Z3 checks the general identity. The 91-group intervals copied from LAW-0221 and the [moment recurrence](../../LAW-0218/spectrum/moments.py) give M₁≈.1471601042. The resulting floor is 1.64615836. The full response is 1.99429458±.000000006, 4.49243 times the old value. The frozen 1% relative compatibility gate fails already at M₁. This differs from the historical minimax 1% Einstein gate p=.05. Compact support removes the high-t tail that generates the UV logarithm.

**C under quadrature reduction.** For either endpoint e of [0,L], use the monic cubic P orthogonal to degrees 0…2 under |t−e|dμ. Its three roots and e support positive quadrature exact through degree six. Divide each polynomial by (t−e)P and integrate the cubic remainder, since the quotient is orthogonal. Arb checks invertibility, disjoint sign changes and strictly positive weights. For W=(t−e)P² the polynomial [1−W(t)/W(−q)]/(t+q) has degree six. Subtract the formulas at q=1/4 and 1 to interpolate f. The error is

    W(t) [1/((t+1/4) W(−1/4)) − 1/((t+1) W(−1))].

The bracket is negative since all roots are nonnegative. Thus e=L gives the minimum, e=0 the maximum, attained over all positive measures sharing M₀…M₆. **C** for L=1 the entire range lies in [1.99125,1.99732]. The upper extremizer includes an atom at zero and is only an outer bound if X(0+)=1 is required.

**C** Preserve the photon dt/(3B) exactly. Replace only the remaining measure by the e=L=.127 rule, bounding all its original support. This keeps every moment through six and lowers p by 3.65 to 5.53 times 10⁻⁷. To avoid cancellation use ∫(L−t)P²=∫(L−t)t³P determined through M₇ and bound each denominator by its endpoints. This rival need not be a free-particle spectrum. As a separate post-score control, removing all 91 group cutoffs yields density Σβ³/6, β²=1−4x/t above each threshold. Even omitting the photon, the UV slope is −91/6 and t≥1 alone contributes at least 91(1−.127)^(3/2) log(8/5)/(6B)>3.145 at fixed B.

## Interpretation 2 · Scalar determinants

In the [replica model](../../LAW-0221/swap.md) dν=t²dμ is instead a multiplicity of complex fields of squared mass t. At ξ=0 and h=1, J₂≤1 gives induced B≤M₂/3, only 1.174% of target or less. Its formal h→0 logarithmic coefficient is −M₂/30≈−.00216822. **C** rescaling to match −12.5 would require total weight 375. For t≤1 the interval 1≤τ≤2 gives J₂≥exp(−2)/2, forcing B≥8.458 at h=1. This compares UV coefficients across cutoff families.

**Extension, P and C under the heat trace.** Keep h=1 and let the mass distribution be arbitrary, with positive finite induced B and no independent Einstein term. For each mass the numerator of p(.5) integrates

    F(τ)=∫₀¹ z [r⁴−4r+3] dv,    r=exp(−τa/4).

**P** decrease implies F≥0 and increasing for τ≥0. Extend it by zero for negative τ. The base probability is dτ/τ² on [1,∞). The mass weight exp(−τx) decreases, so **P** tilt bounds the normalized weighted mean of F by its massless mean, by integrating a pointwise covariance inequality twice. Extending the latter integral to τ>0 increases the bound. Integration by parts gives ∫₀^∞(r⁴−4r+3)dτ/τ² = a log 4, since the remaining exponential difference divided by τ integrates to log 4 for a>0. **P** slope gives ∫za=1/30. Thus with external B the unscaled replica signal is at most M₂ log(4)/(30B)≈.00162617. If B is induced, each scalar has denominator J₂/3. Averaging the bound over any positive mixture gives

    p(.5) ≤ log(4)/10 = .1386294361… < .313 × .44392331348.   (C)

Changes to the cutoff, nonminimal couplings, spin, independent gravity terms or the relation between tower units can evade this test. A common microscopic action supplying the loop multiplicities, regulator and order response is still missing.

Run `bash replay.sh` with the parent Lean environment and Python dependencies. The script verifies the frozen inputs and both logs.
