# Can matrix mixing replace a physical Maxwell term?

[Initial challenge](plan.md) · [Endpoint extension](extension.md) · [Finite readings](shape.md) · [Lean](Probe.lean) · [Z3 and symbolic algebra](check.py) · [Scores](score.log) · [Replay](replay.sh)

**Independent attack.** The point-probe obstruction holds in any dimension under a common trial-direction hypothesis. A topological derivative coupling evades a statement phrased only in terms of vanishing diagonal susceptibilities. The resulting model still contains a physical Maxwell sector. Even a continuum of the simple topological channels fails to reproduce the projected answer if every channel uses the same scalar spectral shape. This last restriction matters.

## Scope of the positive quadratic argument

For positive spacelike momentum squared Q, let K_Q be the gauge-fixed transverse quadratic form, j a fixed linear functional and D the diagonal current response. In a real positive Gaussian model, completing the square gives

    QD = sup_v { 2 j(v) − K_Q[v]/Q }.

The same comparison works for Hermitian forms with real part of j. An unbounded supremum already fails the finite test. A single admissible direction v with j(v)=1 and K_Q[v]/Q→0 gives QD→∞ by testing rv for every real r. No exchange of limits, matrix inversion, spectral gap or uniformity in field label is needed. This covers infinite field spaces with this common trial, including a common massless direction of finite soft kinetic weight. A finite mass penalty disappears on division by Q. A positive induced kernel ∫t/(Q+t) dw_v with finite measure and finite t goes to zero by dominated convergence. Entrywise limits on a basis suffice when the trial can be taken in the finite span. An unbounded functional or a moving constrained domain requires checking the trial separately.

For bounded QD≤H, optimizing in r instead gives |j_Q(v)|²≤H K_Q[v]/Q. This quantifies how a changing vertex would have to decay. A fixed finite polynomial in Q projecting nontrivially on that direction cannot decay. Derivative mixing that preserves the hypotheses cannot help. Cross responses evade this inequality on their own. Two uncoupled components can have zero transfer and diverging diagonal responses [certified](check.log). Local current counterterms and momentum-dependent constraints are outside the stated supremum. [PointProbe.divergence and necessary](Probe.lean) prove the limit and optimization under the variational hypothesis.

## An explicit rival with a Lorentzian derivative coupling

Take a one-form A, a two-form B, plus a real topological term λ∫B∧dA in Lorentzian signature. Use conventional positive energies. In Euclidean signature the coupling is imaginary. On a paired transverse polarization with p=√Q the quadratic matrix has diagonal Q K_A and M+Q K_B and off-diagonal iλp in real mode coordinates. M is a **squared mass**. Integration gives

    χ=1/(QD)=K_A+λ²/(M+Q K_B).

The imaginary coupling invalidates the positive variational comparison on the unreduced block. For instance K_A=1/[2(Q+1)], K_B=2/(Q+2), M=2 and λ=1 give D=1/Q+3/(Q+4). Both kinetic functions vanish at infinity, both are nonzero at zero. The two physical residues are positive. [Lean](Probe.lean) verifies this example. The reciprocal of the bare BF contribution is just (M+Q K_B)/λ².

**Local completion and stress.** For each atom b u/(Q+u) of K_A use b(|dC|²+u|C−A|²)/2 with one-form C transforming like A. For each atom v t/(Q+t) of K_B use v(|dE|²+t|E−B|²)/2 with a massive two-form E. Add M|B|²/2. Here norms are Euclidean p-form norms, including 1/p!, and the current couples to A. Eliminating C and E gives the matrix above. Alternatively eliminate algebraic B first. Writing sᵢ=vᵢtᵢ and S=M+Σsᵢ leaves

- Maxwell coefficient λ²/S for A.
- Positive two-form mass quadratic Σsᵢ|Eᵢ|²−|ΣsᵢEᵢ|²/S and the original kinetic energies.
- Topological mixing with coefficients λsᵢ/S.

The mass form is the minimum over B of a sum of nonnegative squares [proved component bound](Probe.lean). In Lorentzian signature the metric-independent topological term supplies no Hilbert stress. The standard Maxwell, p-form kinetic and mass terms have nonnegative energy density, each a sum of electric, magnetic and mass squares in an orthonormal frame. The topological coupling changes constraints and canonical momenta. This is a local positive-energy quadratic model with explicit oscillator inputs. It does not generate these oscillators from matter loops. [Exact inverse](check.py) independently checks both elimination orders for one link of each type.

**Matching all momenta.** Let D_P=1/Q+R from [LAW-0210](../../LAW-0210/action.md), R=∫dν(t)/(Q+t), L=R(0)>0, W=1+∫dν. Take K_A=0, λ²=M and K_B=M R. This reproduces D_P exactly [PointProbe.bf](Probe.lean), including cuts, poles and the same instantaneous binding. The normalization K_B(0)=1 gives √M=80.35850441 m_e=41.06311143 MeV. This is a normalization scale with no requirement of a pole there. The link continuum gives S=MW and explicit Maxwell coefficient 1/W=.0057316111 after reduction. Even setting K_B to zero retains a Maxwell term from λ and M. Thus the dual representation fits by stipulating the required susceptibility and a first-order Maxwell sector. It does not solve the microscopic induction problem, establish the same stress budget for extra fields, or predict a new particle.

## Can the two-form use the original scalar kinetic function?

[Independent interval reduction](score.py) shares the parent's fitted k=5 rows. Integrate each row via y=√(1−a/t) and a difference of two atanh primitives, with a small argument expansion and a two-moment large-Q enclosure. Check against the shared routines. Write τ=⟨t⟩, X=⟨t/(Q+t)⟩ and L=⟨1/t⟩−1/τ. For K_B=X, K_A=0, λ²=M the predicted slope of QD at zero is 1/M, the high limit is 1+τ/M.

| Choice | High limit | QD at Q=.25 | QD at Q=1 | QD at Q=4 |
|---|---:|---:|---:|---:|
| Projected target | 174.4710 | 51.128 | 84.857 | 124.594 |
| Match L | 6.89234×10³⁹ | 1.21113×10³⁹ | 2.33929×10³⁹ | 4.02016×10³⁹ |
| Match W | 174.4710 | 31.482 | 59.877 | 102.182 |
| Match both with a mass rescaling | 174.4710 | 174.471 | 174.471 | 174.471 |

Matching L violates the previous spinless stability threshold by a factor 3.95023×10³⁷. Matching W supplies only 2.51687×10⁻³⁸ of L. Replacing X(Q) by X(Q/s), s=(W−1)/(Lτ), matches both by multiplying every mass by 1.58646×10⁻¹⁹. All three alternatives pass the 1% gate on QD at Q=m_e² and fail at all three tower momenta. The gates are fractional errors relative to the projected target. A hard reading requires externally calibrated momentum and a calibrated probe.

## Stronger challenge with arbitrarily many channels

Allow the normalized inverse to be

    χ = aX + ∫ db(r)/(1+r y),     y=QX,    a+∫db=1,    a,r,db≥0.

This also covers finite positive mass and kinetic matrices of independent two-form channels sharing X, by diagonalization after whitening the positive mass matrix. A single BF term of share 1−a has W=(1+rτ)/(1−a) and slope a⟨1/t⟩+(1−a)r. The initial attempt to exclude it with two 1% endpoint readings alone failed. For example 1−a=1/174 and r=0 pass both. Adding Q=.25 excludes a simultaneous 1% fit. A pure 1% fit requires W≤177. This implies (1−a)≥(1+rτ)/177, while the slope test forces a near one. Thus χ≥aX+1/177 at every finite Q. At .25 the lower bound already exceeds the allowed inverse. See [guards](slopes.py).

Each reciprocal term is convex in y [PointProbe.reciprocalChord](Probe.lean). X itself is convex in y. Indeed dX/dy is minus the average of 1/t with weights proportional to t²/(Q+t)² dw. Raising Q tilts these weights by an increasing function of t, reducing the average of 1/t by the opposite ordering of the two functions. The resulting derivative is nondecreasing. Therefore **the full χ must be convex in y**. This statement assumes a common shape and constant shares. Independent spectral functions or derivative vertices require separate tests.

Set n=⟨t²⟩, p=⟨t³⟩, f=⟨t⁴⟩ and δ=1−y/τ. The projected χ is X/δ. Inverting y=τ−n/Q+p/Q²−f/Q³+… for the compact spectrum gives

    χ/(τ²/n)=1+(d−1)δ+(2d²−τ² f/n³−d)δ²+O(δ³),    d=τp/n².

The pure BF first derivative test passes. With a=0 the linear coefficient is ≤1−χ(∞) by averaging u(1−u) at u=1/(1+rτ) and dividing by the mean u. Its measured model value .814737 is below .994268. But the [second coefficient](uv.log) is −.23801126. This violates convexity even allowing direct X. The argument uses fixed spectra at unbounded momenta.

**Finite discriminator.** For x<y<z in the y variable form the chord h through the two outer target inverses. If the middle target inverse is c, matching all three QD values to fractional error ε requires c/(1+ε)≤h/(1−ε), hence ε≥(c−h)/(c+h). The [frozen grid](chords.log) does not exclude 1%. A positive result at 64,256,∞ motivated the exploratory finite triple Q=64,256,1024. This gives a lower bound of 39.51 ppm, or 31.69 ppm allowing independently bounded 10 ppm horizontal errors in y with the target QD fixed. Moving both outer positions right and the middle left maximizes h for decreasing target inverses. A zero in the uncertain column means the intervals can overlap. This diagnostic assumes access to separate X and D measurements far above the nominal Planck scale. It is not an observational exclusion.

**Scope.** All statements beyond the named Lean lemmas, exact solver identities and interval scores are analytical. Neither duration nor distance emerges. The metric, source clocks, energy and length conversion are external, and a fundamental metric remains admissible. Run bash replay.sh with the parent Mathlib and Python setup.
