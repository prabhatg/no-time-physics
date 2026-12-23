# Operational checks and a possible experiment

[Probe predictions](experiment.log) · [Numerical design](experiment.py) · [Stability check](stability.py)

## Density response and gravity

Ask whether an on-site energy shift from a static source can induce a long-range matter response. On a frozen optimum the occupied and empty spectral projections of $h=-JA$ at zero temperature are $P_\mp=(I\pm A/4)/2$. The gap is 8J. First-order perturbation by $v|j\rangle\langle j|$ changes the local density at i by

$$
\frac{\partial n_i}{\partial v_j}=
-\frac{2(P_-)_{ij}(P_+)_{ji}}{8J}
=-\frac{\delta_{ij}-C_{ij}/16}{16J}.
$$

Here C is the unsigned adjacency. This formula is exact for the stated linear response and was checked by central differences. It sums to zero, and it vanishes beyond a neighbor. In fact the one-body resolvent $(zI-JA)/(z^2-16J^2)$ has no off-diagonal entry between non-neighbors. The two-site perturbation determinant for two static non-neighbor potentials therefore factorizes into its two separate factors. There is no mediated nonadditive spectral shift from that pair of probes on the frozen graph.

This test would miss changes in the graph distribution. Even at equilibrium the **single** potential gives the same spectral shift on every exact optimum since each diagonal resolvent is identical. Two potentials can distinguish adjacency. No unique radial law follows from summing over all labelled backgrounds. Neither a massless gravitational propagator, a universal source coupling nor Newton's constant follows from this calculation. An independent field or dynamical metric would need its own test. A uniform recurrence is not gravitational redshift.

## A blinded test of the kinetic law

Use a 32-mode cell with left and right sets of size 16 and real exchange amplitudes J times the entries of the 16 by 16 Sylvester Hadamard matrix. The complete cell requires 256 couplings with phase control. A synthetic circuit can implement a factorized transform. Independently calibrate the actual Hamiltonian before claiming a Hamiltonian test. A circuit programmed with the analytic output probabilities tests no physical mechanism.

1. Prepare a single excitation on a left site. At $Jt/\hbar=\pi/8$ the ideal right-site probabilities are each 1/16. At $\pi/4$ the launch probability returns to one. At that return time, deleting the selected launch-to-right edge gives .84211484. Reversing only its sign gives .49504059. Randomize sham, deletion and reversal. Check detuning and motion on all other links.
2. Use two distinguishable excitations with equal hopping, both at the same left site. Alternatively two identical bosonic excitations with the same on-site pair energy in the symmetric spatial sector have the same launch and coincidence probabilities. Tune the attractive on-site energy to zero or −8J. Keep the transfer Hamiltonian fixed. At $Jt/\hbar=1$ count a hit when both are found together at a **different left site**. Loss and split outcomes remain in the denominator. The calculated probabilities are zero and .1101443841. Measure the full curve and include u/J = 4 and 12 as held-out settings for a laboratory run.
3. With a validated .01 absolute probability error on both settings, the no-pair-escape null has hit probability at most .01 and the designed alternative at least .10. Reject at seven or more hits in 200 independent shots of the interaction arm. The exact upper tail at .01 is .00429555 or less. Power at .10 is .99985188 or greater. Additional null shots, calibration and controls are required. The expected log likelihood ratio for .10 against .01 is .144479 nats per shot at .10. These are design numbers for this hit definition, not observations.

The error budget is ambitious. The integrated operator error divided by ℏ bounds the change of any event probability by Duhamel evolution and trace distance. A rate derived from one coupler does not bound the assembled device. Bound drift, decoherence, readout and interaction uncertainty independently or treat the test as inconclusive. Single-particle confinement and interaction-induced escape have already been observed in a different superconducting circuit by [Martinez et al.](https://arxiv.org/abs/2303.02170). Their experiment does not verify these 32-mode values or the formation law.

## A separate test of graph formation

A frozen circuit tests transport. Testing selection would require actual switch dynamics and an independently measured edge price. Hold the fermion bath near zero chemical potential, measure all transition biases for sign, addition and deletion and compare the low-temperature free-energy changes with [the predicted values](selection.md). For a thermal alternative at finite b, use the spectrum in the grand potential, not the zero-temperature differences. At equilibrium the log forward to reverse rate ratio should be $-\beta\Delta\Omega$ for a symmetric proposal with detailed balance. Reverse the sweep, vary the number of modes, check mixing and monitor whether occupancies are biased by an unpriced control field. Energetic degeneracy does not imply the dynamics can sample the minima on a feasible time scale.

A static Hamiltonian deliberately realizing one of the witnesses cannot establish spontaneous selection. We did not identify hardware data measuring this unconstrained graph ensemble, and no real data were used for an origin likelihood.
