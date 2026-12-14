# Can a delayed force leave an entangled pair?

## Quantum postulate and observable

A continuum of linear oscillators starts in its vacuum or in a stationary thermal Gaussian state. Each sign is a two-state control prepared in an equal coherent superposition. The signs commute throughout. Each drives one prescribed balanced E displacement $s_j f(t)$ with $f=A\sin^4(\pi t/T)$ for $0<t<T$, zero elsewhere. The protocol specifies simultaneous starts in the chosen frame. Conditional displacements require local actuation everywhere along the constrained link. There is no dynamical model here for creating that synchronized program or coherently recovering its battery. An optional overlap represents residual distinguishability.

For one unit oscillator of frequency k driven by $-g\ddot f$, the final displacement in oscillator units has modulus $g k^2|\tilde f|/\sqrt{2\hbar k}$. The vacuum overlap for the difference of two such displacements is the exponential of minus half their squared separation. Thermal occupation multiplies that exponent by $\coth(\hbar k/(2k_BT_{\rm bath}))$. Summing the oscillators of [the response model](theory.md) gives the symmetric force covariance spectrum $\hbar\operatorname{Im}\Sigma_R(\omega)\coth(\omega/(2\tau))$ for positive frequency, $\tau=k_BT_{\rm bath}/\hbar$. This is a quantum state and commutator assumption in addition to the classical response. For background on quantum gravitational noise see [Parikh, Wilczek and Zahariade](https://arxiv.org/abs/2007.09838).

For the two equal envelopes define the dimensionless real response angle and noise matrix

$$
\theta=\int_0^\infty\frac{|\tilde f|^2\operatorname{Re}\Sigma_{12}}{\pi\hbar}\,d\omega,\qquad
N_{ij}=\int_0^\infty\frac{|\tilde f|^2\operatorname{Im}\Sigma_{ij}}{\pi\hbar}
\coth\left(\frac{\omega}{2\tau}\right)d\omega .
$$

Use the vacuum factor one at zero temperature. The response action has one difference times one average. The two reciprocal cross terms combine to $s_1s_2-s'_1s'_2$ and the self phases cancel. With $d=N_{11}=N_{22}$ and $c=N_{12}$ the unconditioned two-control state is

$$
\rho_{s,s'}=\tfrac14 e^{i\theta(s_1s_2-s'_1s'_2)-\frac12(s-s')^TN(s-s')}
\eta^{\operatorname{Hamming}(s,s')} .
$$

Each independent local tag has real overlap η. All environmental outputs are traced. An additional three local oscillators per device add their final energies divided by $\hbar k$ times their thermal factors to d. The source of their energy is the prescribed drive. A reversed second sign reverses c and θ with invariant entanglement. The control visibility is $e^{-2d}\eta|\cos(2\theta)|$. Its measurement alone cannot certify entanglement.

## Threshold derivation

Write $a=e^{-4(d+c)}, b=e^{-4(d-c)}, t=e^{-2d}$, $x=\eta^2$. In the symmetric and antisymmetric combinations of the equal and opposite sign pairs, four times the partial transpose splits into two Hermitian blocks. Their diagonals are $1\pm bx,1\pm ax$. Squared off-diagonal magnitudes are $4xt^2\cos^2(2\theta)$ and $4xt^2\sin^2(2\theta)$ respectively. The even block is positive semidefinite by $ab=t^4$ and the arithmetic-geometric mean inequality. Negativity is therefore equivalent to

$$
1-Lx+abx^2<0,\qquad L=a+b+4t^2\sin^2(2\theta).
$$

This polynomial is nonincreasing on [0,1]. If $L\le 1+ab$ no admissible overlap suffices. Otherwise the critical amplitude overlap is $\sqrt{2/(L+\sqrt{L^2-4ab})}$. The independent diagonalization and the determinant test agree. The solved overlap threshold is a retrospective result. In the vacuum with D=4 and T=16 it is .836852 for the field alone and .872350 with three leaking oscillators. A perfectly retained local sign record removes all corresponding coherences. The assumed .99 overlap is an amplitude, not an efficiency.

A correlated pair of classical Gaussian phases with covariance N reproduces every attenuation factor. Acting locally on an initially separable pair it cannot produce a negative partial transpose. Add an independent direct unitary $\exp(i\theta Z_1 Z_2)$ and that rival reproduces the entire channel exactly, including signs and all local measurements. A gate with arbitrary programmed delay can imitate these final states. The instantaneous static kernel, a much more constrained rival, predicts the wrong phases for short pulses. The exterior delay test probes locality. This experiment cannot identify the microscopic mediator solely from the final density matrix.

## Independent delay calculation and scales

The temporal check integrates the autocorrelation $C_f(u)=\int f(t)f(t+u)\,dt$. In the spatial kernel replace the numerator times the oscillatory phase by $24C_f(u)-24r C_f'(u)+8r^2 C_f''(u)$, with u equal to r plus the sum of twelve uniform shifts. The envelope and its first two derivatives vanish at the boundaries. There is no end correction. The numerical integration uses a piecewise polynomial delay distribution, separately from the frequency grid. For T=1 the overlap vanishes at every allowed delay, even though the initial field can have nonzero spacelike vacuum correlations. Global state preparation is assumed. No superluminal signaling test of a physical apparatus follows.

At D=4, T=16 the vacuum field gives $\theta=.10197680$ rad, $d=.01178778$, $c=.00720108$. With leakage d rises to .03255989. The smallest partial-transpose eigenvalue changes from −.087735 to −.064659 and reaches −.064059 with the thermal bath at .1 and leakage. The original action scale .0001 instead gives an angle about $1.02\times10^{-12}$ rad. The larger effect uses an explicitly chosen $\hbar=10^{-15}$ in the same dimensionless apparatus. It is a sensitivity example. Transferring a universal action scale across the matter clocks and this channel remains untested. There is no laboratory feasibility claim.

## Work and leakage

For positive frequencies weight each noise integrand in vacuum by $\hbar\omega$ to get radiation energy. For signs of product ±1 the total far energy is twice the self term plus or minus twice the cross term. The local leakage channels have frequencies .4, .6 and 2, with mixing $g=.001\sqrt{2m}$. Their final energies are $g^2 k^4|\tilde f|^2/2$. At T=16 their sum per device is $1.048\times10^{-17}$. The angle, noise and field energy all use the same power normalization. Thermal fluctuations of a single battery are outside this mean excess-energy ledger.

For an upper bound on peak reversible work per source, retain the static and inertial cross terms $Gm^2 K,Gm^2 J$ when realizing the separated kernel with velocity couplings. Let B bound the squared norm of one row of those couplings, including leakage, and C bound the squared frequency-weighted norm. Use $|S|^2\le\min(1,(ak)^{-12})$ and an absolute profile bound 2. Integrating below and above $1/a$ yields

$$
B=\frac{8Gm^2}{\pi a^3}(1/3+1/9)+3g^2,\qquad
C=\frac{8Gm^2}{\pi a^5}(1/5+1/7)+4.52g^2 .
$$

For $v=\max|\dot f|=3\sqrt3\pi A/(4T)$ the total variation of velocity is $V=4v$. The vector norm of combined bath velocities and frequency-weighted positions is bounded by $2\sqrt B V$ by Duhamel integration. Exchange symmetry splits the energy equally for the imposed ± histories. Including the mixed kinetic term, an upper bound per source is

$$
m(v^2+\Omega^2A^2)+Gm^2(K A^2+|J|v^2)/2+B V^2+2B Vv .
$$

The added force is bounded by $Gm^2(KA+|J|\max|\ddot f|)+2B\max|\ddot f|+2\sqrt{BC}V$. The largest total force bound is $1.085\times10^{-6}$ and the largest reversible energy bound is $3.78\times10^{-10}$ below the $10^{-8}$ capacity. These bounds assume lossless recovery and an ideal controllable work port. They omit friction, storage coherence costs, the stress of the electronics, resetting the trigger and a signaling mechanism within each constrained body. Force and energy sufficiency cannot establish a coherent actuator.
