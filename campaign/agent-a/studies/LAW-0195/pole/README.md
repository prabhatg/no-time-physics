# Resolving a neutral spectral line in a Maxwell vacuum

**Certified finite-box bounds, conditional on the Hamiltonian and form arguments below.** A single model with mobile opposite charges, Coulomb work and transverse recoil supports a simple, visible subthreshold level at both momenta on all eight original rails, with **unrestricted** photon number. At W=8,L=16 the energy brackets give the following values in the common energy units before restoring a constant per charge.

| P | Two independent dressed charges | Lowest neutral energy | Gap | Next level at least this far above the lowest | Coincident residue at least |
|---:|---:|---:|---:|---:|---:|
|0|1.99644480–1.99645024|1.99136435–1.99137248|.00507232–.00508589|.00633182|.0633182|
|2|2.82290300–2.82293698|2.81991763–2.81995344|.00294956–.00301935|.00603774|.0603774|

The common offset for two charges is in [.00354976,.00355520]. It cancels in both gaps. The finite kinematic ratio .8206–.8424 lies between the two limiting scalar-contact values. The rest localization diagnostic κℓ lies in [.8944,.8957]. These data alone cannot reject a relativistic mechanism.

**Certified large-box exclusion.** With all couplings unchanged, grow to L=384 and 512. The respective lower bounds on κℓ are 13.396 and 17.861. The speed spreads are below .413% in each. Even the smallest moving deficits exceed the localized kinematic target by **3.98% and 3.23%** respectively. Both fail the 1% gate. Only lower limits on the excess are useful. In particular the 10% question is unresolved. One translated dressed source has nonzero weight in the excluded region. The large-box test does not certify a unique peak there. See [large-volume verification](growth.md).

[Initial design](plan.md) · [Refinement](refine.md) · [Checked brackets](verified.txt) · [Growth](big.txt) · [Gate table](scores.csv) · [Lean](Pole.lean) · [Z3](guard.py) · [Replay](replay.sh)

## One state and two separated references

Use the matched-curl case of [LAW-0194](../../LAW-0194/work/README.md) throughout, e²=1/8, η=0. The vacuum has no matter. On the periodic cube remove the spatial zero mode and solve Gauss with a compensating uniform background for a charged line. Let a=2π/W, ℓ=aL, V=ℓ³, kⱼ=2 sin(πj/L)/a, D=Σ k², and

    w(i) = acosh[3(cosh(a)+2)/(2+cos(2πi/L))−2]/a
    ω(i) = acosh[9/(2+cos(2πi/L))−2]/a
    Ω(q)² = Σ ω(qᵢ)² .

The two transverse poles Ω are supplied. Charges move on an axial wire. Their longitudinal center can recoil while transverse translation symmetry is broken by the wire. Use P as a momentum index inside the matrices, so physical momentum 2 means P=2L/W. In a block of matter momentum R the state index i labels charged momenta i,R−i. Define

    Aⱼ = e²/V Σ_{y,z}' 1/D(j,y,z)
    H_R(i,l) = δᵢₗ [w(i)+w(R−i)] − A_{i−l} .

Primes omit the zero vector. Electrical work U(r)=Σ Aⱼ[1−cos(2πjr/L)] from coincidence fixes U(1) and the force [U(r+1)−U(r)]/a at r=1+floor(√(L/2)). The force normalized to e²/[4π a² r(r+1)] lies within 10% of one in every box, including the 14→15 and 17→18 work steps on the two large boxes. This is a finite-distance test. The Coulomb law and magnetic stiffness were inputs.

As before remove C+δ per charge where 2C=Σ Aⱼ, δ=1−C−λ₁(0) and λ₁ is the single-charge ground energy before constants with at most one photon. This projected calibration is held after lifting the cutoff. The measured T is the minimum sum of two independent fully dressed charges, allowing additional free photons to carry momentum. It bounds a specified cluster comparison rather than defining an infinite-volume scattering continuum. The charged pair in the neutral operator always shares a single photon space.

Set Jⱼ(i)=[w(i)−w(i−j)]/kⱼ and J₀(i)=w′ at physical momentum iW/L. For a mode of axial index j the signed emission map is

    Bⱼ(R)|i⟩ = Jⱼ(i)|i−j⟩ − Jⱼ(R−i)|i⟩
    g(q)² = e² (1−kⱼ²/D)/(2VΩ) .

It acts from R to R−j with factor g times the creation operator. Absorption is the adjoint. The polarization sum combines degenerate modes. All dark modes still enter the energy bounds. A one-charge block retains just the first term. Total axial momentum, charge labels and energy are conserved. This is the linear transverse law on physical variables. It omits matter loops, seagulls, a dynamical wire, pair creation and a dynamical metric. The [face vertex](../vertex/README.md) tests other couplings before projection.

## Bound all photon sectors before scoring

**Proved algebra, certified comparisons.** Set h=W/L, c(j)=.706 min(h dist(j,0),|P|h) and b=.25h in motion or .60h at rest. The retained photon cost c+b is strictly below Ω and c is subadditive. Lean proves cost accumulation on a list. Split off only the 0↔1 transition. For every other transition, bound the cross term between annihilation on n+1 and the current on n≥1 by the negative of their squared norms weighted by Ω−c−b and its reciprocal. This loses no photon energy at n=1. The cost on each n≥1 matter block is

    M_R = Σ g(q)² Bⱼ(R)†Bⱼ(R)/(Ω−c(j)−b).

The one-charge version is a scalar. From n≥2 upward, H_R−M_R+c(P−R)+2b bounds every block below. The same Hilbert-space inequality on the sum over modes holds for arbitrary occupation by density. At fixed finite L all frequencies are positive and there are finitely many oscillators with finite-dimensional bounded currents. The linear term is infinitesimally form bounded with respect to the free number energy. Form completion gives a semibounded operator with compact resolvent. The comparison can equivalently be made on nested finite photon spaces and passed by the variational principle. These functional-analytic steps are explicit assumptions of the scalar certification.

At a candidate x the comparison on one photon is Dⱼ=H_{P−j}−M_{P−j}+Ω−x. After verifying positivity here and in the tail, test

    S(x) = H_P − x − Σ g² Bⱼ(P)† Dⱼ⁻¹ Bⱼ(P) .

Positive S gives a rigorous lower bound. For the upper bound drop M in this formula, which tests the actual 0,1 compression. A negative direction then constructs a trial below x. Independently at each charge momentum use the corresponding scalar tests. Check every partition with residual photon energy at least ω of the remaining axial momentum by subadditivity. Each minimum in the eight original boxes is at equal partition. No fitted two-body counterterm enters.

**Certifying a pole.** Let u=L⁻¹ᐟ²Σᵢ|i⟩ in the vacuum-photon block. This is a local neutral source in relative space. Add .1 uu† and certify a new lower bound r above the unperturbed upper bound y. The spectrum below r has dimension at most one, since two independent vectors would have a nontrivial combination orthogonal to u. The trial ensures it has dimension one. On the ground vector, .1 times the residue is at least r−y. This bounds both residue and separation from all other energies without a photon cutoff. The two P blocks use the same source prescription. Pole identity under a continuous twist is untested.

**Independent checker.** [Proposals](propose.py) use binary64 eigenvectors and algebraic convolution. [Arb verification](verify.py) reconstructs momenta, outer products and mode sums from scratch. A proposed real rotation Q and diagonal Λ must satisfy ‖QᵀQ−I‖F and ‖QᵀHQ−Λ‖F below 10⁻¹¹, so Q is invertible. In a shifted block with |Ω−x|<12, replacing Λ+Ω−x by its upper and lower offsets of 2×10⁻¹⁰ encloses the congruence. Invert the diagonal bounds in reversed order and compose with QᵀB. The lower comparison needs the larger inverse. Positivity uses another checked rotation. Upper trials use a verified negative quadratic form. [Results](verified.txt) columns are W,L,P index, T lower/upper, E lower/upper and r (10⁻⁸), then U(1), force, normalized force, Ω at 2, leading deficit and A₀ (10⁻⁹, error < one tick). [scores.csv](scores.csv) uses millionths for every reading after W,L. [Scoring](score.py) restores the same calibration uncertainty, uses κ²=(T₀²−E₀²)/4 and compares finite slopes √(E₂²−E₀²)/2, √(T₂²−T₀²)/2 and Ω(2)/2.

## Why the contact target cannot decide these small boxes

**Certified coefficients under second-order perturbation theory at fixed box.** In the separated threshold and the common pair, all one-emitter self terms cancel at leading order. At zero axial transfer the two equal-velocity currents in the neutral seed cancel each other. The free threshold self terms at that transfer remain. Together with the Coulomb diagonal this gives the leading gap

    A₀ − 2 J₀(P/2)² Σ_{q₁=0}' g(q)²/Ω(q).

The free equal partition is isolated at fixed box. This coefficient uses no exchange of limits. The implied weak scores are .7688–.8040 in these eight boxes, different from the periodic scalar-contact limit. This is a massless, wire-confined current problem. The phase of an exponential image correction to a short-range bound state cannot bound all its volume errors. See [Bour et al.](https://arxiv.org/abs/1107.1272) for the winding comparison and [Davoudi et al.](https://arxiv.org/abs/1810.05923) for finite-volume charged self energies with zero-mode removal. Neither paper supplies a correction for this wire.
