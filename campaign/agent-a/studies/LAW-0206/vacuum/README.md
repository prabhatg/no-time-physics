# What do two radiating vector fields cost?

**Certified conditional prediction.** Count the two real massive vector fields as quantum matter. With a minimal free completion that preserves the old flat vacuum, soft Newton coefficient and magnetic logarithm, their extra gravitational shear is determined by the same function as one Dirac vacuum polarization. At fixed k=.25 the paired shear criterion then requires **μ≥.24293855** in tower mass units. A second neutral completion matches all these calibrations and the tree-level radiation spectrum but reverses the pass at μ=.25.

This is a physical audit within Agent A. The [forecast](plan.md) preceded the [primary scores](data.log). The mass threshold and competing completion are [exploratory](extension.md). The model uses a supplied smooth metric, Euclidean spacelike probes of Lorentzian response, ℏ=c=1, prescribed masses, couplings and the [prior tower](../../LAW-0203/stress/README.md). It measures no duration or distance independently. A fundamental metric remains allowed. No material data were taken.

## Source, kinetic energy and positivity

Take two canonical Abelian fields Vᵢ with real Stückelberg scalars φᵢ. Their Euclidean terms are Fᵢ²/4+(mᵢVᵢ−dφᵢ)²/2 with m=(μ,1), minimally coupled to the metric. Couple one conserved vector current of a mass-one tower Dirac field to e w·V with w=(1,1/4). A gauge variation dαᵢ of Vᵢ is accompanied by mᵢαᵢ of φᵢ. The conserved current sees only the transverse lines. Set e²=16π²/z₀=.4996981043 from [the old Λ=4 soft calibration](../../LAW-0205/action.md). At Q=k²≥0 the tree exchange divided by e² is

    D(Q)=wᵀ diag(Q+μ²,Q+1)⁻¹ w=1/(Q+μ²)+1/[16(Q+1)].

Both residues are positive. The kinetic matrix is supplied. Even if every old charged field couples along w, loop induction along that same direction has rank one. In canonical units the contribution is wwᵀ times the retained electric coefficient divided by z₀. The [old upper bound](../../LAW-0205/rival/README.md) under a nonamplifying common channel filter gives at most (17/16)×.06602445543 of the eigenvalue along w, **7.01510%**, and zero along (1,−4). At least 92.9849% and 100% respectively remain independent. This is an optimistic bound ignoring the new stress cost. The old one-direction 6.60245% bound itself is unchanged. The [Lean and real algebra](algebra.py) do not rederive the earlier spectral optimization.

Use the [old magnetic convention](../../LAW-0204/photon/README.md) with external field coupled to the original unit charge. Abelian vectors and neutral compensators add zero to the free magnetic log, keeping (150+4×75)/6=75. If all tower charges see the same potential e w·V, the log refers to that combination, with matrix 75 wwᵀ after removing e². If only the selected Dirac current couples to these radiating modes, its own coefficient is 2/3 and the old full 75 applies to the original background only. Adding a *new* charged Dirac field atop the tower would raise that background coefficient to 454/6 and upset the vacuum moments. Mass terms of the vector fields are separate from this local kinetic logarithm.

## Vacuum bookkeeping

**Analytical determinant reduction, proved cancellation algebra.** In covariant unit gauge a real vector contributes one half of the one-form log determinant, its Stückelberg scalar contributes one half of the scalar log determinant and its complex ghost subtracts one scalar log determinant, with equal mass. Hence the net result is half the one-form minus half the scalar. At zero field there are three physical modes. For the curvature coefficient in R/6 units, the one-form Laplacian contains the Ricci endomorphism, giving 4−6. Subtracting the scalar and dividing by two gives −3/2. In [the prior convention](../../LAW-0203/stress/README.md), each vector therefore adds (c,d)=(3/2,−3/2) to flat and Newton weights, independent of its residue. At μ=.5 the changes in Σc, Σcx, Σcx² for x=m² are 3, 1.875, 1.59375. The log moment changes as well. Reducing e cannot fix this free vacuum.

Add n neutral real minimal scalars and f neutral four-component Dirac fields at each vector mass. Flat and Newton cancellation impose 3+n−4f=0 and −3+n+2f=0. [Lean](Modes.lean) gives n=f=1. The cancellation holds separately for each common mass shift, so all four prior flat moments and both divergent Newton moments are unchanged, and 6π/G stays 8 log 2. Every common proper-time filter preserves those cancellations. This does not select the counterterms of general interacting matter or protect the degeneracies against loops.

## A cross-check between the charged loop and gravity

Let t be timelike invariant mass squared, r=x/t and β=√(1−4r) above threshold. All cuts below vanish below threshold. The [single-Dirac current and spin-two densities](../../LAW-0205/action.md) and the real scalar shear density are

    J_D=2β(3−β²)/3,    T_D=β³(5−2β²)/30,    T_R=β⁵/60.

**Certified polarization sum.** Work at pair energy two in the center-of-mass frame, signature (+−−−), momenta p,q=(1,0,0,±β). Sum two unit transverse vectors and a longitudinal polarization (β,0,0,±1)/√(1−β²) for each leg. With polarizations a,b put U=p∧a, V=q∧b, C=UηVᵀ. The pair stress insertion is

    M=C+Cᵀ+(1−β²)(abᵀ+baᵀ)−η[tr(Cη)/2+(1−β²)a·b].

[Exact code](algebra.py) checks (p+q)·M=0 on all nine pairs. On the spatial block N use tr(N²)−tr(N)²/3. Relative to the real scalar derivative vertex pqᵀ+qpᵀ the summed squared amplitude ratio is (13+56r+48r²)/β⁴. The phase space and identical-particle factors agree. Thus

    T_V=β(13+56r+48r²)/60,      T_V+T_R+T_D=J_D/4.

The high-energy magnitude of the shear log increases by 1/3 per completed mass, from 25/2 to 79/6 in the old convention. A positive stress cut alone does not establish a positive all-scale dynamical gravitational propagator. The unattenuated total weight still diverges in the LAW-0205 kinetic budget.

**Derived transfer.** Write B=8 log(2)/3 and use the once-subtracted Dirac function in 16π² units

    Π(Q)=∫₀¹ 8v(1−v) log[1+Qv(1−v)] dv
        =∫₄^∞ J_D(t,1) Q/[t(t+Q)] dt.

The equality follows by integrating over t from 1/[v(1−v)] and exchanging the order. The prior slope-free paired observable is p=12Q²∫ T(t) dt/[(t+Q)(t+4Q)]/B. Substituting the identity gives

    Δp = Q/B Σ_{m=μ,1} [Π(4Q/m²)−Π(Q/m²)].

No electromagnetic charge for the neutral companions is required. The same dimensionless shape is evaluated at two masses. This relation assumes mass degeneracy and minimal free stress. The [interval evaluator](score.py) independently integrates the polarized stress density in β and the logarithm in v. The intervals overlap with absolute difference below 10⁻¹⁸.

| μ | k | Original tower p | Added p | Combined p | Paired 1% test |
|---:|---:|---:|---:|---:|---|
| .5 | .25 | .02969309 | .00761344 | .03730653 | Pass |
| .25 | .25 | .02969309 | .01960201 | .04929510 | Pass |
| .5 | .5 | .44392331 | .09577250 | .53969582 | Fail |
| .25 | .5 | .44392331 | .17324757 | .61717089 | Fail |

Here p≤.05 permits one common optimized shear slope on the pair. The [other slope conventions](../../LAW-0204/README.md) remain separate. These results use the free unattenuated tower, without inserting the Λ=4 heat regulator into the stress cut. Λ=4 only calibrates e² here.

### Exploratory threshold and rival

The density J_D/4 strictly increases with β, so decreasing μ increases p. [Bisection](bound.py) brackets the p(.25)=.05 crossing between .2429385475786 and .2429385475787. At μ=1/8,1/16 the scores are .06866386 and .08413879. The μ→0 limit keeps the longitudinal scalar and gives .09382925. A pure massless Maxwell field with no scalar is a different state count.

At fixed masses, allowing scalar curvature couplings ξᵢ gives n=4f−3 and Σξᵢ=f−1. The minimum positive-integer solution above sets a **lower bound** on p in this per-mass compensation class. Improvements proportional to the scalar curvature drop out of the transverse traceless pair projection. For instance f=2,n=5, each ξ=.2, preserves the vacuum, soft Newton response, magnetic log and tree exchange but adds four real scalars and a neutral Dirac at each mass. Its p(.25)=.05479361 at μ=.25 fails. A transverse shear measurement would discriminate these completions. Additional curvature operators, inter-mass cancellations or interactions could change that conclusion.

## Why the positive tree poles cannot stay exact

**Certified subthreshold test.** Keep only the selected unit Dirac loop, with the same soft subtraction as in the pair test. Define H(Q)=QΠ(Q)/z₀. The transverse inverse acquires −Hwwᵀ. Rank-one inversion gives D/(1−HD), hence a relative first-order correction HD. For μ=.5 it is .00010532 at Q=.25 and .00619816 at Q=16. This is an expansion coefficient. Resumming the one-loop expression to arbitrarily high Q would encounter a spacelike zero of 1−HD because Π grows logarithmically. There is no justification for such extrapolation.

At the tree pole Q=−x of weight u, let the other mass squared and weight be y,j. Laurent expansion of D+HD² gives shift δQ=uH(−x) and relative residue shift uH′(−x)+2jH(−x)/(y−x). For the light μ=.5 pole these are +.000054207 and −.000430719. The physical squared mass moves in the opposite direction to Q. Both poles are below the single Dirac pair threshold. For each t≥4, the function Q²/[t(t+Q)] has second derivative 2t/(t+Q)³>0 for Q>−4. Its strict convexity survives the positive current integral. An affine contact along wwᵀ cannot cancel H at two poles and its derivative at either one. [Z3 and exact rational checks](algebra.log) certify the tangent remainder. Independent mass, mixing and residue counterterms could impose further calibrations. A genuine charged cut still adds continuum spectral weight. The tree two-pole response is a transferable input only at its stated order.

## Verification and limits

Run `bash replay.sh` with the parent dependencies. [Primary](data.log) and [exploratory](bound.log) integer readings after labels are lower ticks of 10⁻¹³, with one tick of width. The two critical-mass values are adjacent enclosing endpoints. The induction bound uses the earlier certified interval. Lean checks cleared finite implications. SymPy and Z3 check polynomial identities and exclusions. Arb evaluates integral reductions with positive-real branch guards. An initial Lean normalization failed to simplify integer products, then expansion into sums closed the proof. An exact tree value on a tick boundary needed rational display instead of interval flooring. No unresolved formal results enter the scores. None of the determinant reduction, interacting vacuum, full nonlinear backreaction or empirical applicability was verified by the proof kernel.
