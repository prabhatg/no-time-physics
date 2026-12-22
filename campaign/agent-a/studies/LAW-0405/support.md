# Independent physical challenge • a finite recoil partner

## A real exchange with a false action mismatch

Consider a stationary, translation-invariant two-channel scattering model in one dimension,

$$
 H= p_A^2/(2m)+p_S^2/(2M)+\epsilon |e\rangle\langle e|
       +g f(x_A-x_S)(|g\rangle\langle e|+|e\rangle\langle g|).
$$

Here S is a freely moving support carrying a two-state source. The letter g in the ket labels its ground state. Choose a bounded, real, compactly supported interaction with nonzero Fourier component at the desired transfer. The Hamiltonian is bounded below by $-|g|\|f\|_\infty$, and conserves total energy and $p_A+p_S$. For incident momenta $\pm\hbar q_i$ with $q_i>0$ in the centre-of-mass frame, an internal de-excitation of S can feed a forward outgoing pair at $\pm\hbar q$. For a nonzero Born matrix element the transition is allowed at small coupling. Only the asymptotic kinematics below are exact. The nonrelativistic model keeps each inertial mass fixed across internal levels.

Scan a family of independently calibrated release energies at the same incoming momenta. Equivalently use two distinct source gaps with the same masses. The two-sided energy balance and the atom's outgoing speed give

$$
 \omega(q)=\epsilon/\hbar
   =\frac{\hbar}{2}(q^2-q_i^2)(1/m+1/M),
 \qquad v_A(q)=\hbar q/m,\quad v_S(q)=-\hbar q/M.
$$

This is spectroscopy of the internal energy paying for **both** recoils. The free total energy difference of the complete on-shell process is zero. One must read the source transition separately. If observing phases through arm interference, the recoiling partner must be recombined or measured jointly. A trace over orthogonal support states removes the fringe.

For $q_2>q_1>q_i$, comparing that transition to the velocity of A alone gives

$$
 \frac{\omega(q_2)-\omega(q_1)}{\int_{q_1}^{q_2} v_A(q)\,dq}
     =1+\frac mM .
$$

This is an ordinary universal-ℏ model. A ratio $M/m=10^9$ gives a false 1 ppb offset. Reversing all momenta or changing the two endpoints preserves it. Both recoils are genuine. They must enter the denominator as $v_A-v_S$ for the ratio to return one. The mass ratio in this example is a design choice. This model does **not** assign any shift to the Rb or Cs experiments. Its q is an outgoing relative wave number. Mapping an optical momentum transfer onto it would require checking the diffraction vertex and measuring wave number independently of the trajectory speed.

For a general set of asymptotically free ports $p_j=p_{j0}+\xi_j\kappa_p q$ with $v_j=dE_j/dp_j$ and a measured branch frequency equal to the change in their summed energy divided by $\kappa_E$, the matching velocity is $\sum_j\xi_j v_j$. This follows directly by the chain rule. For a closed recoil balance $\sum_j\xi_j=0$ it is unchanged by a common Galilean boost. The atom-only denominator need not be. A q-dependent binding energy, changing source mass or a work channel outside the sum needs its own derivative. For a **demonstrably atom-only** gap the original single-velocity estimator remains valid.

A useful control is to change M at fixed atom and monitor the outgoing partner. The false offset follows $m/M$ and disappears with relative-velocity readout. This changes the instrument, not a fundamental constant. [Perrin et al.](https://arxiv.org/abs/0704.3047) provide experimental precedent for measuring back-to-back atom pairs by coincidence. Their experiment did not test this two-channel Hamiltonian or its action ratio.

## Which covariance condition does work?

In one spatial direction compare a four-wave increment $(\omega/c,k)$ and mechanical increment $(E/c,p)$ under the **same** boost. Suppose $E=\kappa_E\omega$ and $p=\kappa_p k$ with the same two constants in both frames. Then boosting first or converting first must agree. The energy component gives $\gamma u k(\kappa_E-\kappa_p)=0$. The momentum component gives $\gamma u\omega(\kappa_E-\kappa_p)/c^2=0$. One nonzero boost u and one nonzero longitudinal two-vector suffice. This proof holds for increments and requires no dispersion law.

This is a consequence of the common transformation and diagonal conversion assumptions. It does not select an overall action unit or equal scales across species. In signature $+---$ a physical medium with unit timelike velocity U permits the covariant map
$P^\mu=\kappa_p K^\mu+(\kappa_E-\kappa_p)(U\cdot K)U^\mu$.
It is diagonal in the medium frame only. Coordinate covariance with a source velocity available is weaker than the same diagonal map in all frames. The map illustrates a kinematic loophole. A complete Hamiltonian realizing it as a new law has not been established here.
