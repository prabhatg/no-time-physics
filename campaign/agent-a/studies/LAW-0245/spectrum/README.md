# Can finite measurements bound a mismatch between scalar cones?

[Design](plan.md) · [Exact scans](scan.py) · [Readings](scan.log) · [Exploratory optimization](extension.md) · [Solver](bound.py) · [Certificates](bound.log) · [Lean](Frame.lean)

**Compare the response at different frequencies and momenta with the same value of ω²−c²k².** For an unscreened common metric with scalar poles and constant reciprocal source couplings this response is constant. On a two-field benchmark, two such comparisons with certified 0.1% contrast tolerance limit the largest deficit in squared speed to .172937. Almost degenerate masses defeat that precision. A third calibrated temporal pole can make both comparisons exactly blind.

I received [the parent two-pole comparison](../../LAW-0244/speed.md) and the question of noisy discrimination. All examples here are synthetic. The oscillator matrices are specified hypotheses. There is no detected susceptibility at this precision.

## Observables and theorem

Normalize the mass matrix to identity by a constant change of fields. Let H and G be real symmetric positive definite temporal and spatial kinetic matrices for a translation invariant quadratic scalar action in 3+1 dimensions. Assume isotropy, a linear source and receiver in the same direction J, negligible dissipation, and subtraction of contact terms. Use coordinates

    x=(c k/ω₀)²,   a=(ω/ω₀)²−x,   D=H−G,   A=I−aH,
    Fₐ(x)=Jᵀ(A−xD)⁻¹J.

Here ω₀ is a calibrated angular frequency and k an angular wave number. A and A−xD must stay positive over the scan. The temporal response at x=0 supplies the reference. In the actual single-field unit-speed candidate H=G=1 and Fₐ=J²/(1−a). We test rivals in a larger class. The comparisons do not use the absolute gravitational gain when it is common within a scan.

Diagonalize C=A⁻¹ᐟ² D A⁻¹ᐟ². Write λⱼ for its eigenvalues and wⱼ for squared components of A⁻¹ᐟ²J. Then

    Fₐ(x)=Σ wⱼ/(1−xλⱼ),
    Fₐ(2s)−2Fₐ(s)+Fₐ(0) = Σ 2 wⱼ(sλⱼ)² / [(1−sλⱼ)(1−2sλⱼ)] ≥ 0.

Consequently a vanishing second difference at any positive step is equivalent to D A⁻¹J=0. This needs no speed cap. If |sλⱼ|≤b, a second difference bounded above by δ implies ‖A⁻¹ᐟ² D A⁻¹J‖²≤δ(1+b)(1+2b)/(2s²). A common background affine in x cancels. Higher-order backgrounds and frequency-dependent couplings remain confounders.

Now assume characteristic speeds no larger than c, equivalent to 0≤E=H⁻¹ᐟ² D H⁻¹ᐟ²<I. Squared speeds in light units are the eigenvalues of I−E. For measured contrasts 0≤Fₐ(x)/Fₐ(0)−1≤εₐ, the endpoint inequality gives

    x qₐᵀ E qₐ ≤ εₐ Fₐ(0),    qₐ = H¹ᐟ² A⁻¹ J.

Collect the qₐ as columns of Q. If Q has full row rank, the largest squared speed deficit obeys

    λ_max(E) ≤ Σ εₐ Fₐ(0) / [x σ_min(Q)²].

Indeed the summed left side is at least x times the contribution from a unit top eigenvector, which has squared projection through Qᵀ at least σ_min². For imperfectly calibrated Q, replace σ_min by max(0,σ_min(Q_est)−‖Q−Q_est‖₂) and bound the numerators upward. A zero denominator removes this guarantee. For distinct temporal eigenvalues with a nonzero projection of J on each, as many distinct a values as fields suffice for full rank. A linear dependence across rows would give a rational function Σ cᵢ/(1−aHᵢ) with that many zeros and numerator degree at most one less. Cancellation of all residues would force every cᵢ to vanish. Repeated poles or invisible components violate the premises.

## How sharp is the bound?

Use H=diag(1,h), J=(1,1), a=0 and 3/4 with x=1/5. For h=1/4 the frame gives 330.38 ε. The following tighter result uses the full response. Hold h,J and a fixed.

If E has largest eigenvalue t, replacing E by t times the associated unit projector decreases each Fₐ(x) or leaves it unchanged. This follows by positive matrix order under congruence and the reversed order of positive inverses. Each resulting contrast remains nonnegative. The worst feasible t can therefore be sought among rank-one deficits. Write D=t wwᵀ/d with w=(1,y)ᵀ and d=wᵀH⁻¹w. The exact contrast is

    t (wᵀA⁻¹J)² / [(5d−t wᵀA⁻¹w) Fₐ(0)].

The omitted vertical direction w=(0,1) is excluded at the quoted upper bounds by the a=0 comparison. [Z3](bound.py) searches real y with both rational constraints. Bisection locates candidates, then named SAT and UNSAT checks bracket the first two maxima. SymPy directly inverts the full response at every exhibited lower witness.

| h | Contrast ε | Feasible t | Upper bound |
|---:|---:|---:|---:|
| .25 | .001 | .172936 | .172937 |
| .25 | .0001 | .017493 | .017494 |
| .99 | .001 | .999999 | 1 |
| .99 | .0001 | .999999 | 1 |

The initial attempt to find a nontrivial upper bound for .99 failed. Those last upper limits are only strict positivity of G. Even the tighter setting permits a characteristic speed .001c. The two resolved temporal poles and calibrated coupling directions are important resources. A single known mode H=1 instead has contrast xt/(1−a−xt), giving t≤ε(1−a)/[x(1+ε)]. This single-mode formula presupposes its identification.

## Controls and a third-field attack

At a=0 even an entire continuum of momenta cannot see the rank-one D=.1(1,−1)(1,−1)ᵀ. Its squared speeds are 1 and 1/2. The a=3/4 endpoint contrast is .032747, breaking the ambiguity. The [parent permutation](../../LAW-0244/speed.md) has curvature contrast .011704 at a=0. A unit-speed control gives exactly zero for every contrast.

For H=diag(1,1/4,1/2) with J all ones, choose w orthogonal to J and (I−3H/4)⁻¹J. Set D=wwᵀ/(2wᵀH⁻¹w). Both full scans now agree exactly with the unit-speed theory of **the same three calibrated modes**. One squared speed is 1/2. The held-out a=.9, x=.08 contrast is .000249683. It fails the .001 separation target. It would pass a .0001 comparison with the null known precisely, or a two-sided distinction with error radii .0001 each. The extra temporal pole would be visible in spectroscopy, so this rival challenges using a fixed number of scans in arbitrarily large systems.

## What an apparatus must supply

At the parent 1.31335 THz gap, x=.2 means a spatial period about 510 μm and frequencies .58735 THz or 1.28010 THz. A possible drive in principle uses independently phased elements with transverse stress. The phase pattern in the second case sweeps faster than light and must be programmed locally in advance. A single slow acoustic wave cannot supply these kinematics. For propagation along z a conserved plane component with only Tₓₓ nonzero has nonzero trace and vanishing four-divergence, even at a=0. Real edges, actuators, energy supplies and supports would need a conserved stress model before making this idealization. A source-free classical Maxwell wave has zero trace. Electric pickup, material charge response and readout transfer have to be measured separately.

Use signed, phase-referenced amplitudes after background subtraction. Squared power alone loses sign. The response is a reciprocal Fourier component, unlike a raw force between finite plates. The [gap and torque uncertainties](../../LAW-0244/force/README.md) do not certify these contrasts. A gain multiplier 68·97/(13·524) at just the second setting hides the .032747 example exactly. A multiplier within 1% of unity cannot. If the true and measured normalized ratios differ by a multiplicative factor in [1−η,1+η], use ε≤(1+ε_measured)/(1−η)−1 as the certified upper tolerance. A frequency or momentum error that changes a by Δa produces a first-order false contrast Δa/(1−a) in a single unit mode. At a=.75 even .001 accuracy needs |Δa| below .00025 if this consumes the whole budget.

For illustration take per-preparation rms .01 in units of known zero-setting response, independent zero-mean errors, all preparations read and no drift. Two endpoint differences from four settings have combined root mean squared norm .02/√N with N readings per setting. A five-rms design at .001 needs 10,000 readings per setting, rising to one million at .0001. This is neither a confidence bound on systematic errors nor a demonstrated sensitivity. No present scalar source power, event yield or detector bandwidth is established. The [parent measurement budget](../../LAW-0243/readout/README.md) already warns that passive tags are scarce.

Temporal rates, spatial modulation and an independent light speed reference are inputs. Counts can estimate ratios after those calibrations. No absolute interval follows from causal order here. A fundamental metric yielding the same records remains possible.

Run `bash replay.sh` or `bash replay.sh --skip-lean` with the parent environment. [Lean](Frame.lean) checks eight scalar identities and inequalities underlying the proof. Five UNSAT and five SAT checks are logged separately from numerical search iterations. Finite-dimensional spectral reduction, operator monotonicity and the physical mapping are analytical. The direct rational and diagonalized evaluations agree to 10⁻¹² on the stated cases.
