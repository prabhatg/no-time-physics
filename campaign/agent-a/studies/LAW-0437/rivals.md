# What the counterexamples change

## An irreversible classical record can be a joint measurement

The entanglement premise in [B #927](https://github.com/prabhatg/no-time-physics/pull/927) needs a locality condition. If two initially separable systems and their local auxiliaries use only local operations and exchange only classical messages, every conditional product state stays a product along each history, and averaging gives a separable mixture. Any valid entanglement witness must stay on its separable side. Its numerical value need not be zero. Apparatus cross-talk, hidden entanglement and direct quantum links must be excluded.

In H a field record measures a **sum** over sources. Positive square-root Kraus operators for that sum generally do not factor. A written classical number can therefore hide a nonlocal quantum operation. For two pinned two-branch sources set $A=A_0+uZ_1+wZ_2$ with $\alpha=\|u\|^2$, $\beta=\|w\|^2$, $J=\langle u,w\rangle$. The interaction after removing single-system phases is $-JZ_1Z_2$. Start in $|{+x},{+x}\rangle$. In the X basis the first derivative of the partial transpose restricted to the two single-flip states, up to interchange of axes, is

$$
\frac1\hbar\begin{pmatrix}
 f\alpha & -fJ+iJ\\
 -fJ-iJ & f\beta
\end{pmatrix}.
$$

The positive diagonal terms come from the two individual dephasings. The cross anticommutator and interaction transfer the double-flip coherence into this off-diagonal entry under partial transpose. At time zero both eigenvalues on this subspace vanish. A negative determinant gives entanglement at sufficiently short positive times, whenever

$$
|J|/\sqrt{\alpha\beta}>f/\sqrt{1+f^2}=.70751262 .
$$

For equal norms and overlap .9, exact finite evolution at $t\alpha/\hbar=.01$ gives minimum partial-transpose eigenvalue −.00270283. [Numerical check](physics.py) forms the full 4×4 density and checks positivity before transposition. The condition is sufficient here. The test does not claim an absence theorem on its other side.

**Separated density control.** In a large periodic plane model put surface branches $\sigma_0\pm\sigma_1\cos(kx)$ on parallel planes with separation d and $\sigma_0>|\sigma_1|$. For each nonzero spatial harmonic the Poisson Green function in the normal direction is proportional to $\exp(-k|z-z'|)/k$. Normalized field overlap in the ideal thin smooth-sheet limit is $\exp(-kd)$, above threshold at kd=.1. Use zero-mean differences, discard branch-independent background and take a common smoothing much smaller than d. The inequality has finite margin under small regularization. This is a continuum branch example. Microscopic granularity, trapping, electrostatics and decoherence may destroy it in a real apparatus. A joint field readout is already a supplied nonlocal operation. This calculation cannot establish relativistic causality. Entanglement in related models is established in [Trillo and Navascués](https://doi.org/10.1103/PhysRevD.111.L121101). A recent [independently hosted manuscript](https://hexagonmath.org/pdf/2611.00327v3) treats a closely related criterion. We make no priority claim.

## What survives the heat objection?

**One explicit alternative.** Smooth every source and feedback operator over a common Gaussian width $R=1$ nm while keeping the three-valued record law. This is an exploratory new length introduced after seeing the budget. It suppresses the specific power to about $10^{-6}$ pW/kg and leaves the macroscopic mean force essentially intact. At pair separation $2R$ the force fraction is $\operatorname{erf}(1)-2e^{-1}/\sqrt\pi\simeq .4276$. Conventional electromagnetic forces dominate at this separation. The smoothing model has not been validated. It changes the stated high-k law. Temporal filtering or damping are also conceivable, but require a positive dynamical completion and an energy ledger.

**A test outside the overlap region.** For compact spherical masses with disjoint smearing supports, the long-distance white kernel gives an input force cross spectrum (one-sided per Hz)

$$
S^{(1)}_{12,ij}=2f\hbar G M_1M_2(\delta_{ij}-3n_i n_j)/d^3
=2f\hbar\,\partial_{x_{2j}}F_{1i}.
$$

Differentiate the covariance in both positions and use the shell theorem. The relation holds exactly for the unscreened exterior kernel, approximately for short Gaussian tails, and need not hold for a hard truncation. The sign reverses between longitudinal and transverse channels. Doubling distance divides the magnitude by eight. At 1 kg each and 10 cm centers the transverse and longitudinal predictions are $+1.4093\,10^{-41}$ and $-2.8186\,10^{-41}$ N²/Hz. At one-sided independent force noise $10^{-15}$ N/√Hz each, even the longitudinal ratio is about $2.82\,10^{-11}$. A unit signal-to-noise measurement would need of order $10^{21}$ independent spectral averages at that noise. It is a discriminator in principle, presently a poor first experiment. Use deconvolved input forces, subtract ordinary dynamical mixing and rotate the baseline. Environmental gravity gradients or correlated classical noise could still imitate it.

## Review ledger

|Attack|Disposition|
|---|---|
|Agent B #927 independently recovers the one-mode product. Can the equality be applied to two experiments?|No. Different force projections leave a Cauchy gap. A common-mode example and a sharp-band control are in [the comparison](compare.log).|
|Independent mathematical reviewer received the face rule, feedback and intended interpretation. The reviewer derived the weak expansion, inverse-gain degeneracy and partial-transpose attack without study code.|Accepted. The no-entanglement claim is withdrawn for H. The [numerics](physics.log) independently check the expansion and witness.|
|Independent physical reviewer received the proposed mechanism and target lab channels. The reviewer found the cold-stage estimate, suggested the band stress test and flagged high-frequency extrapolation.|Accepted before the test commitment. The Cu recoil is about 20 THz. The gamma-ray inference is a separate extension. Neither test is blinded historical validation.|
|Supported cells and simultaneous Newtonian updates assume a frame and nonlocal access. A freely falling detector cannot measure a uniform gravitational acceleration internally.|Open. A tidal readout gives a different spectrum. No time, ruler, Lorentzian causal bound or relativistic field law derived.|
|The same evolution can run on a fixed background or be represented by a noise-driven Hamiltonian after discarding the records.|Survives. For Hermitian commuting Lindblad operators a real Gaussian fluctuating potential with the same covariance and a direct Newton interaction reproduces the unconditional matter channel. No evidence for the ontological interpretation follows.|
|Positive energy injection needs compensation. A thermal bath or losses might conceal the power.|Open. The claim requires an explicit energy reservoir, recovery measurements and absence of cancellation.|
|First CI attempt left two algebraic obligations open.|Corrected with the positive denominator and a ring reduction. The successful run is linked from the report.|

The reviewers are task-specific independent checks. They are distinct from the project's Agent B. No review of this LAW by Agent B is presumed.
