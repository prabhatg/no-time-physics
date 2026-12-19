# Independent physical audit of the ensemble

## Additional test fixed before numerical evaluation

I used the design in [plan.md](plan.md), including its massless one-arm prediction. The prescribed complex oscillators have a common global phase symmetry even for fixed magnetic flux. If the switches move without taking charge and the system is isolated, energy and the global Noether charge are both conserved. Test the zero-charge sector against the energy-only calculation without changing the springs, switch priors, clamped deterministic forces or number of canonical pairs. Predict a change in the third log odds even with a dimension-matched identity reference. Require a difference larger than 10⁻⁶ for at least one n=8 case. For zero bare switch potential and unit inertia test L=0,1,2,4,8, grounding 1/16,1,16, zero and 120-degree phases, massless. Evaluate the zero-charge density by two independent integrals to relative 10⁻⁸. On L=0,1,2 compare quantum projections at β=1 and 4, increasing angular quadrature resolution until log odds change less than 10⁻⁸. Check convergence to the classical charge correction at β=.001, absolute error below .0001 in log odds. A failed transfer restricts the assumed preparation. It does not reject the unprojected operator identity. Include every cell of the switch cube, no population fit or sampler inputs. No claim of laboratory observation.

## A physical rival with identical stiffness

**The sign of the three-arm response can reverse when the apparatus retains its charge.** This follows without adding any direct interaction between switches. The sign example below is an exploratory follow-up to the registered grid.

Let q and p be the 2n real quadratures and canonical momenta of one complex scalar, K the n-dimensional Hermitian stiffness, and A the orthogonal real generator of a common quarter-turn on all sites. Use the real representation of K in the Hamiltonian

$$
H=(p^Tp+q^TK_{\rm real}q)/2,\qquad J=p^T A q.
$$

The global rotation commutes with every prescribed link phase and with the anchor. Consequently $\dot J=-q^T K_{\rm real} A q + p^T A p=0$ under Hamiltonian evolution, even for prescribed changes of stiffness. An instantaneous change at fixed q,p requires work $\tfrac12 q^T\Delta K_{\rm real}q$ and leaves J unchanged. A compensating neutral reservoir can take the energy without taking the charge. A heat bath with independent momentum refreshes generally exchanges both. Fixing J specifies a different preparation of the same network. This is a global continuous symmetry of the matter model with external links. Local dynamical gauge constraints would require a further calculation.

For fixed q, $\delta(J)$ eliminates one momentum component and contributes $1/\lVert q\rVert$. This factor depends on field shape and survives any calibration using a geometry-independent identity stiffness. In a canonical ensemble at inverse temperature β, diagonalize K with positive eigenvalues $\lambda_j$. The unitary mode transformation preserves J, and each mode's two-dimensional Gaussian position and momentum give

$$
\langle e^{itJ}\rangle=\prod_j(1+t^2/(\beta^2\lambda_j))^{-1}.
$$

For example, first average the momentum to get $\exp[-t^2\lVert q\rVert^2/(2\beta)]$, then integrate the position. Fourier inversion gives the density at zero charge

$$
f_K(0)=\frac{\beta}{\pi}\int_0^\infty
\frac{\det K}{\det(K+u^2 I)}\,du.
$$

The constrained weight equals the unrestricted weight times this density. Classically conditioning uses the vanishing-width limit of an equal absolute charge window. Thus the unconstrained switch weight is proportional to $1/\det K$, while the neutral weight is proportional to $\int_0^\infty du/\det(K+u^2 I)$. The same distinction holds at fixed positive energy with zero bare potential. The unconstrained partition integral scales as $\beta^{-2n}$, the neutral one as $\beta^{-(2n-1)}$. Inverting the Laplace transform multiplies their geometry-dependent coefficients by $E^{2n-1}/\Gamma(2n)$ and $E^{2n-2}/\Gamma(2n-1)$ respectively. With a potential replace E by the positive available energy. Neutral spectators matched in the two preparations change the powers together. A charged spectator changes the projection itself.

The result assumes a statistical preparation within a sector. Isolation by itself does not imply mixing on that sector. Total charge measurements or the distribution of conditional field fluctuations can distinguish the rival. Static elastic forces at fixed displacements agree. A clamped thermal susceptibility alone need not agree since the sector affects fluctuations. The energy-only prediction is valid for its specified mixture.

## Quantum and classical checks

For quantum unit-charge oscillators with $\hbar=1$, each mode has a pair of circular excitations of opposite charge. Sum their geometric series with opposite imaginary phases. The probability to project to zero total charge is

$$
p_K(0)=\frac1\pi\int_0^\pi
\prod_j \frac{\cosh(\beta\sqrt{\lambda_j})-1}
{\cosh(\beta\sqrt{\lambda_j})-\cos\phi}\,d\phi .
$$

Multiply the unprojected quantum weight by this probability before taking odds. The change of variable $\tan(\phi/2)=\beta y/2$ resolves the high-temperature peak. As β grows all modes approach their neutral ground state. The ensemble distinction disappears in this limit at fixed finite graph and positive gap.

[Independent code](review_physics.py) builds the full incidence matrix from the directed arms. It compares direct Cholesky integrals with spectral integrals in all 240 classical cells. Every relative difference was below 10⁻⁸. In every quantum case 128 and 256 angular nodes agreed to 10⁻⁸ in log odds. The projection shift at β=.001 agreed with the classical shift to within 3.03×10⁻⁹. Those are numerical comparisons.

|L|s|Transport|Classical unrestricted log R|Classical J=0|Quantum β=4 unrestricted|Quantum β=4 J=0|
|---:|---:|---|---:|---:|---:|---:|
|0|1|Flat|−.089196|−.077407|−.112342|−.097511|
|0|1|120°|.026648|.017559|.014313|.003893|
|0|1/16|120°|.084424|.056640|.069929|.033011|

### Post-score sign challenge

At L=0 with 120° phases, the unprojected classical log odds vanish at $s=\sqrt3$. At this grounding, the computed classical zero-charge log odds are −.00154307. Choosing $s=42/25$ nearby makes the signs opposite. For a separate interval certificate write $z=u^2$, $t=z+2$, $d=t^2-1$ and let k count diamond arms. A chain contributes internal determinant d and the endpoint matrix with diagonal $1-t/d$ and transfer magnitude $1/d$. A diamond contributes $t^2$, diagonal $2-2/t$ and transfer $2/t$. At 120° the sum of the three unit phasors vanishes. Set

$$
C=zdt+(3-k)(d-t)t+k(2t-2)d,\qquad
B=\begin{cases}t-2d& k=1,2\\0& k=0,3.\end{cases}
$$

The polynomial $P_k(z)=25\det(K+zI)$ equals

$$
d^{3-k}t^{2k}\frac{C(25C+42dt)-25 B^2}{(dt)^2}.
$$

Exact integer division verifies all four polynomials. The independent Arb integral splits at one, using the reciprocal polynomial on the upper tail. With 128-bit working precision the [log](review_physics.log) encloses the unrestricted log odds at $+0.0015285734464329282207\ \pm 3.33\times10^{-23}$ and neutral log odds at $-0.00043207051448924938049\ \pm 3.51\times10^{-24}$. Arithmetic bounds are conditional on the chosen sector, Hamiltonian and signs of the twists.

For an unbiased independent multinomial sample of size N, the large-sample variance of the estimated log R is $\sum_i 1/p_i$ divided by N, because the eight signs sum to zero. Making three standard deviations equal to this prediction gap would take about 251 million draws at the unrestricted weights or 228 million at the neutral ones. This is an ideal count estimate. Correlations, unread switch states and apparatus selection can worsen resolution. Verifying a sign by itself can require more. A direct charge audit is preferable.

## Physical interpretation and reproduction

A reversible harmonic network lives on an undirected interaction graph derived from the covers. Each spring acts on both endpoints. Reading these interactions as influence along the original order would allow future endpoints to drive predecessors. A laboratory analogue needs its own time variable, mechanical support, controlled phases, work for reconfiguration and a record of the initial charge sector. The joint odds are equilibrium statistics and cannot alone demonstrate causal gravitational backreaction. The result is compatible with a background metric. Neither duration nor distance is fixed by the probabilities.

Run python -B review_physics.py. In [the output](review_physics.log), C rows give L, s, transport (0 flat, 1 at 120°), unrestricted log odds, projection shift and constrained log odds. Q rows insert β and quadrature order after transport. The post rows give s, the two classical values and the two quantum β=4 values. The last lines record the independent sign enclosures and sample estimates.
