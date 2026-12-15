# Physical audit · Does a bulk charged vacuum pay for a magnetic field?

**Certified coefficients under the analytic reductions below.** The additive three-axis model supplies positive magnetic and electric terms without a bare plaquette term. The static result covers arbitrary periodic unitary links, including noncommuting color matrices, **after averaging the matter boundary twists**. A fixed finite periodic box can give the opposite sign for a flat connection with holonomy. Four of twelve boxes tested do. The result removes the single-wire obstruction. It leaves both the light speed and the physical coupling to be measured.

I received the proposed Hamiltonian, prior wire tests and the target sign. I used no new fitted pole or binding results. [Plan](plan.md) · [Curvature extension](add.md) · [Lean](Ward.lean) · [Z3](guard.py) · [Bulk coefficients](bulk.py) · [Twist tests](hol.py) · [Independent checker](check.py)

## Model and two inequalities

Use one complex scalar with unit mass, ℏ=1 and time in inverse mass units. For each unitary covariant shift Tᵢ on the cubic lattice put

    b(p) = acosh²[3(2+cosh a)/(2+cos p)−2]/a² − 1,
    Bᵢ = b(Tᵢ),   K = I + Σ Bᵢ,   a = 2π/W.

Here p is an angular momentum coordinate in radians per link, b(T) acts on eigenphases, b≥0 and M=√(1+3b(π)) bounds every oscillator frequency. The operators need not commute. Use the canonical vacuum of Π†Π+φ†Kφ with both frequency signs. Its energy at prescribed static links is tr √K. Let τ denote the unnormalized trace over one period cell including color, averaged over independent boundary angles in [0,2π)³. This is also the bulk trace per period cell on the infinite periodic covering lattice by Bloch decomposition. Let c be minus the first Fourier coefficient of b. It is strictly positive by pairing p with π−p on [0,π/2], since b strictly increases on [0,π].

For **every** periodic connection and dimensionless link-phase perturbation Uₗ→exp(iθ Xₗ)Uₗ with Hermitian Xₗ the following bounds hold. Count one plaquette per orientation pair and site, one link per positive direction. Use ordinary Frobenius norms within color space.

    τ√K(U)−τ√K(1) ≥ C_B Σ_plaquettes ||I−U□||²,    C_B=5 c⁴/(128 M⁷).
    ∂Π_X/∂(ν²)|₀ ≥ C_E Σ_links ||Xₗ||²,               C_E=c²/(8 M⁵).

Π_X is the quadratic response to the link phase in temporal gauge, at Euclidean frequency ν. There is no volume normalization here. Expanding the static bound at flat links gives a Hessian ≥2 C_B times the full squared linear curl at every commensurate wavevector. A static pure gradient gives zero. For fixed pitch the kernel is continuous in momentum from the mass gap and analytic hopping, allowing limits of commensurate probes. These are **separate lower bounds**. Their ratio yields no bound on propagation speed.

| W | c | lower C_B | lower C_E | b Fourier coefficient at 2 |
|---:|---:|---:|---:|---:|
|8|2.76017|.0000087694|.0001296249|.42097|
|12|6.16437|.0000138579|.0000902678|.93350|
|16|10.93164|.0000188265|.0000687589|1.65099|

The [interval records](bulk.log) use lower ticks of 10⁻¹⁰ for every quantity. c and the last column above are displayed to five decimal places, truncated.

## Why noncommuting links cost energy

**Analytical derivation with proved trace algebra.** For Hermitian A,B and the ordinary trace, use the sharpened product inequality

    tr exp(A+B) ≤ tr exp(A) exp(B) − ||[exp(A/2),exp(B/2)]||²/2.

Here is a derivation. For X,Y positive definite, the eigenvalues of XY are positive. Schur triangularization of Z=XY gives Σ λᵢ(Z)²ⁿ ≤ Σ [(Z†Z)ᵢᵢ]ⁿ ≤ tr (Z†Z)ⁿ in that basis. The second inequality is scalar convexity in the spectral decomposition of Z†Z. By cyclicity the last trace equals tr (X²Y²)ⁿ. Thus tr [exp(A/n) exp(B/n)]ⁿ decreases on dyadic refinement. The matrix product limit at infinite refinement is tr exp(A+B). Take the n=2 upper bound. Expanding the commutator norm gives the displayed inequality. [Lean](Ward.lean) proves this cyclic trace identity for associative multiplication, trace cyclicity and subtraction linearity. Spectral calculus, the product limit and integral steps are analytic, outside the Lean kernel.

Let h(s) be the zero Fourier coefficient of exp(−s b). Split off axis 1 by the product inequality, dropping the commutator gain. In the product trace exp(−s B₁) exp(−s(B₂+B₃)) the second factor preserves coordinate 1. Integrating the first boundary twist kills every nonzero winding in direction 1. The surviving diagonal of the first factor is h(s) times identity because a backtrack cancels for unitary links. This follows by expanding the single-shift Fourier series. Apply the sharpened inequality to the remaining two axes. Their product term similarly averages to h(s)² times the trace of identity. Flat shifts commute and give equality in both product steps.

For Hermitian P with spectrum in [0,b(π)], diagonalize P and take differences of exp(−sP/2) in each matrix entry of a commutator. The mean value bound gives

    ||[exp(−sP/2),Y]|| ≥ (s/2) exp(−s b(π)/2) ||[P,Y]||.

Use this twice. In τ of the squared commutator of B₂,B₃ retain the displacements (±1,±1) along their two axes. Orthogonality holds on the cover even when these displacements coincide modulo the cell, because the twist integrals separate their winding numbers. Each displacement receives exactly the two paths in opposite orders, weighted by c². By unitarity their squared difference is c⁴||I−U□||². All four orientations together count each face four times. The remaining displacements add nonnegative terms.

Use h(s)≥exp(−s b(π)), include the unit mass and average over the three choices of first axis. The flat heat trace exceeds the gauged heat trace by at least

    s⁴ exp(−s M²) c⁴ Σ ||I−U□||² / 24.

Integrating against s^(−3/2)/(2√π) gives the claimed energy difference since Γ(7/2)=15√π/8. A single axial wire has no pair of distinct axes and no such contribution. With three constant Pauli links the unit plaquette equals −I. The finite eight-site-per-side color control compares its vacuum energy to flat links. The energy difference per site and component is positive and exceeds 100 times 12 C_B at all three pitches. This separate fixed-box control checks the sign and scale in one example, with no universal fixed-box inference.

## Electric response, conservation and the stress ambiguity

**Analytical derivation, certified algebra.** Use energy eigenmodes of √K at fixed twists and write x,y for two positive frequencies, S=x+y. Inserting D=∂K/∂θ creates a particle and antiparticle with amplitude Dᵢⱼ/(2√xy). Subtract the zero-frequency Hessian. The instantaneous second derivative cancels and both time orders give

    Π_X(ν)−Π_X(0) = Σᵢⱼ |Dᵢⱼ|² ν² / [2xy S (S²+ν²)]

averaged over twists. The spectral factors have positive residues. Thus the slope is at least τ(D†D)/(16 M⁵). Retaining the ±1 displacements in D gives τ(D†D)≥2c²Σ||Xₗ||². In temporal gauge a time-dependent gradient with zero scalar potential is an electric field. The static gradient null therefore remains consistent. This positive matter response does not establish that the full compact gauge-field integral has a deconfined photon. A prescribed drive supplies work and does not close the energy or Gauss budgets.

Every term in b(Tᵢ) transforms by its endpoints. Differentiation under Uₓᵧ→exp(iαₓ)Uₓᵧ exp(−iαᵧ), φₓ→exp(iαₓ)φₓ gives the exact lattice divergence identity with the matter phase torque. The pair-creation part and the link second derivative must both enter a response calculation. [Lean](Ward.lean) checks path telescoping and the finite balance. The compact color construction also works without commutativity because adjacent inverse matrices cancel. No gravitational conservation law follows from this internal identity.

A spatially uniform logarithmic strain ηᵢ can enter by Bᵢ→exp(−2ηᵢ)Bᵢ. This is a choice of source. At zero strain the integrated negative vacuum derivative is τ(BᵢK⁻¹ᐟ²)≥0. Summed over directions it equals τ(√K−K⁻¹ᐟ²). A competing positive coupling replaces Bᵢ by Fᵢ Bᵢ Fᵢ, with Fᵢ diagonal and entries exp(−ηᵢ−γLηᵢ). Here L is the graph Laplacian and γ arbitrary. Flat dynamics and all homogeneous readings coincide at every field. The local stress changes from s to s+γLs. On a one-site classical excitation at flat links s=2 Re[φ* Bᵢφ] is supported there and nonzero. Thus a nearby strain distinguishes the choices at no change to total stress. This is a derivative-of-source freedom with one extra coefficient. No locally unique metric coupling is selected.

The distance-two coefficient in the table witnesses immediate spatial coupling at fixed pitch. A neutral kick πⱼ→πⱼ−u qⱼ with real canonical coordinate q and energy matrix K changes the third derivative of |qᵢ|²/2 by u qᵢ·Kᵢⱼqⱼ for separated sites, as in [LAW-0198](../../LAW-0198/transfer/README.md). At flat links with aligned endpoint data on the cover this is nonzero. This tests strict delay for arbitrary prepared states. It does not imply a resolvable macroscopic signal or an interacting-vacuum violation.

## Adversarial finite-box test

**Certified failure of the stronger claim.** [Arb](hol.py) evaluates the absolute vacuum energy difference E(π)−E(0) and E″(0) for one boundary twist on a periodic cube without averaging. [Ticks](hol.log) are lower integers in 10⁻²⁰ units. At side 4 all three pitches have both readings negative. At W=8 and side 8 they are about −.00621021 and −.00310366. The other eight pairs are positive. A flat nontrivial holonomy has no plaquette cost. The sign is an additional finite-volume effect. Bulk positivity survives, while any fixed-box claim needs independent control of winding sectors.

[Second implementation](check.py) uses asinh sums, no degeneracy grouping and steps ±10⁻²² in the total boundary angle. The analytic strip |Im p|≤1 gives |aw|<6 as in the preceding wire certificate. In detail, C=3(2+cosh a)/(2+cos p)−2 has |C|<25 and if real stays above −1. Squared acosh is analytic through C=1. Its real and imaginary parts before squaring have magnitudes below 4 and at most π respectively. Thus |w²|<240. On a complex boundary-angle disk of radius .001, Cauchy gives change of w² below 240/999, keeping K away from zero and per-mode √K below 30 in magnitude. The symmetric-difference tail is at most 60 L³·10¹² h²/(1−10⁶h²) at step h. For bulk coefficients, the same strip gives a bound 241 exp(−|n|) on Fourier mode n. The two evaluators use grid sizes 96 and 192 with explicit alias enclosures, and different formulas for the Pauli eigenvalue sum. An initial color calculation gave an undefined ball for raising an exact zero odd part to a real power. Exact symmetry now removes that term before interval evaluation.

Time and angular frequency are supplied by Hamiltonian evolution. Lengths come from the prescribed pitch and box. A fundamental metric giving the same records is allowed. The most urgent unresolved test is whether joint propagation, static work and residue agree at one physical strength when the gauge field backreacts on this same matter.

## Extension · Which finite boxes keep all magnetic signs?

[Post-curvature plan](finite.md) · [Direct coefficients](finite.py) · [Checks](finite.log)

**Certified coefficients under a second-order analytic reduction.** Return to a single periodic box with scalar phases θXᵢ(x), expanded about flat links at θ=0. Let Φᵢ(x) be the sum of Xᵢ around the entire periodic line through x, repeated at every point on it. Let κ be E″(0) for the uniform **total** twist in [the first test](hol.log). The finite magnetic Hessian satisfies

    d²E/dθ² ≥ κ Σ_{x,i} Φᵢ(x)²/L³ + 2 C_L Σ_faces (curl X)².

Thus in the eight positive-curvature cases every nongradient has positive response, at all allowed momenta. A periodic curl-free field with zero periods is an exact gradient by path integration on the covering lattice. In the four negative-curvature cases the uniform mode fails, but the strict curl bound survives for every perturbation with vanishing periods along each line. The inequality need not settle all other modes there.

For the proof, the diagonal of exp(−s Bᵢ) on a line is now

    h_s(θ Φ) = L⁻¹ Σ_p exp[−s b(p + θ Φ/L)],     p=2πj/L.

Use a site gauge to spread the twist uniformly. The function h_s is even. In the first product trace the second factor preserves axis 1. Thus the varying diagonal h_s has zero linear term and its quadratic variation multiplies the flat diagonal h_s(0)² of the remaining heat operator. In the second split the product trace uses only the two diagonals (directions 2 and 3). To quadratic order this gives the sum of h_s″(0) Φᵢ² h_s(0)² /2 over all sites and axes, including the first variation just described. After restoring the mass, differentiating twice and integrating, its contribution to the bound is precisely κ Σ Φᵢ² / L³ by testing a unit twist on one axis. All bounds saturate at θ=0. Finite-dimensional analyticity, exponential decay at large s from the gap, and the O(s) heat variation at zero justify differentiating under the integral.

For the commutator term define

    c_L = −L⁻¹ Σ b(p) cos p,   d_L = L⁻¹ Σ b′(p) sin p.

The nearest positive step of Bᵢ at flat links has coefficient −c_L. For Fourier momentum q with qᵢ≠0 the perturbation Xᵢ alone on each line is an endpoint gradient, so the nearest-step derivative is −i c_L Xᵢ. For qᵢ=0 ordinary differentiation of b(p+θXᵢ) gives −i d_L Xᵢ. The sign convention here takes the positive shift to have eigenvalue exp(ip). In the (1,1) displacement of the linearized commutator the difference across j of Xᵢ and the difference across i of Xⱼ therefore carry the same factor c_L² when both momenta are nonzero. If only one component is nonzero just one difference survives with factor c_L d_L. If neither is nonzero the curl component vanishes. All other sign orientations have the same norm by translation and adjunction. Fourier orthogonality and the previous heat argument give

    C_L = 5 c_L² min(c_L,d_L)² / (128 M⁷).

The three quantities c_L,d_L,C_L in [the finite log](finite.log) have lower ticks of 10⁻¹⁰. Both c_L and d_L are positive in every case. The independent checker uses a symmetric difference of b with the earlier analytic strip bound for the first derivative. This finite-box statement concerns the Hessian at trivial links. The nonlinear bound above uses the Bloch trace.
