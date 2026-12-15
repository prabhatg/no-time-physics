# The SJ trace has a cusp on one shared history

**Certified.** On the 1024-event shared history, both electric and magnetic perturbations of the link commutator give a trace norm with no ordinary derivative at zero. Reconstructing [Agent B’s original samples](https://github.com/prabhatg/no-time-physics/pull/418) gives the same obstruction on at least one sample at **each** of 256, 512 and 1024 events. This also excludes an ordinary Hessian of each empirical mean. The reported finite differences remain valid probes of a gauge-invariant response. They cannot establish a photon speed.

**Proved reduction.** The trace measures total fluctuation. In a single oscillator over a finite time window it even varies inversely with the actual SJ energy. **Certified continuum moments.** A fixed two-mode cutoff on the same 3+1 diamond gives electric-to-magnetic trace curvature ratio 3 with unit light speed. The kinetic stress of that projected state gives a different ratio again. Neither result is a statement about removing the cutoff.

[Primary design](plan.md) · [Null extension](cusp.md) · [Reviewer seeds](seeds.md) · [Stress extension](stress.md) · [Lean](Window.lean) · [Z3 and exact verifier](algebra.py) · [Replay](replay.sh)

## Why a finite field difference looks quadratic

Write C for the cover matrix with earlier events in rows. Use the dimensionless normalization of #418, g=1/(2π√6), and K(F)=i(G−G†) with Gᵢⱼ=g Cᵢⱼ exp(iFθᵢⱼ). Here θᵢⱼ=(xᵢᵃxⱼᵇ−xᵢᵇxⱼᵃ)/2. Reversing the phase convention interchanges F and −F. Since K(−F)=−conj K(F), S(F)=Tr|K(F)| is even. A gauge gradient conjugates K unitarily. The projected kernel derivative in a null space is unaffected because the gauge change is a commutator with K(0).

Set A=C−Cᵀ. An integer vector q with Aq=0 has

$$
q^T K'(0)q / (g q^Tq) =
-\frac{\sum_{C_{ij}=1} q_i q_j(x_i^a x_j^b-x_i^b x_j^a)}{\sum_i q_i^2}.
$$

The sum is over covers. [Search](find.py) found [one integer vector](witness.json) for both planes. [Independent verification](check.py) rebuilds all 19,332 covers from both exact binary coordinates and seven-decimal coordinates, peels minimal successors, checks every null equation and tests a pure gradient. The [absolute quotients](check.log) exceed .000765 and .000252 respectively for both coordinate sets. The sign there is the numerator sign before the explicit minus. The time shift to the diamond center is a pure gradient.

For either sign, B=sign K(0) ± qqᵀ/(qᵀq) is a Hermitian contraction, taking sign zero to zero. In the eigenbasis of K(F), every diagonal entry of B lies in [−1,1]. Hence S(F) ≥ Tr(BK(F)). At zero this is equality. The trace of sign K(0) times K′(0) vanishes because the former is imaginary antisymmetric and the latter real symmetric. Choose the sign giving the positive increment. Then

$$
S(F)-S(0) \ge |F|\,|q^TK'(0)q|/(q^Tq) - O(F^2).
$$

Evenness rules out a derivative. On histories without this witness sign K(0) alone gives a lower bound −O(F²) on the increment. They cannot cancel a positive cusp in a finite average. [Lean](Window.lean) checks the cleared trace-dual inequality and the contradiction with any finite quadratic bound. The spectral decomposition and differentiability of the matrix entries are analytical steps.

[Reviewer-seed test](seeds.py) computes exact ranks of both compressed derivatives, with the event count, zero-based replicate and nullity as the first three [columns](seeds.log). At 256 replicate 0, 512 replicates 1 and 5, and 1024 replicate 2, [a second program](seedcheck.py) constructs the seeded coordinates separately and checks the integer witnesses against the exact order using intersected past and future sets. Both planes split in each case. No claim that the other samples necessarily have a second derivative is needed. The finding concerns the link matrix in #418, with no automatic transfer to another layered operator or ensemble limit.

## What is the measured quantity?

For the SJ prescription W=K₊ and zero trace K, the spectral sum gives S=2 Tr W. [Lean](Window.lean) proves this for cleared finite lists. With volume quadrature weights absorbed into the operator this is twice the integrated coincident field variance. Without them its normalization also depends on discretization. Fluctuation is conjugate to a mass-squared insertion in a scalar Hamiltonian. Energy additionally needs a generator or a stress tensor. The finite diamond is not invariant under nonzero time translations. A relabeling τ=a t of a supplied translation changes its generator to H/a while an invariant volume trace is unchanged. A field-independent constant in H shifts energy without changing this two-point function.

An exact control uses one real mode of frequency ω on [−T/2,T/2]. Put c=cos(ωt), s=sin(ωt), C=∫c², D=∫s² and r=√(D/C). The odd-even inner product vanishes. In this two-dimensional subspace K=i(c s′−s c′)/ω, where primes label the second argument. Its eigenvalues are ±√(CD)/ω. The positive part has symmetric covariance (r c c′+s s′/r)/(2ω). Taking half the coincidence limit of (∂ₜ∂ₜ′+ω²)W gives

$$
H_{SJ}=\omega(r+1/r)/4,\qquad
S=2\sqrt{CD}/\omega,\qquad H_{SJ} S=T/2.
$$

[Z3](algebra.log) checks the algebra after clearing positive factors. For ωT=π and 2π the energy doubles and S halves at fixed T. Thus even a physical clock and constant generator do not rescue a universal proportionality to S.

## Continuum control within the diamond

Use |t|+|x|≤1, V=2π/3, and two L² modes 1/√V and t√(15/V). Choose straight Wilson spokes to the center to fix their relative phases. These spokes are trivial in the centered antisymmetric linear gauge used here. Project **before** taking the positive part. Use the continuum massless retarded kernel δ(τ−|y−x|)/(4π|y−x|), τ=t′−t>0, multiplied by the same straight phase. This is the continuum control of the link ansatz. It omits tails of a genuinely interacting covariant wave equation.

Spatial reflection of one field axis kills all sine terms. The two diagonal matrix elements of the commutator vanish. The imaginary off-diagonal coefficient is a(F)=√15/V times the retarded integral of τ cos(Fθ). To integrate it, write y=x+τn with unit direction n. The shell measure is τ dτ times a uniform directional average. Choose z along n, u=t−z, v=t+z, and r the transverse radius. Along the forward ray u and r stay fixed. The diamond gives

$$
L=r^2/(1+u)-1\le v\le U=1-r^2/(1-u),\qquad
0\le\tau\le(U-v)/2,\qquad 0\le r^2\le1-u^2.
$$

The initial volume element after azimuthal integration is π du dv d(r²)/2. Isotropy gives mean electric θ²=τ²(r²+u²)/12 and magnetic θ²=τ²r²/12 from the components of t n−x and x×n respectively. [Polynomial integration](continuum.py) and an [independent binomial sum](algebra.py) give the zero-field integral π/45 and the corresponding θ² integrals π/6300 and π/18900. Consequently a(0)=√15/30 and the relative second derivatives are −1/140 and −1/420. The trace 2a has ratio **3** in this regulator. The unit null speed was unchanged.

**Exploratory stress control.** Give one real component the conventional half-weight scalar kinetic energy, using the charge-covariant derivatives of the projected complex mode. Its covariance is generated by √(a/(2V))(1−i√15 t), up to conjugation. At t=0 the unit spatial ball has mean xᵢ²=1/5. The electric temporal potential contributes F²/20 after averaging out its odd cross term. The magnetic spatial potential contributes F²/10. Writing V₃=4π/3, the resulting central slice energy is

$$
H_{\rm cut}(F)=\frac{V_3}{4V} a(F)(15+\eta F^2),
\quad \eta_E=1/20,\ \eta_B=1/10.
$$

The second derivatives in units of V₃a(0)/(4V) are −1/140 and 23/140. Their ratio is **−1/23**. The gauge contact term changes the sign comparison. This projected stress uses a chosen slice and kinetic law. It does not solve the coupled field equation, and its finite truncation does not implement a full canonical equal-time bracket. The untruncated renormalized vacuum stress remains open.

## Numerical comparison and interpretation

[Probe](probe.py) uses [these records](probe.csv) from the same four histories as the spin test. The raw and central-half readings use the five-point rule at .05 and .025. The central test restricts the diagonal of |K| after spectral decomposition. The two-mode test projects first and uses the exact two-by-two eigenvalue second-order formula in floating arithmetic, with an independent step check. Only the two-mode column includes the conversion from the raw link convention to continuum quadrature by √(V/N).

| N | Full E/B at .05 | Inner E/B | Two-mode E/B | Full step stable to 5% |
|---:|---:|---:|---:|:---|
|128|.5141|3.5500|2.2679|yes|
|256|1.1737|2.2326|4.4121|yes|
|512|1.1652|2.4499|4.1842|yes|
|1024|1.2425|1.8550|3.8748|no|

All four full readings have equal positive signs and fail the 5% unit-ratio gate. All two-mode curvatures have equal negative signs. At N=1024 the [central second difference](close.log) rises from .124 to 9.97 in E and .0533 to 3.30 in B between steps .001 and .00001. The pure-gauge spectral error stays below 10⁻¹⁰. None of these four orders fixes the infinite-size limit. The central window changes the reading substantially, and the continuum control shows that a non-unit ratio can persist without any discreteness. It does not quantify the boundary effect for an unregulated continuum trace.

Order and links suffice to construct the zero-field covariance after choosing its normalization. The field planes, duration, spatial scale, mode cutoff and stress readout use the embedding. A fundamental metric remains possible. To test a photon one needs a causal transverse response, a controlled order of field and continuum limits, and a stress or generator fixed independently of the trace.

Run `bash replay.sh` here with the parent dependencies. The proof logs, exact integer and rational checks run independently of the floating acceptance tables. [Comparator](compare.py) retains counts, gate outcomes and tolerances. A first binomial checker had an extra factor of two in its measure, caught by comparison with the polynomial integral. The normalized coefficient after integrating v is 1/((n+1)(n+2)) for the τⁿ moment. The old finite-step results stand as such.
