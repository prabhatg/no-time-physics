# Energy records separate upward and downward transitions

[Physical audit plan](state-plan.md) · [Independent evolution](state.py) · [All scores](state.log) · [Transfer probabilities](state.dat)

## A second integral that works for excited states

Analytical extension prompted by the challenge. Use a finite stationary system with Hamiltonian H and input $-\epsilon e^{-st}Q$ after time zero, $s>0$. Use ℏ=1. Diagonalize H and the state together. Each trial measures initial and final bare energy, keeps the difference and includes zero transfers. The first measurement uses energy projectors without resolving degeneracy. For $d=E_m-E_n\ne 0$ the first-order interaction-picture amplitude is $i\epsilon Q_{mn}/(s-id)$. Thus the signed and absolute energy means divided by $\epsilon^2$ have limits

$$
(W_s,L_s)=\sum_{m,n:d\ne 0}\frac{p_n |Q_{mn}|^2}{s^2+d^2}(d,|d|).
$$

First take the weak limit for each rate. Then integrate using $\int_0^\infty |d|\,ds/(s^2+d^2)=\pi/2$. With $Q_0=\sum_E P_EQP_E$ the static block, this gives

$$
\frac2\pi\int_0^\infty L_s\,ds=\operatorname{Var} Q-\operatorname{Var} Q_0,
\qquad
\frac2\pi\int_0^\infty (L_s-W_s)\,ds
=2\sum_{E_m<E_n}p_n |Q_{mn}|^2 .
$$

The first reading measures fluctuating noise even without a temperature model. The second counts excess over the ground prescription. Equality requires no populated downward channel through Q. It can hold for a disconnected excited state. With ℏ restored replace d by d/ℏ in the denominator only and multiply both sums for work by $1/\hbar^2$. Both integrals converting work to variance then need a factor ℏ. A finite pulse of duration T multiplies each transition probability at leading order by $|1-e^{(-s+id)T}|^2$. The common relative bound $2e^{-sT}+e^{-2sT}$ applies to L and L−W. Opposite signs can spoil a relative bound on W alone. These identities assume complete energy records, distinct from signed mean calibration. They make no claim of finite-sample recovery at arbitrarily small gaps.

**Exact blind channel.** Add an uncoupled degenerate spin in the equal mixture of both orientations and replace Q by $Q+c\sigma_z$. The drive factorizes and the spin only accumulates a phase. Even the entire work distribution remains unchanged for every drive amplitude and duration, while the variance grows by $c^2$. Both spin states minimize the energy. Repeated static readings or a spin rotation with a calibrated coupling can distinguish the extension. A unique ground or an independently bounded static block matters.

## Finite energy records on a harmonic port

For $H=N+1/2$ and $Q=(a+a^\dagger)/\sqrt2$, the interaction-picture drive generates a displacement up to a scalar phase, because its commutator at any pair of times is scalar. Let $\lambda=|\int_0^T e^{(-s+i)t}dt|^2/2$ for unit drive. The characteristic function of the integer energy change k for an initially diagonal state follows by rotating the displacement through angle u and expanding the normally ordered product in number states,

$$
\langle e^{iuk}\rangle=e^{\lambda(e^{iu}-1)}
\sum_n p_n\sum_{j=0}^n \binom nj \frac{[-2\lambda(1-\cos u)]^j}{j!}.
$$

The first four cumulants are $\lambda,v,\lambda,v+6\lambda^2(\langle N(N-1)\rangle-2\langle N\rangle^2)$ with $v=\lambda(2\langle N\rangle+1)$. Thus the variance of displacement work divided by twice its mean gives the position variance here. The operator route in the code exponentiates the truncated generator directly. The s=0 row labels the drive-off control.

At s=1 and T=8 all four preparations give mean 0.250024433. The variance triples from vacuum to any of the three excited preparations. Number one, the Gibbs sample with $\beta=\log 2$, and the mixture of zero and four have fourth cumulants −0.000073306, 0.750073299 and 1.125146602 respectively. The Gibbs distribution obeys $P(-k)=e^{-\beta k}P(k)$ by symmetry of displacement transition probabilities and the ratio of occupations. This is a necessary check, with temperature inference conditional on thermality.

For each fresh preparation the chance of a recorded negative transfer is zero in vacuum and 0.142372804 for that Gibbs state. The chance of missing every negative in 100 independent thermal preparations is $2.14\times10^{-7}$. With efficiency η and no false positives it becomes $(1-0.142372804\eta)^{100}$. A mixture placing weight $1/M$ on number M and the rest on vacuum still triples the vacuum variance. Any 100 trials miss the rare component with probability at least $1-100/M$. A finite null therefore cannot certify small noise without a tail assumption.

## Interaction hidden even by an exact vacuum

Let $H=N+\chi N(N-1)/2$ with $\chi\ge0$. Q connects the unique ground only to the unchanged first level. Every infinitesimal work reading and the ground two-point function coincide with the harmonic predictions. Higher responses can change. Apply opposite displacements of amplitudes +1 and −1 separated by $2\pi$. For $\chi=1$ the proposed discriminator fails by exact revival, already identified algebraically in the plan. For $\chi=1/2$ the number phases cycle through $+,+,-,-$. Immediately before reversal the coherent amplitudes in the number basis have these signs and Poisson weights of mean one. This gives $\langle a\rangle=e^{-2}$, $\langle a^2\rangle=-1$ and $\langle a^\dagger a^2\rangle=-e^{-2}$. Shifting $a\mapsto a-1$ gives final mean number $2-2e^{-2}$ and second factorial moment 4. Final residual energy is $3-2e^{-2}=2.7293294335$ against harmonic zero. Dimensions 32 and 64 agree to the planned tolerance. This is a local quantum rival, with no claim of relativistic locality.

**Resources and scope.** Net field energy is supplied or recovered by the prescribed drive. The first kick costs $1+\chi/2$ on average and the second exchanges the difference to the residual. The free interval conserves energy. Projective energy readout, fresh states, a reservoir, pulse time, phase reference and reset are additional apparatus. Absolute work counts both flow directions positively and cannot be booked as net energy delivered. Weak counts cost repeated preparations, since nonzero event probabilities scale as $\epsilon^2$. The source is external and a dynamical support with recoil remains unmodeled. No spatial scale is inferred here. All cases use a background clock, compatible with a fundamental metric giving the same records.
