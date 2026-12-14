# What the clock and the source can share

## One interaction invisible in the single-system energies

Assume coherent control of two static source configurations A and B. Both have exterior mass 1.3 without the probe and differ in where the energy sits. A second bit encodes one proper excitation of 0.02 at radius 18 or 2. Reassemble the complete stack for each bit pair. Postulate the diagonal Hamiltonian with these four energies and a single ℏ=1. The comparison uses asymptotic time. It assumes the supports are part of a coherent apparatus with no unaccounted state-dependent phases.

$$
\chi=E_{11}-E_{10}-E_{01}+E_{00},\qquad
\chi_{\rm probe}=e\,s_{18}(M)\Delta(C/D).
$$

The common energy and any single-bit phase cancel from the mixed difference. For a product of two plus states, the absolute determinant of the evolved 2-by-2 coefficient matrix is $|\sin(\chi t/2)|/2$, the pure-state negativity. The holding time $\pi/\chi_{\rm probe}$ uses only the test-clock calculation. For q=.45 the prediction is 0.001854566, exact finite excitation gives 0.001851373, and time 1693.978 gives negativity 0.499998. The difference of about 0.17% includes self-binding. The additive rival matches 00, 01 and 10 exactly. It predicts zero negativity. A full source record removes the off-diagonal source blocks. Storing the two alternatives at the same radius removes the contrast. Both controls give zero to numerical precision.

This uses an assumed interaction energy operator. An ordinary effective controlled phase with the same four energies is observationally identical here. The source superposition, external supports, acquisition of a record and its reversal are not dynamically constructed. Compare the rationale for proposed gravity-mediated tests by [Bose et al.](https://arxiv.org/abs/1707.06050) and [Marletto and Vedral](https://arxiv.org/abs/1707.06036). The present computation cannot decide which mediators are physical.

For four unobserved static reservoirs of 32 binary modes each, sum the entire mixture over $33^4=1,185,921$ occupation sectors per probability and source transfer. Each added mass is 0.0005 times occupation. The distribution is a product of binomials with common p. This models static broadening, with no relaxation. At p=.1 and .5 the negativities are 0.494760 and 0.485638. A 12-mode audit against 4096 explicit states agrees within $7\times10^{-16}$. [Matrices](coherence.csv) give the common coherent mixed contrast and timing in every row for the corresponding q, with each model's own density matrix. [Independent checks](score.py) take the trace norm of the other partial transpose.

## A finite internal reference

[Operators](rotor.py) carry the LAW-0105 dressed SU(2) network with electric Casimir, trace hopping, vertex charge energy, plaquette trace, two neutral clocks and two stores. See the [basis context](https://doi.org/10.1103/PhysRevD.109.074501). Each link sums both magnetic indices up through spin K/2. Four neutral bits supply a factor 16. The small probe experiences the uniform cavity lapse for an interval 4 on D. The full local Hamiltonian includes $.37\,\mathbf J\cdot\mathbf S$ between the generator of global conjugation and a reference spin one half. This commutes with the scalar field Hamiltonian and neutral clock observables.

Start in $|1,1\rangle|\downarrow\rangle$ in the conjugation and reference factors. The total-spin 3/2 and 1/2 channels have exchange eigenvalues 1/2 and −1. Their recoupling gives $P_\uparrow=8\sin^2(.75\times.37\,\tau)/9$. The source change shifts the probability from 0.485009 to 0.581699. A common axial rotation leaves the readouts invariant. A direct 20,000-component exponentiation checks this factorization, including the first clock. An inherited 10% spatial tilt in the first direct comparison left the spin unchanged but shifted that clock by up to 0.000448. We retained the tilted run as a diagnostic and added a matched uniform run. The matched clock discrepancy is below $3\times10^{-16}$. The original main field outputs are unchanged. [Direct log](detector.log)

[Chebyshev propagation](detector.py) reaches 1,250,000 amplitudes before the analytically separated reference. The [clock A and B shifts](detector.csv) on one square are (0.03268, 0.15167) at K=1 and (0.02431, 0.10219) at K=2. The reference readout is protected by recoupling. The other clocks have appreciable cutoff dependence. No continuum extrapolation is justified.

## Inferring energy weights

In the **separate** two-square experiment there is no extra spin. Prescribe five contact locations at 2,4,7,10,18. Local operators $h_i$ and the generator $H=\sum w_i h_i$ use the same partition. For each preparation use

$$
G_{ij}=-2\,{\rm Im}\langle h_i\psi|h_j\psi\rangle,\qquad
A_j=\sum_i w_i G_{ij}.
$$

Antisymmetry gives $Aw=0$. Fit four unknowns with $w_0=1$ from 20 rows and test the fit on 20 new states. No timestamps are passed to the reader. The change per near-clock time already requires a local time standard, calibrated energies and repeated preparations. A symmetric short-step check differs by $1.31\times10^{-11}$ on the first preparation.

| Transfer | Smallest singular value | Condition number | Median maximum error with noise | 95th percentile |
|---|---:|---:|---:|---:|
| 0 | .000321 | 671 | .0354 | .0957 |
| .45 | .000345 | 572 | .0302 | .0827 |
| .20 reserved | .000333 | 619 | .0328 | .0880 |

Exact fits err by at most $1.34\times10^{-13}$ and held-out conservation by $2.30\times10^{-16}$. Half-link reassignment in the reader alone raises validation residuals above $5\times10^{-5}$ in every case. With independent Gaussian errors of $10^{-5}$ in each derivative, 4000 repeats per case show much poorer inference. LAW-0105's single history gave smallest singular values .000137–.000160 for 20 **finite energy differences**. The raw numbers increased, but the units and resource costs differ. The condition number fell from roughly 6800–7900. A matched measurement-cost advantage is open. Even perfect recovery identifies only a conserved weighting in this operator partition. Correlated energy-standard drift can imitate a change of weights.

[Preparations](instruments.md) · [Currents](currents.csv) · [Recovered weights](recovery.csv)
