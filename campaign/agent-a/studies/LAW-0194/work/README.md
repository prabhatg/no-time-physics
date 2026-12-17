# Two work meters and the moving cluster edge

**Certified finite control.** Two static work readings, the entire transverse vacuum pole and a fixed dressed rest mass still allow different moving edges. In 32 matched comparisons the edge moves down by 0.0013188–0.0190640 under a hard transverse current modification. These are projected one-photon results. The infinite-photon bounds below explicitly test that projection. This is a noncompact Maxwell control on the face-center rail. The compact induced vacuum remains open.

[Design](plan.md) · [Second design](extension.md) · [Readings](readings.csv) · [Totals](summary.log) · [Verifier](verify.py) · [Lean](Work.lean) · [Z3](algebra.py)

## Shared Hamiltonian and readings

Use a periodic cubic spatial lattice of pitch a=2π/W and L³ sites. Momenta have components Wj/L, link symbols kᵢ=2 sin(πjᵢ/L)/a in link-centered Fourier conventions, d=Σkᵢ², volume V=(aL)³. Remove the spatial zero mode in all sectors. This supplies uniform charge compensation for one probe. Matter of either sign moves on the same axial rail, so only axial momentum is conserved at the matter vertex. Number is conserved. The empty-matter sector has a Gaussian Maxwell vacuum with no virtual matter loops.

Use electric energy E²/2. Minimize its longitudinal part at fixed Gauss charge density. In each nonzero mode the minimizing field is parallel to k. The transverse part and the magnetic curl form two oscillators with frequency Ω. Ordinary curl has Ω²=d. The follow-up multiplies magnetic energy modewise by Ω²/d, with

    Ω² = Σᵢ acosh(9/(2+cos(aqᵢ))−2)² / a² .

This spatially nonlocal control matches the massless axial face law. It keeps the electric energy fixed. The vacuum transverse coordinate correlator has coefficient 1/(2Ω) at positive frequency Ω per polarization. Both choices impose a unit soft cone. The ordinary phase speed at momentum 2 is about .9003 or .9745, motivating the second test. Its matched values are .99746 and .99996.

For charges ±e at rest r links apart the work from coincidence is the field ground energy difference

    U(r) = (e²/V) Σ (1−cos(aq₁r))/d ,     C = (e²/2V) Σ 1/d .

C is the isolated self energy. Symmetry gives U(1)=e²(1−L⁻³)/(6a). The second work is a single further step after r=3,5,5,6 links respectively at L=16,32,48,64. Record F=[U(r+1)−U(r)]/a, the positive magnitude of the attractive force. **Certified** r(r+1)a²F divided by e²/(4π) lies in [1.0086272,1.0449432]. Finite images and lattice errors are jointly visible. These are two readings of one static potential and repeat across magnetic and current choices. The parameter e², shown multiplied by eight, takes the LAW-0193 strengths. U(1) differs from the earlier local capacitor normalization.

Analytical interpretation of the target, outside the finite certificates. In the infinite lattice Fourier integral in dimensionless variables subtract the periodic sum of exp(−|x|²)/|x|² from 1/Σ4sin²(xᵢ/2). The remainder is bounded at the origin with derivatives of order j=1,2 bounded by constants times |x|⁻ʲ. Both weak derivatives are integrable in three dimensions, so twice integrating by parts and Fourier decay give o(r⁻²). The removed Fourier coefficient is erf(r/2)/(4πr) by writing the Gaussian quotient as the integral of exp(−t|x|²) from 1 to infinity. Its first difference fixes the long-distance force normalization at fixed pitch after infinite volume. This argument assumes the given Gaussian vacuum.

## Dressed line and independent threshold

Work on the Gauss-reduced variables, with the longitudinal dressing of the charge understood and transverse oscillator coordinates unchanged by gauge shifts. The face-center charged line is

    w(p) = acosh(3(cosh(a)+2)/(2+cos(ap))−2)/a .

Postulate a linear transverse current. For emission from p into p−q₁ use J=(w(p)−w(p−q₁))/k₁ or w′(p) at k₁=0. Absorption is its adjoint. The amplitude is ±e J times the axial polarization component, times (1+ηa²d/4)/√(2VΩ). Thus the polarization-summed squared vertex is

    g²(p,q) = e² J² (1−k₁²/d) (1+ηa²d/4)² / (2VΩ).

η=0,1 changes only the transverse completion and agrees in the soft limit. The current's divided difference reproduces the bare line difference. No interacting Ward identity, seagull completion, pair creation or Lorentz symmetry is inferred. This model defines the interaction directly on physical variables.

Retain zero or one photon. At total p the star matrix before constants has central diagonal w(p), leaf diagonal D=w(p−q₁)+Ω and the above couplings. For a trial x below every D the Schur test is

    f(x) = w(p)−x−Σ g²(p,q)/(D−x).

Positive f proves a lower bound by completing squares. Negative f supplies an upper trial. A diagonal below the proposed upper endpoint also suffices, including dark modes. [Proposals](propose.py) give [1,344 witnesses](roots.csv) for these lowest values λ(p), each certified within 10⁻⁹. Set δ=1−λ(0)−C per particle, so E(p)=λ(p)+C+δ. Z_at_1 is the no-photon weight 1/(1+Σg²/(D−λ)²) at p=1.

Measure the separated threshold as the sum of two **independently** dressed charge energies minimized over all momenta, permitting extra escaping photons carrying the remainder. Transverse momenta can only raise their cost. The verifier checks axial subadditivity on the whole mesh and Lean proves the list reduction. The unique minimizing momenta are P/2,P/2 at both P=0 and P=2. The dressed edge T(2) is strictly below the recoil-free edge in every row. The speed gate tests |√(T(2)²−4)/Ω(2)−1|<.01. It tests the cluster edge, without presupposing a neutral speed. The independent-cluster comparison is an operational finite-volume reference. In particular two independently projected clusters may contain two photons while the following neutral trial uses at most one.

## A neutral spectral test

In the common two-charge sector take an equal-momentum seed (p,p) at p=P/2 and all one-photon states it directly reaches. For each nonzero axial transfer j the relative momentum combination is antisymmetric between (p−q₁,p) and (p,p−q₁). The coupling squared doubles. At zero axial transfer the two emissions cancel. Write Aⱼ=V⁻¹Σ over transverse momenta of 1/d with the same zero omission. The opposite-charge Coulomb matrix is −e² A at the transfer. Its seed entry is −e²A₀ and the antisymmetric recoil entry is e²(Aⱼ−A₀). Different photons are orthogonal. Subtract 2(C+δ) throughout. Evaluate the compressed star at x=2λ(p), with

    b = 2w(p)−e² A₀ ,    D′ = D+w(p)+e²(Aⱼ−A₀),
    f₂ = b−x−Σ 2g²/(D′−x) ,    R = 1+Σ 2g²/(D′−x)² .

With central amplitude one, set the recoil amplitudes to minus their couplings divided by D′−x. The normalized Rayleigh quotient is T(P)+f₂/R. Positive trial0 and trial2 entries are certified **lower bounds on the gap** from this trial, zero denotes a failed test. They do not measure the exact neutral energy.

For visibility in the projected sector set m≥maxₚ Σ g²(p,q). Each emitter has norm at most √m by spectator orthogonality, their sum at most 2√m. Full electrostatic energy including both self terms is nonnegative. Hence B=2(1+δ)−2√m bounds the projected pair Hamiltonian below. The normalized trial source has spectral weight at energies below T of at least trial/(T−B), tabulated as weight0 and weight2. This follows by bounding the mean by B on that subspace and T on its complement. Lean proves the finite denominator-cleared inequality and Z3 checks the real two-weight step. This source is explicitly dressed and extended. A local residue, persistence in growing volume and the covariant moving-gap ratio remain open.

## Removing the photon cutoff

**Certified follow-up at W=8, L=16, e²=1/8, matched magnetic curl, η=0.** With arbitrarily many photons, T(0) lies in [1.999976,2] and T(2) in [2.826374,2.826487]. The cluster speed still passes 1%. At both momenta the neutral trial has spectral weight above .001 below the independent cluster edge. Its guaranteed energy deficits exceed .00484 and .00263 respectively. These are separate lower bounds. Dividing them does not test gap covariance. The projected counterterm is held fixed throughout. No radius, infinite-volume survival or isolated particle identification follows. The small box and fixed background compensation make finite-size binding a live explanation.

Here is the reduction used for those interval certificates. Write the interaction as a sum of emission operators a† J and their adjoints with the polarization factor in J. Let M(p)=Σg²(p,q)/Ω. Completing squares with fraction t of the free photon energy costs the single charge M(p)/t. Indeed each emission cross term is bounded below by −tΩ times the squared annihilated norm minus the squared current norm divided by tΩ. Summing the two emitters instead costs at most 4 max M at t=1. Full electrostatic energy is nonnegative in the neutral sector, so 2(1+δ)−4 max M gives a lower bound even with unrestricted photon occupation. These form inequalities hold on finite photon vectors and pass to the closed forms by the same arbitrarily small relative bound. The neutral trial expectation is unchanged by removing the projection.

* First pass over every row. Distribute t=1,1/2,1/4,1/8 and maximize the resulting lower bounds. For each t enumerate both charge momenta, subtract M/t separately, and charge (1−t) times the minimum photon cost for the residual axial momentum. The projected edges are variational upper bounds. The columns uncut_lower and uncut_gap report lower bounds and successful trial margins over the lower bounds. The coarse method supports 20/64 at rest and 0/64 moving.
* [Targeted refinement](lift.py) on the small matched weak box. Keep the transition from vacuum to one photon exact. Complete squares only on transitions from n to n+1 with n≥1 at t=1/5. The cost M/t now applies only for n≥1, and only n≥2 loses t of its photon energy. The first two sectors have the previous star test with leaf diagonal D−M(p−q₁)/t. For all higher sectors at charged momentum b retain the lower bound w(b)−M(b)/t+(1−t) max(2Ωmin,Ωaxial(p−b)). Restore the common δ+C. Enumerate all partitions as before. The neutral lower bound above exceeds one in this cell, giving the quoted weight via the spectral mean bound. This refinement came after seeing the failures and does not erase them.

## Decisions and replay

**Certified finite counts.** In the original 32 ordinary-curl rows 8 pass the cluster speed test and 16 give positive moving trials. Four pass both. With matched curl, 20 of 32 pass speed and 23 have positive moving trials. Nineteen pass both. Rest trials pass in all 64. A positive trial witnesses subthreshold spectral support at that momentum. Following the same pole between momenta still requires additional work.

Run `bash replay.sh` with Lean 4.19, Python, NumPy, SciPy, python-flint 0.9.0 and z3-solver. Designs have local SHA-256 commitments, without an external time stamp. The binary64 solver merely proposes ticks. The independent Arb checker encloses dispersion, mode sums, signs and decisions at 128-bit precision. Every displayed decimal in readings.csv has absolute error below 10⁻⁷. Zero margins are failure flags. The Lean and Z3 checks cover finite algebra. The Hilbert-space reduction and choice of Hamiltonian are given explicitly above for audit. No mechanization of spectral theory is claimed.

**Emergence.** Time here is supplied Hamiltonian time. Spatial distance counts rail steps with an externally set pitch. A background metric giving identical readings remains allowed. The charged rail, magnetic stiffness and linear transverse vertex are inputs. This control cannot transfer its pole or thresholds to the compact disk, the causal order or the independent recoil waveguide.
