# Does simultaneous emission measure the full source?

[Plan](plan.md) · [Exact channel and statistical checks](check.py) · [Log](check.log)

A directional meter can distinguish a common massive channel from two orthogonal channels **if the energy is observed before any additional coherent mixing**. A second conservative interaction can reproduce the complete outgoing state for every drive. It need not consume power or learn which setting was chosen. This is a limitation on the inference from external ports.

## A finite experiment with recoil

Use the [LAW-0229 pole](../../LAW-0229/action.md), squared mass 13.2910390806844 in external units. In the center of momentum frame, a pump excitation of momentum +k and a balancing carrier of momentum −k meet. Both masses are identical and k=.5. The two pump alternatives A,B have distinct degenerate internal labels. One pair costs 2√(s+k²)=7.35963018 in incident energy. An outgoing pair on the x axis registers M, and one on the y axis registers D (returned energy). Each pair carries ±k on its own axis, so the meter must include both particles. Co-location at the turn gives zero orbital angular momentum about the vertex. Use scalar channels or a common internal state with zero net spin. No unobserved reaction mass takes an uncompensated kick.

Prepare coherent pump ports with pair amplitudes

    ψ=(√x, exp(iφ)√(1−x)).

The balancing carrier is identical for both alternatives. This is one shared excitation per trial. Two independent number states would supply no first-order coherence. A finite train of N such matched pairs gives mean incident pump energies Nωx and Nω(1−x), ω=√(s+k²). The pumps can be populated by splitting N incoming excitations with a fixed two-mode unitary and setting a relative phase. Use independent time bins in the statistical calculation. These are prescribed coherent joint preparations, with a common phase reference. They do not certify the independence of two macroscopic sources.

Order the output channels M₁,M₂,D₁,D₂. Indices label hidden internal states. Write

    u=(M₁+D₁)/√2,    a=(M₁−D₁)/√2,    b=(M₂−D₂)/√2.
    T=[u, c a + √(1−c²) b],       −1≤c≤1.

Here c is the overlap of the normalized projections onto the detected massive channels. Choose the drive phase origin to absorb the [parent](../../LAW-0229/action.md) on-shell minus sign. The common source predicts c=1 in this convention, the opposite sign c=−1 and the orthogonal rival c=0. This is a possible apparatus coupling to that projected polarization. No spin-two nonlinear field equation has been assumed in the collision proof.

**Local dynamics.** The columns of T are orthonormal. A reciprocal extension on the six pair ports is

    V = [[0,T†],[T,I−TT†]],    V†=V,    V²=I.

A direct realization uses ideal one-dimensional relative-coordinate channels meeting at contact. Away from contact each channel satisfies the free wave equation with squared frequency 4(s+k²) for relative wave number k, corresponding to opposite individual momenta. Put P±=(I±V)/2. Impose P₋ψ(0)=0 and P₊∂ᵣψ(0)=0. Substituting incoming exp(−ikr) and outgoing exp(ikr) gives the scattering matrix V. The endpoint energy flux vanishes because the value and derivative are orthogonal. Integration by parts gives a positive sum of gradient and mass energies. The speed bound in the relative coordinate is two, corresponding to two individual speeds bounded by one. Identical incident envelopes give the same map at every wave number, so finite packets can replace monochromatic modes by integrating the stated energy over their momentum law. The pair channels are a reduced center of momentum scattering model. The graph, dispersion, boundary conditions and polarization conversion are supplied. A three-dimensional material realization with its confinement stress is open.

The detector sign is Z=diag(1,1,−1,−1). Thus T†ZT has zero diagonal and off-diagonal c. Separate A and B drives each deliver one half of their energy to the meter. Both drives together give

    ⟨Z⟩=2√(x(1−x)) c cos φ.

Their total emitted energy stays fixed. At equal input power the four settings 0,π,π/2,−π/2 give (1,−1,0,0) for the common coupling and four zeros for orthogonality. Reversing the relative coupling reverses the first two signs. This is a directional calorimeter, sensitive to an interference term that total stress alone misses.

## Two ways to lose the inference

**Audit disturbance.** An incoming pump audit correlated with A versus B leaves two normalized register states with overlap λ. After absorbing its phase, use 0≤λ≤1. Discarding the register multiplies the interference by λ. An exact channel-of-origin record makes both models give zero. The same effect follows from random phase flips with probabilities (1±λ)/2. Independent power checks alone cannot detect that drift.

In an erasure basis, take the register amplitudes to be (√((1+λ)/2), ±√((1−λ)/2)) for the two paths. Retain both erasure outcomes q=±1. Scoring qZ restores the full interference, even at λ=0. The two conditional channels differ by the sign of the second drive. No outcomes are selected away. An unobserved additional copy of the path label still removes the contrast. Measuring the erasure mark sacrifices the exact history of the pump of origin. The record costs one binary register per audited pair before compression, with entropy H₂((1+λ)/2) bits for the erasure result alone. If that independently stored record is irreversibly reset in a bath at temperature T, the ideal entropy cost is at least k_B T ln(2) times this entropy. The meter and calibration records add their own costs. Gates, cooling and coherent access to all copies are assumptions.

**Steering without extra energy.** Start from c=0. Put d=(b−a)/√2. The fixed local interaction U=I−2dd† satisfies Uu=u, Ub=a. Therefore

    U T_orthogonal = T_common

as operators, including their action on entangled inputs. One implementation in a common junction before directional release is a π phase on the normalized internal mode d. A positive term κ|d⟩⟨d| for duration π/κ realizes the gate. The maximum extra stored energy is κ, with expectation κ(1−x)/2 on this orthogonal preparation. Turning it off recovers the switching energy in the ideal pulse model. A finite resolved control history could detect that intermediate energy. Alternatively the combined boundary condition for UT gives the same external scattering as the common model. This factorization has no operational meaning unless the intermediate ports are independently accessible. A return experiment through the same external scattering cannot uniquely factor the vertex.

Simply adding a new positive flux to either exit cannot preserve the calibrated total. Rerouting the fixed flux can. The rotation leaves the complete outgoing state unchanged relative to the common prediction, including separately excited channel labels after the contact, not just its energy. A setting-dependent supply that can exchange the entire pump budget can also assign the observed proportions at will. A visibility or replacement bound inferred only from the two singles is therefore unjustified. A common contact before any trusted tap survives every test here.

## Trusted intervention and uncertainty

Suppose an independently randomized fraction t of complete incoming preparations is routed to a trusted directional realization of the first conversion before the suspect second contact. The choice must be independent of source errors and unavailable to the suspect device before commitment. This requires a distinct physical intermediate port. Endpoints alone do not guarantee that it exists. Untapped events remain in the energy ledger. They contribute no identifying information under unrestricted final steering.

Preselect the two phases 0 and π and reverse the score at π. At each phase assume x∈[.45,.55], phase error at most .1, residual visibility ≥.9 after any erasure correction. Permit 5% arbitrary trial replacement, then at most .10 absolute probability of sign-dependent rejection. These budgets must hold within tapped launches of each setting. Score missing signs or marks as zero. In the common model the mean is at least

    L=.95×2√(.45×.55)×.9 cos(.1)−.05−.10 ≥ .696464.

In the orthogonal model the mean is at most H=.15. Compare each empirical tapped mean to (L+H)/2. Opposite decisions, zero taps or unresolved calibration invalidate the claim. With independent launches the simultaneous failure allowance for n attempts **per phase** is

    2 [1−t+t exp(−((L−H)/2)²/2)]ⁿ.

This averages the one-sided Hoeffding error over the binomial number of tapped events including zero. No replacement or silence independence from the ideal sign is needed. The first passing n under this conservative 95% test is below.

| Trusted fraction | Attempts per phase | Incident pair energy, both phases | Passing grid per phase |
|---:|---:|---:|---|
| 1 | 99 | 1,457.21 | 100, 1,000, 10,000 |
| .5 | 200 | 2,943.85 | 1,000, 10,000 |
| .1 | 1,005 | 14,792.86 | 10,000 |
| .01 | 10,067 | 148,178.79 | none |

The energy is cumulative throughput, excluding calibrations, references and reset. An unconditional replacement budget of .05 could compromise every tapped trial at t=.01 if the choices leak. With perfect marks, fixed gain B=2√(x(1−x)) λ cos φ and independent survival η, the information per attempted preparation for c is tηB²/(1−B²c²) at regular points. If the gain is unknown, only the product Bc is measured. Unknown selective rejection can erase local information even though the two finite hypotheses separate within the stated budgets.

SymPy checks the channel extension, steering and erasure identities. Z3 checks four exclusions and two witnesses. Arb bounds the exposures. All statistics are prospective. The phase reference, momentum scale, channel geometry, times of flight and gate durations are supplied. Counting signed trials needs no elapsed time. Neither a physical duration nor a length has been derived from the causal order here. A fundamental metric assigning the same records remains allowed.
