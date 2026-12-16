# Can a stress reading identify the radiating modes?

**Certified conditional result.** If the spectral gap and total residue are known, three exact spacelike readings determine this two-line model. At 1% resolution a positive model with **no pole at mass one** passes every spacelike test below and the inclusive magnetic emission comparison at every frequency. A resolved radiation measurement distinguishes the two under stronger detector assumptions.

[Plan](plan.md) · [Lean](Separation.lean) · [Algebra](guard.py) · [Exact rivals](exact.log) · [Uniform certificates](split.log) · [Detector follow-up](extension.md) · [Count bounds](detector.log) · [Equal waves and force](static.log)

## What is fixed?

The independent reviewer received the two-mode hypothesis, soft charge and magnetic functional before scoring. I used real positive spectral weights and an independently written evaluator. All readings here are synthetic. Use tree exchange in four dimensions, a flat background, mass unit one and ℏ=c=1. For a conserved source take independent Gaussian Stückelberg fields with squared masses t and current couplings e√w. The common e²=16π²/z₀ is fixed externally. It factors out of the ratios. The source may emit on demand only with an energy supply. A continuum of positive modes is also admitted in the uniqueness argument.

Strip e² and the polarization tensors. In the minimally coupled transverse channel, with Q and R squared spacelike momenta, write

    D(Q)   = ∫ dν(t)/(t+Q)
    C(Q,R) = ∫ dν(t)/[(t+Q)(t+R)]
    H(Q,R) = ∫ t dν(t)/[(t+Q)(t+R)].

The target has (t,w)=(1/4,1),(1,1/16). The metric is supplied. The masses, field normalization, independent current calibration and minimal metric coupling are assumptions. Neither duration nor length emerges here. A fundamental metric remains possible.

## Exact information

**Proved finite algebra, certified positive witnesses.** Since QC+H=D(R) and RC+H=D(Q), unequal-wave C and H at the nodes contain no extra information in this tensor ansatz. The same holds for their amputated versions C/[D(Q)D(R)] and H/[D(Q)D(R)]. At Q=1/4 and R=1, C=13/8 and H=17/40. Lean dependent checks the uniqueness implication in integer ticks. The real identities are exact.

Take the first n nodes from 0,1/4,1,4,16. The total residue, when imposed, is 17/16. It is an independent ultraviolet datum, the limit of QD(Q). The table gives the first n in this sequence that identify the spectrum in the absence of local source contacts. The last column is the change in D at the identifying node for an explicit rival fitting the first n−1 nodes and applicable priors.

| Allowed support | Total fixed | Required n | Rival relative change |
|---|---|---|---|
| t≥1/4 | yes | 3 | −1/665 |
| t≥1/4 | no | 4 | +1/337 |
| t>0 | yes | 4 | −7/11121 |
| t>0 | no | 5 | +2352/2726845 |

Set h=1 for t≥1/4, otherwise h=2. Integrate the nonnegative witness

    (4t−1)^h (t−1)² / ∏ᵢ(t+Qᵢ).

Its partial fractions use only the measured D values and, for the cases with known total, a constant. The target integral vanishes. For example, at h=1 with fixed total the combination is 4∫dν−4D(0)+(50/3)D(1/4)−(80/3)D(1). Thus every admissible positive measure has support only at 1/4 and 1. D(0) and D(1) fix the residues. Lean zeroSupport and twoWeights prove the finite implications. The extension to positive measures is analytical. The required integrals are finite when the stated D readings are finite.

**Constructive challenge.** [Exact arithmetic](exact.py) checks all four alternatives. The perturbation is proportional to ∏(Q−Qᵢ)/∏(Q+tⱼ) at the previously measured nodes, using interlaced poles so its negative residues occur only at existing target masses. Increase its magnitude until one old pole disappears. For t≥1/4 with unknown total, the three-node rival has (t,w)=(1/4,223/224),(1/2,9/320),(2,27/560). All three D and six ordered off-diagonal stress pairs match. **Exploratory** [equal-wave check](static.md) gives C(1/4,1/4)=97/24 versus 101/25. This derivative suffices as a fourth reading under the gap prior, using a repeated denominator in the witness. Equal-wave stress in this argument is a genuine additional measurement.

## A uniform finite-resolution counterexample

Leave the complete t=1/4 pole unchanged. Split the second line to t=1±δ, each with weight t/32. Both D(0) and the total residue are preserved. The shift from the original D is

    −δ² Q / [16(1+Q)((1+Q)²−δ²)].

**Missed forecast.** The original δ=1/4 passes the spacelike D and C comparisons, yet H fails. At Q=R→∞ the relative H shift tends to δ²/5 or 1.25%. The mass term is essential.

**Certified grid.** The largest passing δ=j/32 for j=1…23 is **7/32**. The two replacement squared masses are 25/32 and 39/32. Upper bounds below are rounded outwards. Each holds on the entire nonnegative quadrant including equal legs. The percentage compares the split response with the target.

| Observable | Upper relative error |
|---|---|
| D | .087802% |
| C | .109220% |
| H | .957032% |
| Amputated C | .074954% |
| Amputated H | .957032% |

[Exact polynomial verifier](split.py) scales the masses and Q,R by 32 and residues by 1024. For each split-to-target ratio write the result as N/P. The denominator has positive coefficients. For x,y≥0, the maximum of |Nᵢⱼ−Pᵢⱼ|/Pᵢⱼ bounds |N/P−1|. The support of the monomials is checked exactly. Every larger split fails by the large-momentum H limit. These are separate component bounds, with no claimed relative control on a small cancellation between tensor components. The 1% test does not exploit repeated high-precision estimates or correlations between errors.

**Exploratory force comparison.** The common static attractive force magnitude in units e²/(4πL²) is Σ w(1+√t L)exp(−√t L) at separation L. The split changes this by −.04330%, −.05377% and −.000985% at L=1,2,4. External supports and stationary sources are assumed. The [interval check](static.py) also includes the exact three-node rival.

## How a real line measurement changes the comparison

**Certified under the recoil-free point dipole reduction.** Divide out the common charge and transition factors. The inclusive response is G(ω²)=Σw(ω²−t)₊^(3/2). The on-shell phase space and the squared magnetic vertex each matter. For δ=7/32 the relative changes at ω=15/16,1,17/16,5/4,3/2,2 are respectively +.14939%, +.38457%, +.25541%, −.11977%, −.13733% and −.09386%. The failed δ=1/4 control is retained.

**Exploratory uniform certificate.** For ω>1/2 divide by (ω²−1/4)^(3/2) and set x=1/(ω²−1/4). Each term becomes w[1−(t−1/4)x]₊^(3/2). All terms decrease weakly. For x≥32/17 only the light mode contributes. On the remaining interval, bound the two sums separately at both endpoints of 2048 equal cells. [Arb](detector.py) gives **relative error below .396341% at every ω>1/2**. Both spectra are silent at and below threshold. This uniform result concerns the given functional. A physical dipole with unknown form factor at arbitrarily high energy is outside the claim.

**Resolved channel.** Supply a common selector with acceptance K(t)=1/[1+10⁴(t−1)²]. It needs energy and momentum calibration, e.g. reconstruction of t=ω²−|k|² with resolution in t of order .01. The unweighted-by-phase-space spectral integral ∫K dν drops to 60792/12367667 of its original value. This integral alone is not an emitted count.

For a physical counting model, **exploratory** at ω=1.25 include the magnetic phase space in the numerator and denominator. Conditional on one independently heralded emitted quantum, the detection probability is

    Pr(click | one emission) = Σ w K(t)(ω²−t)₊^(3/2) / G(ω²).

The probabilities are .01740785917 for the target and .000208373545 for the split. For 318 independent emissions, choose the target if at least two click. The target miss probability is .02491527 and the false target probability is .00209474, rounded up. This is the smallest N for upper-tail integer thresholds with both errors ≤.025. Direct Arb binomial tails exclude smaller counts and thresholds through 12. Higher thresholds reject the target even more often. Every non-click enters the denominator. The budget requires 318 emitted quanta with energy 397.5 in these units plus preparation, reset, herald, spectral selection and support costs. No finite time to achieve this count or energy-free herald is implied. This is not a bound per attempted excitation. Unrecognized efficiency on the target as low as .0119701 relative to the split can reproduce the same acceptance. A measurement of emitted energy alone at fixed gap would not resolve the two species.

## Extra local metric response

**Certified tensor algebra, illustrative local source term.** Flat data cannot fix a conserved curvature coupling. In four Euclidean dimensions let q=k−p, P=q²I−qqᵀ, S=kpᵀ+pkᵀ and U=PSP−P tr(PS)/3. Then qᵀU=0 and tr U=0. The [symbolic check](guard.py) tests a generic symmetric tensor, and the general statement follows from P²=q²P and tr P=3q². In the projected conserved-current channel add to the metric vertex

    U (q²−1/4)(q²−1)(q²−5/4)/1000.

The term is local at linear order, invariant under linearized metric gauge shifts, and zero in the flat action. It leaves the three orthogonal off-diagonal calibrations unchanged. For orthogonal k,p in the transverse setup, take n along Rk+Qp and l perpendicular to k,p and the polarization. Contraction with nnᵀ−llᵀ multiplies the minimal C tensor structure by an extra (Q+R)² before the polynomial. The resulting relative shift at Q=1,R=4 is 4845/529. This large arbitrary shift illustrates freedom, with no high-energy stability guarantee. Separated-current insertions can eliminate this coincident-current contact. It is not a modification of a propagating pole. A full covariant nonlinear completion has not been assumed. Fixing the local source coupling independently is necessary for this particular prediction.

Run `bash replay.sh` with the parent dependencies. The formal checks cover the named algebra, rational witnesses and interval scores. Physical preparation, universality of the stress coupling and exact flat-space spectral laws are assumptions.
