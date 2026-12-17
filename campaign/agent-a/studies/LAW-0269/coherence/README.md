# Identical joint number records, different radial return

**Even the complete distribution of angular occupation numbers can miss a coherent conversion.** In the resonant seven-mode Hamiltonian one choice of pair phases produces exactly zero radial quanta for every time. Another choice with the same number distribution returns at least 49.3% of the energy at a specified time for every n≥100. Both statements include depletion and inverse conversion. With the stated weak dephasing the bounds become ≤4.57% versus ≥44.36%. These are prepared-state counterexamples. The comparison does not infer which state follows an actual cosmological descent.

[Design](design.md) · [Coherence test](bounds.md) · [Measurement extension](channel.md) · [Arb and exact arithmetic](certify.log) · [Unitary results](sector.log) · [Dephasing results](noise.log). Run `bash replay.sh`. The replay also checks the [original hashes](original.freeze) from before removing one trailing space on each protocol’s third line. This folder uses analytical operator identities, Arb scalar enclosures, exact integer checks and numerical finite-dimensional evolution.

## The same action and a finite shell

Use the leading [complex-field action](../../LAW-0268/analytic.md) near its minimum, σ=r−f and a=fθ. The angular term is (1+σ/f)²(∂a)²/2. Its first interaction is σ(∂a)²/f. Neglect the tiny cold angular mass and trace breaking during this calculation. The angular field is a real massless mode with no winding. Use a flat periodic cube of side 4π/m, volume V, radial frequency m=√32 G²/f and six traveling angular modes at momenta ±kᵢ along the three axes with |kᵢ|=m/2. These are the complete first shell. Denote annihilators by aᵢ,bᵢ and the homogeneous radial annihilator by c.

For each opposite pair the on-shell vertex is 2k₊·k₋/f=m²/f. Standard unit-normalized finite-volume modes give coupling magnitude λ=m²/[f√(8m(m/2)²V)]=√[m/(2V)]/f. A phase change of c fixes its sign. Retain only resonant three-wave terms. The interaction-picture Hamiltonian is

    H = λ(c†P + P†c),       P = Σᵢ Pᵢ,       Pᵢ = aᵢbᵢ.

Every difference aᵢ†aᵢ−bᵢ†bᵢ is conserved. Start at zero differences and zero radial occupation. Write pᵢ for either occupation on axis i, p=Σpᵢ, and j=c†c. Then p+j=n is conserved exactly, with free energy mn, zero momentum and [H,H_free]=0. The calculation retains number-changing depletion inside this space. Self-interactions outside this resonant normal form are discussed below.

## Two preparations, one calibration

Define

    Cₙ(p⃗) = n! ∏ᵢ uᵢ^pᵢ / pᵢ!,       |uᵢ|=1,
    Zₙ = Σ_{Σpᵢ=n} |Cₙ(p⃗)|²,
    |ψₙ(u)⟩ = Zₙ^(−1/2) Σ Cₙ(p⃗) |p₁,p₁;p₂,p₂;p₃,p₃;0⟩.

Use aligned phases u=(1,1,1) and cancelling phases u=(1,ω,ω²), ω=exp(2πi/3). Whole angular counting distributions including all diagonal moments agree. The one-body matrix has diagonal n/3 and no off-diagonals because a single-particle transfer would leave the paired sector. Anomalous single-pair expectations vanish by number conservation of the initial state. Thus the free unequal-time two-point function, mean stress, isotropic pressure ratio 1/3 and total occupation coincide. The equal-time angular bilinears agree also when multiplied by a common independent radial operator. This statement excludes the subsequent interacting history and stress fluctuations. The phase-sensitive observable involves four angular operators, ⟨Pᵢ†Pⱼ⟩ for i≠j.

For any lower vector q summing to n−1, the exact amplitude obeys

    (qᵢ+1) Cₙ(q+eᵢ) = n uᵢ Cₙ₋₁(q).
    P |ψₙ⟩ = n √(Zₙ₋₁/Zₙ) (Σ uᵢ) |ψₙ₋₁⟩.

The cancelling preparation is annihilated by H, including its inverse term. The aligned preparation has initial A=⟨P†P⟩/n²=9 Zₙ₋₁/Zₙ. Also Σ⟨pᵢ²⟩=3 n² Zₙ₋₁/Zₙ. Since Σpᵢ²≥n²/3 this gives A≥1. [Exact checks](certify.py) include all lower vectors up to n=100 at the specified sizes.

A weaker selection survives the full scalar Hamiltonian in a cubic box with symmetric boundary and regulator. The 120° rotation sending axis 1 to 2 to 3 to 1 has eigenvalue ω^(−n) on the cancelling state. Any exclusively homogeneous radial final state with all remaining fields in a rotation-invariant vacuum has eigenvalue 1. If 3 does not divide n its transition amplitude is exactly zero by rotational symmetry. This does not forbid partial conversion into radial modes with nontrivial angular or recoil excitations. Dephasing environments can also carry the rotation character.

## Nonlinear exchange without a classical pump

Put T=λ√n t, z=⟨j⟩/n, Ω²=8+10/n. The identities [P,P†]=2p+3 and [p,P]=−P imply that C=p(p+2)−P†P commutes with P and P†. It is nonnegative since for any fixed-p vector, Cauchy on the three amplitudes gives ||Pψ||²≤p(p+2)||ψ||². Explicitly, for each q summing to p−1,

    |Σᵢ(qᵢ+1)ψ(q+eᵢ)|² ≤ (p+2) Σᵢ(qᵢ+1)|ψ(q+eᵢ)|².

Summing over q yields the asserted bound. The double commutator gives

    z″ = 2⟨P†P−j(2p+3)⟩/n²,
    z″ + Ω²z = 2A + 6⟨j²⟩/n²,       A=1+2/n−⟨C⟩/n².

For a radial vacuum z(0)=z′(0)=0. Until T*=π/Ω the sine Green function is nonnegative. Dropping the last term gives z(T*)≥4A/Ω². In particular z(T*)≥4/8.1>.493 for all n≥100. No quantum to classical replacement, molecular chaos or large-n limit enters this bound.

[Exact-basis numerical evolution](sector.py) absorbs a phase (−i)^j so the generator is real antisymmetric. At each upward edge pᵢ decreases by one and the matrix element is pᵢ√[(j+1)/n]. The reverse edge carries the opposite sign. Sparse exponential action verifies normalization and compares against the bound. Values below are rounded. A grid peak is the highest sampled value on T=0,.025,…,3.

| n | Basis size | Aligned z(T*) | Grid peak | T at grid peak |
|---:|---:|---:|---:|---:|
| 1 | 4 | .91919 | .99994 | 2.725 |
| 4 | 35 | .65762 | .77582 | 1.375 |
| 12 | 455 | .63835 | .78992 | 1.625 |
| 24 | 2925 | .64096 | .82960 | 1.775 |
| 48 | 20825 | .64350 | .86816 | 1.950 |

The cancellation is exact in this sector. It is not absence of energy or lack of opposite directions.

## Two finite-coherence tests

**Preparation uncertainty.** Apply independent Gaussian phase errors with variance v to each uᵢ. The mean squared sum of phases is 3+exp(−v)(|Σuᵢ|²−3). At rms .1 rad the aligned and cancelling initial responses are .99337 and .003317 times the ideal aligned response. Uniform independent phases give the same mixture for both. If a projective number measurement resolves the initial p⃗ and discards its outcome, it also destroys these coherences. A simultaneous claim to have read every initial occupation and preserved the interference on the same copy would require another measurement model.

**Phase diffusion during exchange.** Independently damp the three pair coherences with generator −(d/2)Σᵢ[pᵢ,[pᵢ,·]] in T units. In physical time γ=dλ√n. This channel preserves p+j and free energy. In this model ⟨H⟩ starts at zero and its only change is damping at γ/2. Dephasing is supplied and does not represent derived plasma scattering.

The dissipator damps each elementary transfer amplitude at d/2 and cross terms Pᵢ†Pⱼ at d for i≠j. Thus

    z″+(d/2)z′+Ω²z=2A(T)+6⟨j²⟩/n²,
    A′=−d ⟨P†P−Σ pᵢ²⟩/n².

Use 0≤P†P≤p(p+2) and p²/3≤Σpᵢ²≤p². Then −d(2/3+2/n)≤A′≤d. For the cancelling preparation A(0)=0. Since j²≤nj, one has z″+(d/2)z′≤2dT, hence z(T)≤dT³/3. For aligned phases, n≥100 and d≤.1, A(T)≥1−.1(2/3+.02)T up to T*. The damped Green function is exp(−dT/4) sin(νT)/ν with ν²=Ω²−d²/16. On this interval sin(νT)/ν≥sin(ΩT)/Ω by the decreasing sinc function on [0,π]. Substituting the worst factors with T≤π/√8 gives the following [Arb enclosures](certify.log).

| Record at T* | Aligned | Cancelling |
|---|---:|---:|
| Mean radial energy fraction | ≥.44367 | ≤.04568 |
| Probability that j/n≥.2 | ≥.30458 | ≤.22839 |

For the last row use the bounded variable j/n∈[0,1]. Its tail at c=.2 is at least (z−c)/(1−c) and at most z/c. This provides a conditional probability comparison before postselection. Resolving the event requires a radial readout gate and known n. A coupling that reads n via conserved total free energy need not distinguish the separate axes. Detection loss, background, and failures to prepare the states would require a detector response. Silence cannot be assigned to a dark preparation without that calibration.

[Density-matrix check](noise.py) at n=4 uses two solver tolerances. Only the real symmetric part is required for diagonal observables under this real generator. At d=.1 the aligned, cancelling and initially counted means are .63219, .00837 and .20499. At d=100 they are .01602, .01555 and .01571. Fast diffusion suppresses both sources and almost erases the contrast. Roundoff gives residuals below 10⁻¹⁵ for the exact cancelling state at d=0.

**Exploratory decision cost.** Take 2000 independent identically prepared copies with successful preparation certified separately. Model a binary readout of the threshold event with true positive probability .80 and false positive probability .01. Count every valid trial, including false negatives. The two guaranteed positive-record rates are separated by at least .79 times the ideal gap. Use their midpoint .220524 as the dividing rate (441 positive readouts classify as cancelling, 442 as aligned). A Bernoulli variable has centered log moment generator bounded by t²/8 because its tilted variance is at most 1/4. Independence and exponential Markov at t=4δ bound the chance of a one-sided deviation δ by exp(−2×2000 δ²). The smaller distance to the discrete decision boundary is at least half the exact rate gap. The resulting worst-case probability of misclassification for either state is below .02667 under these assumptions. With an ideal threshold readout it is below .00301. This synthetic exercise has no cosmological ensemble of 2000 authenticated copies.

## Scale and missed radial momenta

For the inherited f²=.938272 × 2.435×10¹⁸ GeV², G=1555848.307 GeV and m=√32 G²/f, the energy density parameter is e=mn/(VG⁴). Thus n≈1.7263×10¹² e and λ√n/m=√e/8. In the minimal cube e=.5 corresponds to about 8.63×10¹¹ pairs. The all-n proof avoids extrapolating the small numerical matrices. At that density the comparison time is about 12.57/m and the .1 diffusion screen requires γ⁻¹≥113.1/m. At e=.0001 the corresponding values are about 888.6/m and 8000/m. Expansion over these intervals is tiny at the prior H₀, though expansion, finite volume and detuning could matter at longer times. These are ideal preparations. Their occurrence probabilities in the inherited descent have not been measured.

On this same shell two parallel quanta have zero derivative vertex. Two orthogonal ones have a vertex m²/(2f), total momentum m/√2, output frequency ω=√(3/2)m and detuning Δ=ω−m≈2036 GeV. Their coupling is λ√(m/ω)/2. The twelve distinct orthogonal sums give orthogonal outgoing modes. In a **first-order undepleted probe** with sharp start and stop the oscillatory time integral has magnitude ≤2/Δ. Consequently the angular annihilation term into these radial momenta contributes at most

    (ω/m) (λ²m/(4ω)) (4/Δ²) (4/n) ⟨Σ_{i<j} pᵢpⱼ⟩
      ≤ 4 λ² n /(3Δ²) = e/[48(√(3/2)−1)²].

This probe gives the same value for both number distributions. Its ceiling is .20623 at e=.5 and .00004125 at e=.0001. A detuned energy measured at finite time can be reversible dressing. The expression is not a bound on subsequent nonlinear loss. The half-energy ratio λ√n/Δ≈.393 is too large to assume uniformly negligible corrections. At e=.0001 it is ≈.00556. In larger boxes additional near-resonant angles can enter. Counter-rotating terms, angular scattering, radial self-interactions, finite lifetime, visible channels, production of other momenta, and the nonlinear metric in field space can destroy the ideal cancellation. They are missing from the resonant theorem. The measured stress of the short lattice history does not fix these quantum phases.

The conditional times use an externally normalized frequency and coupling. The spatial test fixes a separate periodic side and its Fourier shell. Reading cycles or opposite momentum counts does not generate the absolute duration or length from order. A fundamental metric producing these records remains admissible.
