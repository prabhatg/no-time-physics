# The hilltop cannot supply both the measured spectrum and a timely exit

**Conditional exclusion.** The canonical hilltop at range 2M misses the observed scalar amplitude by at least 8.42×10²¹ in power on its prepared growing branch. Changing only the field range creates a second obstruction. If the leading vacuum formula matches the amplitude and tilt, even reaching 1% of the distance to the minimum takes over **1,435 e-folds** after the pivot. The entire expanding history to today allows fewer than 63 in this cosmology. This second test uses an exact nonlinear background comparison once the perturbation approximation has fixed the pivot state. A transition that changes the potential early, a second clock, a different quantum state or new fluctuation dynamics could evade it.

[Design](protocol.md) · [Frozen checksum](freeze.sha256) · [Calculation](pivot.py) · [Results](pivot.log) · [Proofs](Pivot.lean) · [Axioms](Pivot.log)

## Independent audit of the proposed dynamics

I received the parent equations and the previous [spectator calculation](../../LAW-0247/inflation/README.md). I used the same analytic vacuum convention with a new range test, then checked the parent equations against my normalization. No dark yield or final trajectory was used. This is internal mathematical review. The data comparisons use existing sky measurements.

In Jordan proper time let V=A(1−q²)², φ=Fq, A=(1500 GeV)⁴=3M²H₀² and M=2.435×10²⁷ eV. Near the top, friction from transfer is quadratic in q. Write α=12M²/F², λ(3+λ)=α with λ positive. The linear solution in de Sitter e-folds N is q=a exp(λN)+b exp(−(3+λ)N). Its growing coefficient depends on **both** records

    a = [(3+λ)q + dq/dN] / (3+2λ)     at N=0.

For example, at the same q, zero velocity gives a/q=(3+λ)/(3+2λ) while the growing preparation gives unity. The exit shifts by ln[(3+2λ)/(3+λ)]/λ in the linear asymptote. The full phase-space point must be on one orbit to justify a common shift through reheating. The exact homogeneous zero mode never leaves the hilltop, and stochastic onset there lies outside this deterministic preparation.

Assume a canonical minimally coupled field in the Bunch–Davies vacuum, negligible early mixing and negligible dissipation noise. In the stationary limit the curvature of the potential is −αH₀². The mode index is ν=3/2+λ. The small-argument term of the Hankel solution gives rms growing fluctuation Cν H₀/(2π) extrapolated to horizon exit, with Cν=2^λ Γ(ν)/Γ(3/2). The field and perturbation subsequently grow at equal rates. For a single trajectory ending on a common radiation-density slice, the [separate-universe approximation](https://arxiv.org/abs/astro-ph/0504045) gives

    ζ = −ln(1+δφ*/φ*)/λ
    A_s = [Cν H₀/(2π λ φ*)]²,    n_s = 1−2λ,    f_NL(local) = 5λ/6.

The local coefficient uses the quadratic term for a Gaussian growing amplitude. The power law uses d ln k=dN in the de Sitter approximation. The common shift gives δln(ρ_c/s)=0 once the yield has settled. This leaves independent scalaron modes, rate changes, baryon fluctuations, intrinsic non-Gaussianity and microscopic noise unaccounted for. No actual radiation-era transfer is implied by the vacuum calculation.

For F=2M one gets λ=0.791288, n_s=−0.582576 and f_NL≈+0.6594. At q≥10⁻¹⁶ the initial 487 GeV field already exceeds the required 5.31 eV. The maximum A_s is 2.494×10⁻³¹ under the formula. The classical drift per e-fold exceeds one logarithmic band of growing fluctuations by over 2×10¹⁵. This is a scale-by-scale diagnostic, with no claim about infrared modes before preparation or the diffusion of a field sitting exactly at the top. A pivot about 31.9 e-folds **before** preparation would give the target amplitude in a backward extrapolation and leave the tilt unchanged. The linear estimate to q=.01 is 40.74 e-folds from preparation. At k/(aH)=.001 the direct Hankel amplitude differs from its growing approximation by under 2×10⁻⁷ relatively.

At m=5 meV, H₀=0.533485 meV, Φ=1+4(H₀/m)² and H_E=H₀/√Φ, the tensor power 2H_E²/(π²M²) is 9.303×10⁻⁶³. It gives P_t/A_observed≈4.43×10⁻⁵⁴ **only if another mechanism supplies the observed amplitude**. With the minimal prediction the ratio is at least 3.73×10⁻³² and the scalar spectrum has already failed. The stationary gravity scalar has imaginary index iμ, μ≈9.252. The [earlier Hankel-series bound](../../LAW-0247/inflation/README.md) gives a canonical rms <4.62×10⁻¹⁵ eV per logarithmic interval 15 e-folds after crossing. The free heavy field decays with a blue long-wavelength envelope. Resonant or coupled conversion would require another calculation.

**Sensitivity.** [Planck 2018](https://www.aanda.org/articles/aa/pdf/2020/09/aa33880-18.pdf#page=19) gives ln(10¹⁰A_s)=3.044±.014 and n_s=.9649±.0042. [ACT DR6 with Planck, lensing and DESI Y1](https://arxiv.org/abs/2503.14452) gives n_s=.974±.003. The tilt miss exceeds 1.54, so no improved precision is required within this mapping. These overlapping ΛCDM compressions are comparisons, not independent likelihoods or a Gaussian extrapolation to such extreme tilts. A separately **calibrated** timing field with λ=.0175 and pivot value 107.25 eV passes the amplitude and tilt screens, giving f_NL=.01458. It would need a mechanism that actually controls this trajectory. Merely adding an uncoupled spectator does nothing. The [Planck local uncertainty](https://arxiv.org/abs/1905.05697) of 5.1 is about 350 times this signal.

## Why increasing the field range is insufficient

Keep H₀, m and the vacuum prescription. Permit 0≤Γ/H₀≤q², an initially empty bath, the initial stationary scalaron and arbitrary positive starting q on the growing preparation at or before the pivot. Require |ln(A_s/2.1×10⁻⁹)|≤.05 and .94≤n_s≤.99. The Arb interval over λ∈[.005,.03] gives Cν<1.1 and φ*<500 eV. Since F>10M this implies q*<2.054×10⁻²⁶. This step assumes the de Sitter perturbation formula. The following bound does **not** extrapolate slow roll to the end.

Write τ=H₀t, x=mt, u=H₀/m, h=H/H₀, z=d ln q/dτ, g=Γ/H₀. In units of A let v=(1−q²)², K be kinetic energy, b the bath energy, θ its trace with |θ|≤b. Until q=.01 assume provisionally .9≤h≤1.1. Then

    dz/dτ = α(1−q²)−(3h+g)z−z².

The vector field points inward at z=.0045 and .034, with z initially λ inside. Hence d ln q/dN<.038. The initial K=2λ q²/(3+λ) gives E=v+K+b≤1. Since dE/dτ=−h(6K+4b−θ)≤0, one has .9998≤E≤1 and |4v−2K+θ−4|≤12q².

To close the provisional bound set δ=Y−4u² and V_Y=dY/dx. Then

    δ_x=V_Y,    (V_Y)_x=D−δ−3uhV_Y,    D=u²(4v−2K+θ−4).

The radius r=143q² grows with r_x>12u²q²≥|D|. At a first contact δ²+V_Y²=r² the derivative of the left side is at most 2r|D|, strictly below 2r r_x. The initial error vanishes, so |δ| and |V_Y| stay below .0144. For .106<u<.107 the positive root of

    (1+Y)h²+(V_Y/u)h=E+Y²/(4u²)

lies strictly between .9 and 1.1 on that entire box. This closes the bound by continuity. The necessary ln(.01/q*)/.038 exceeds 1435. This fails the predeclared 40 e-fold test. **Exploratory strengthening** uses a₀=1, k*=.05 Mpc⁻¹, k*=a* H* in natural units, and H*≤1.1H₀. Even ln(1/a*)≤ln(1.1H₀/k*)<63. A post-pivot contraction, a new end surface or an independent source changes the premises.

## Verification and scope

[Lean](Pivot.lean) proves the cone speed and inward derivative inequalities, the mode projection identity and the incompatibility of the log-growth and pivot bounds. [Z3](pivot.py) checks 11 UNSAT polynomial queries and one SAT alternate momentum. Arb runs at 128 and 192 bits with common outward decimal enclosures. The equations, first-contact argument, interpretation of a quantum state and perturbation transfer remain analytic assumptions or derivations outside Lean. The test supplies a metric clock, quantum normalization and a comoving ruler. A different fundamental metric reproducing the records remains possible. Run `bash replay.sh` with the parent environment or `bash replay.sh --skip-lean` for the arithmetic alone.
