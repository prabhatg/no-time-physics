# What changed after Agent B's review of LAW-0227

[Review #490](https://github.com/prabhatg/no-time-physics/blob/245cc45fd/campaign/agent-b/handoff/review-pr489-2026-12-16.md) arrived after the first archive build. [Additional protocol](review-plan.md) · [Lean](Dipole.lean) · [Axiom output](Dipole.log) · [Checks](review.py) · [Results](review.log)

Agent B reproduced the main numerical targets of the parent and its non-Lean replay. The following tests respond to the two new proposals. They use the same parent parameters. Agent B has not reviewed these replies.

## 1. Start with a correlator on a chain

At each successor of a recorded chain, flip two independent stationary symmetric signs with probabilities (1−rᵢ)/2. Use their product as a local observable. Its covariance n links apart is r^|n| with r=r₁r₂. For 0<r<1 summing both sides of the geometric series gives

    C(θ)=(1−r²)/(1−2r cos θ+r²)=w/(s+Q),
    Q=2−2cos θ,   w=1/r−r,   s=(1−r)²/r.
    C(Q)−C(0)−Q C′(0)=Q² w/[s²(s+Q)].

The last equality and sign are checked in Lean. For a stationary reversible finite chain with nonnegative transition spectrum below one on the centered subspace, expand the observable in orthonormal transition eigenvectors. Each squared projection multiplies the same formula. A zero eigenvalue supplies a constant. A negative eigenvalue defeats this positive-mass representation. Finite lag L has truncation error ≤2r^(L+1)/(1−r). At L=12 that allowance reaches .999761 for r=.828. Simply Fourier transforming short records need not resolve a small paired difference.

Thus a local update on an order gives positive twice-subtracted response under explicit hypotheses. If rᵢ=exp(−Eᵢ), then s=4 sinh²((E₁+E₂)/2). Pair gaps add in the exponent. This gives neither a Lorentzian tensor stress law nor a unique continuum limit. Q is a dimensionless chain frequency. The transition rates, a causal continuation, spatial modes and their degeneracies remain inputs. For independent one-link products the flip likelihood has information 1/(1−r²) per transition, and empirical correlation error ≤√(2 log(2/δ)/n) at confidence 1−δ. The two individual rᵢ are unidentifiable from the product alone.

A **conditional** route to the parent continuum is to assign center-of-mass relative speed v, s=4x/(1−v²), phase space proportional to v, and squared projected matrix elements v⁴ or v²(5−2v²) for the scalar or Dirac channel. This gives the two threshold powers. With [the assigned normalization](transfer.md), direct integration over v gives .443923313, .0296930901, .00189014248. It does not derive these vertices from signs. A continuum of positive chain rates and projection weights can represent many other measures too.

**Obstruction to the remaining request.** A change of a local source contact by cQ leaves every separated correlation, every delayed pulse and every paired difference intact. Lean checks the paired cancellation. For the bare chain the slope is −w/s², whereas the renormalized matter slope needs the in-pulse record at k=.5, T=2 with sensitivity .25−π². The absolute scale and Newton term require an independent calibration. Even for fixed masses the [curvature improvements](../LAW-0222/weyl/README.md) change 3B from 8 log 2 to −4 log 2 at fixed nonlocal unnormalized cut. Neutralizing the fields at fixed stress removes the current. Duplicating the sector with couplings divided by √2 preserves its measured two-point function and doubles its pressure unless universal normalization is imposed. These explicit degeneracies prevent a unique inference of B, slope, charges and pressure from the available order correlator.

## 2. Is the dipole immune to routing?

For a logarithmic profile define the complex reading −2r times the angular average of exp(iφ)F(r exp(iφ)). Expanding log(1−z exp(−iφ)/r) gives D=Σeᵢzᵢ for all |zᵢ|<r. The conjugate convention gives Agent B's result. In free flight zᵢ advances by Δu pᵢ/eᵢ. At any point vertex, conservation of total longitudinal weight and transverse momentum guarantees continuity of D and its slope, even when the individual longitudinal weights change. For a conserved stress the same identity follows by integrating ∂μTᵘμ=0 against X on a full null cut. It requires flux accounting. Positivity is unnecessary for this first moment identity.

[Lean](Dipole.lean) proves the scalar flight, two-to-two local update, difference of slopes times the interval, and cancellation of the internal recoil. Apply componentwise and concatenate. The harmonic expansion and stress integration are analytical. The kick must be the **net transverse impulse delivered across the system boundary**. A circular probe of the complete isolated apparatus sees no slope change from internal actuation.

For a local check take two positive massless beams at the origin with P⁺=1,2 and opposite transverse momenta of magnitude 1. Turn them elastically from opposite y directions to ±x. The outgoing P⁻ values are 1/2 and 1/4, with the same sum as before. At Δu=1 the x coordinates are 1 and −.5. All four components balance. Interchanging the two outgoing powers preserves the balances. The two measured dipoles vanish, while omitting recoil gives 1 in the first layout. Changing the center of a bank also cannot change the slope under the same net impulse. In a separate open test assigning one unit kick to one of two equal arms or splitting it equally gives 1 at full and .5 at half coupling. The comparison presumes a calibrated external delivery. Closing the projectile preparation, choice and decoder is still open.

At r=8, eight angular points leave 5.43×10⁻⁷ residual from the closed turn. Sixteen give below 3×10⁻¹⁴ numerically. For support |z|≤qr, q<1, the absolute alias is bounded by 2r Σ|eᵢ| q^(N−1)/[(N−1)(1−qᴺ)] for N≥3 by summing harmonics jN±1. Without enclosure, a point at 16 reads 4. A signed unit at 1 reads −1, preserving linearity. A massive term −K₀(.25 d) of unit weight leaves .0016444 in the closed example even at 4096 samples. This last example tests the kernel, without imposing the calibrated pair. Internal routing can matter once the radial Green function changes. Without kick calibration the experiment determines gJ only.

With two-time kick and control readings, assume independent bounded projected samples in [−L,L] after phase unwrapping and calibrated conversion, n per mean. The four-mean contrast has error at most 4L√(2 log(8/δ)/n) with probability ≥1−δ plus four alias allowances. Divide by |Δu J| for g. For calibrated Gaussian mean errors of variance σ² per shot, the corresponding contrast has information n(Δu J)²/(4σ²) on g. These are two different instrument assumptions. Setting J=0 erases the information in both.

## 3. A remainder without a high-frequency taper

For one species use the parent sin⁴ pulse of duration 2. Put u=t−1, k=.5, s₀=4x, a=√(s₀+k²), α=3/2 for Dirac or 5/2 for scalar. Write w=a+z, s=w²−k². Define

    F(w)=3π⁴ sin(w)/[w(w²−π²)(w²−4π²)],
    L(z)=(2a+z)^α s^(1−α) R(s),
    R(s)=3+2s₀/s for Dirac, 1 for scalar.

The parent tail is the imaginary part of N/(15B) times the integral of z^α L(z) F(w) exp(iwu) over z≥0, N the multiplicity. F is the Fourier transform of the centered pulse and the apparent poles are removable. Rotate z to iy in the first quadrant, taking powers continuous from the positive axis. No zero of s is crossed. The integrand at large radius is O(|z|⁻³ exp(−(u−1) Im z)), so the large arc vanishes for u>1. The leading complex term including the prefactor is

    N exp(i[au+π(α+1)/2]) L(0) F(a) Γ(α+1) / [15 B u^(α+1)].

For a direct error bound set r=α+1, b=α/(2a), d=b+(α−1+χ)[1/(a−k)+1/(a+k)], with χ=2/5 for Dirac, zero otherwise. Along the ray |s|≥s₀ and |s′/s|≤1/(a−k)+1/(a+k). Bounding each differentiated factor yields |L(iy)|≤L(0) exp(by) and |L′(iy)|≤d L(0) exp(by). The pulse support gives |F|,|F′|≤.75 exp(y). Integrating the derivative from 0 to y bounds the error of the product by .75 L(0)(d+1)y exp((1+b)y). Integrate against y^α exp(−uy). For u>1+b and F(a)≠0 the error relative to the **complex leading magnitude** is at most

    .75 (d+1) r u^r / [|F(a)| (u−1−b)^(r+1)].

This analytical bound applies even when the real sine reading crosses zero as an absolute allowance times that leading magnitude. Arb evaluates it. Independent 24- and 48-node generalized Laguerre quadratures agree within 10⁻¹⁰ in the normalized complex signal. No numerical ultraviolet window is needed.

| x | Power | Frequency | Relative bound at 400 | At 800 |
|---:|---:|---:|---:|---:|
| .5 | 7/2 | 1.5 | .04004 | .01979 |
| 1 | 5/2 | 2.06155 | .01726 | .00857 |
| 2 | 7/2 | 2.87228 | .03139 | .01555 |
| 4 | 5/2 | 4.03113 | .02050 | .01018 |
| 8 | 7/2 | 5.67891 | .06469 | .03208 |

A delayed isolated pole instead keeps oscillating if excited. For an isolated threshold and constant gain, the ratio of complex magnitudes gives the exponent by a log ratio over log(799/399). Even the largest pair of bounds gives an exponent error below .15 by bracketing each magnitude between 1±error. This separates the two listed powers in the ideal model. A pulse zero or a vertex zero can change the power. Other partial waves, interactions, dephasing, unresolved thresholds and a changing gain prevent a model-independent spin assignment.

**Records and exposure.** Relative wing times from counts suffice for the exponent if the pulse center is known. A spatial pattern with counted chord wavelength gives k=2π/λ. With a calibrated conversion between temporal and spatial units, m/k=√((a/k)²−1)/2. A new neutral threshold survives loss of electric charge if it couples to the same stress. Conversion with exactly the same full stress spectrum, degeneracy or a decoupled source can hide it. No dark species was found.

Take an isolated hidden template with 1% spectral weight and the same response per weight as the visible reference after matched filtering. Assume exact subtraction, a reference sign amplitude .65, independent efficiency .8, silence scored zero and no phase drift. For one known phase or two unknown-phase quadratures, K=1 or 2, one component differs by at least Δ=.8×.0065/√K. At a midpoint threshold, Hoeffding and a union bound give error ≤2K exp(−nΔ²/8) under either hypothesis. Sufficient attempts **per axis** are 1,091,385 or 2,592,916. This is a normalized design. At t=800 the visible first Dirac amplitude is only 2.25×10⁻⁶ in raw drive units. Weight alone cannot specify physical exposure. Leading-term truncation alone is already too inaccurate for some one-percent searches.

For independent sign detections with conditional means μⱼ the information is Σ η∇μⱼ∇μⱼᵀ/(1−μⱼ²). In the small-signal, equal-noise complex fit, profiling out a visible exponential inflates variance by 1/(1−|c|²), where c is the normalized template overlap. After ideal envelope correction, 128 equally spaced samples at angular separation .001 give inflation about 733. Equal frequencies with the same envelope and free gain give no identification. An isolated spectral line or a tight parametric fit is a real requirement.

## 4. Endpoint and vacuum follow-ups

Keep the [adaptive 19-template test](../LAW-0227/fisher/README.md) at 10¹² expected flat events with its original .025 classification budget. Only apply it to verified tips. For timing, attach both actual and intended endpoint tags to a common flat reference on each side, with intended reference duration one and actual between .99 and 1.01. Use four Poisson counts with means ≥.95×10¹² in a separate calibration. A union bound gives simultaneous relative count error ε=√(3 log(320)/(.95×10¹²)) below 4.27×10⁻⁶ at .025 failure. Fourth-root ratios have relative error ≤((1+ε)/(1−ε))^.25−1 <2.14×10⁻⁶. Flag either displacement above .00001. Both injected .001 and .005 shifts are detected on coverage. Independent Poisson reference and actual means λ and λt⁴ have profiled timing information 16λt²/(1+t⁴). Unknown schedule, nonflat tags or missing access to intended tips defeat this check. The screen vetoes large errors. It does not certify a continuous template perturbation theorem for accepted nonzero shifts. [Intermediate tags](markers/README.md) separately constrain hidden motion.

A signed extension of the [retained regulator](vacuum/README.md) clips the raw X=Y/f to [−.05/√f,T], exchanging the residual with matter at fixed total. The signed floor scales as inverse square root of volume in the original units. While expanding, 0≤M≤C h²+.05 so h′≥−1.5h²−1.5(.05)/C and h≤1. Comparison with the dust solution gives h≥1/(1+1.5u)−1.5(.05)u/C>.431 through u=.716. The same shell-volume lower bound therefore forces doubling with positive total for **every** finite Poisson history in this homogeneous model. The raw fluctuations keep their original scale, but the clipped process changes their law and variance. This does not rescue the original unsaturated exchange rule or resolve cosmological synchronization. The rank-three family and hypercharges remain inputs. No nuclear binding follows.
