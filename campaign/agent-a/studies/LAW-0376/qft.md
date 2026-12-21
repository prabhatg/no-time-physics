# Can equilibrium fluctuations predict the entire force on a drive?

[Prediction before evaluation](qftplan.md) · [Exact algebra and Arb](qft.py) · [Output](qft.log)

**Two passive devices with identical complete clamped equilibrium fluctuations can exchange different amounts of work between their drives.** The difference is a reversible coupling of the probes. The nonlocal retarded force in the stated conjugate channels remains recoverable given a complete thermal spectrum, a known source law and known subtractions.

## Separate three measurements

Let $f_i$ be externally controlled displacements. Measure the force on each actuator $F_i=-\partial H/\partial f_i$, and linearize the mean around $f=0$. Write $B_i=F_i(0)$ and use $e^{-i\omega t}$ for a drive, $e^{i\omega t}$ in the Fourier transform. For an ordinary Hamiltonian without drive derivatives the response is

$$
\chi_{ij}(t)=\frac{i}{\hbar}\theta(t)\langle[B_i(t),B_j(0)]\rangle
 -\langle\partial_i\partial_j H\rangle\delta(t).
$$

The causal instantaneous term is defined by its full weight on the input. For a thermal state the connected two-sided symmetrized spectrum $S$ gives the dissipative matrix at nonzero frequency,

$$
\chi''=\frac{\chi-\chi^\dagger}{2i}
 =\frac{\tanh(\beta\hbar\omega/2)}{\hbar}S.
$$

Full complex cross spectra are needed when reciprocity or phase is at issue. For the finite system below the commutator part tends to zero at large complex frequency. Causality reconstructs it by unsubtracted dispersion. The source Hessian is separate. A delta function at zero frequency in S is killed by the tanh factor. It affects the slope obtained by preparing Gibbs states at each setting if their populations can change. Distinguish the frozen retarded limit, the isothermal slope and the direct response of the readout to its own source. Compare [Kubo (1957)](https://doi.org/10.1143/JPSJ.12.570), [Suzuki (1971)](https://doi.org/10.1016/0031-8914(71)90226-6) and [Watzenböck et al., Sec. 2](https://arxiv.org/abs/2112.02903).

## A unitary example with a measurable difference

Take $\hbar=k_B=\beta=1$, unit inertias, two canonical oscillators and an independent two-state system with a conserved eigenvalue $Z=\pm1$ of equal probability. There is no spin splitting at zero drive. Use

$$
H(f)=\tfrac12 p^Tp+\tfrac12x^TKx-f^TB+\tfrac12 f^TC f,
\quad B=x+uZ,\quad u=(1,-1)^T,
\qquad K=\begin{pmatrix}2&-1\\-1&2\end{pmatrix},
\quad C=\begin{pmatrix}3&c\\c&3\end{pmatrix},\quad c=\pm1/3.
$$

The sources are clamped at zero in calibration. Thus both devices have identical unforced Hamiltonian, state and observables, including all higher joint statistics. Both have the same diagonal driven responses too. The extra energy is independent of the internal state. It changes the work measured by an actuator, not the commutator of B. If a detector measures B alone and ignores the restoring force of the drive, this ambiguity is absent in its response.

Let $P_3=uu^T/2$, $P_1=I-P_3$. For $\nu=1,\sqrt3$ the positive-frequency symmetrized line has weight $\pi\coth(\nu/2)P_{\nu^2}/(2\nu)$. There is a reflected line with equal weight and a zero line $2\pi uu^T\delta(\omega)$. Both devices satisfy the same oscillator sum rule $(2/\pi)\int_0^\infty\omega\chi''d\omega=I$. In the upper half plane

$$
\chi(z)=\sum_{\lambda=1,3}\frac{P_\lambda}{\lambda-z^2}-C,\qquad
\chi_{\rm iso}=K^{-1}-C+uu^T.
$$

The extra term follows from $\langle Z\rangle_f=\tanh(u^Tf)$ after Gibbs re-preparation. In either device, the clamped free energy as a function of f has Hessian $C-K^{-1}-uu^T\operatorname{sech}^2(u^Tf)$. Its smallest eigenvalue is at least 1/3. Completing the square in x also shows stability of the Hamiltonian when the controls are released with positive inertia. Control parameters and the probes' own equilibrium ensemble must then be specified anew.

|c|Retarded cross at zero|Isothermal cross|Retarded cross at ω=1/2|Work into device through ports 1, 2|
|---|---:|---:|---:|---:|
|+1/3|0|−1|5/33|0, 0|
|−1/3|2/3|−1/3|9/11|2/3, −2/3|

**Discriminator.** Drive a counterclockwise unit square from zero, first increasing $f_1$, with the label frozen and the oscillator drive slow compared with both gaps. For the mean quasi-static port work $W_i=-\oint F_i df_i$, the rectangle gives $W_1=\chi_{12}(0)$ and $W_2=-W_1$. Reversing the orientation changes the sign. Both total works vanish in this limit. A finite closed drive starting from the Gibbs state has nonnegative mean total work by passivity, since the final Hamiltonian equals the initial one and unitary evolution preserves entropy. Equivalently the c-dependent contribution integrates to the change in $f^TCf/2$, which is exactly zero. Both actuators, the reference and the transducers are resources. The formula predicts an ensemble mean. It supplies no single-shot precision estimate.

For a phenomenological weak reset with rate γ the correction to the retarded cross becomes $-\gamma/(\gamma-i\omega)$. Its real component tends to −1 when the drive becomes slow first and to zero when resets cease first. The reset imports a bath and broadens the zero line, so a fully resolved equilibrium measurement could distinguish it. Treating the static susceptibility as ambiguous despite a specified isothermal protocol, known contact, temperature and measured zero weight would overstate the obstruction.

## Further control after the initial test

Hold $c=+1/3$ fixed. Even supplying the full static cross matrix leaves a freedom if the effective action of the drive can contain a term $\dot f^TD\dot f/2$, where D has diagonal 2 and off-diagonal ±1. Both inertia matrices have eigenvalues 1 and 3. Both loads are lossless. Include the reaction $-D\ddot f$ in the force on the actuator. The response gains $z^2D$. At ω=1/2 the two cross elements are **53/132 and −13/132**, differing by 1/2. This is an additional allowed term beyond the original Hamiltonian class. Acceleration calibration distinguishes it. A known microscopic source linear in f, with no drive energy in the readout and a sufficiently decaying transfer at high frequency, rules out both examples of adjustable contacts.

## What survives gauge and gravitational constraints?

* Two background Abelian sources can have the local action $-D_{ab}F_a^{\mu\nu}F_{b\mu\nu}/4$ in signature −+++. In a spatially uniform transverse mode it realizes the preceding kinetic term. The tensor $k^2\eta^{\mu\nu}-k^\mu k^\nu$ is transverse for either sign. Linearity, reciprocity, gauge invariance, the positive oscillator spectral moment and zero-frequency calibration do not determine this transverse polynomial. A microscopic charge and mass law can fix a specific diamagnetic term. The example permits an independent external probe action. [Closset et al., introduction](https://arxiv.org/abs/1206.5218) discuss contacts, scheme freedom and symmetry restrictions in a different dimension.
* Metric sources allow local invariant terms built from $\sqrt{-g}$, $\sqrt{-g}R$ and curvature squares. They contribute to the stress response through real local variations. A fixed background must satisfy the one-point equation, which can restrict the net vacuum term. The finite Einstein coefficient is still a matching input unless fixed by additional dynamics. Compare [Martín and Verdaguer](https://arxiv.org/abs/gr-qc/0001098), [0324](../LAW-0324/README.md), [0340](../LAW-0340/README.md), [0352](../LAW-0352/README.md) and [0371](../LAW-0371/corner.md). A change of renormalization convention with compensating couplings does not change any measured force. Physical alternatives here hold other terms fixed and change an allowed net coefficient.
* Local contacts vanish when paired with smooth probe functions of disjoint spacetime support. An additional spring or cable between separated devices is a physical interaction with its own propagation and noise. One cannot invoke this point contact to spoil every spatial transfer. When the metric or photons themselves fluctuate dynamically, their propagators can depend on the same coefficients. Equal noise of the clamped matter source does not imply equality of that enlarged dataset.

**Scope.** The strongest attack uses an unknown reactive element in the actuator or source action. It leaves the fluctuation–dissipation relation intact. Its implications for gravity are limited to the separation of the matter noise kernel and local coefficients. No cosmological Gibbs state, fundamental coupling, universal quantum of action or detector self-calibration is derived. Durations use external oscillator phase and angular frequency. Spatial support, wave number and vector-potential normalization are supplied. A fundamental metric with the same record statistics remains possible.
