# A magnetic doublet that a zero-field g test misses

[Hamiltonian](model.md) · [Numerical magnetic cell](field.py) · [Output](field.log) · [Data context](data.md)

This exploratory test was developed after the first two benchmarks. It uses the charged spectrum in a prescribed classical field. There is no fit to the anomaly frequency. The calculation tests the proposed identification of levels. It does not simulate a complete Penning trap.

## Derivation

For models B and C, define $\kappa=|q|B_{\rm ext}a^2/\hbar$ with pitch a, choose a field along z, and take axial momentum zero. Use covariant graph momenta with $[\pi_x,\pi_y]=i\kappa$. In the upper β sector write $S=\sigma\cdot\sin\pi$. Then

$$
Q^2_{++}=(S-iW)(S+iW)=S^2+W^2+i[S,W].
$$

The first term gives $\pi^2-\kappa\sigma_z+O(\kappa^2)$ for fixed Landau index as $\kappa\to0$. $W=\pi^2/2+O(\kappa^2)$. Its square is order two. Its commutator contributes $\kappa(\sigma_y\pi_x-\sigma_x\pi_y)$ at order $3/2$. Changing field or Clifford sign can reverse the off-diagonal sign.

In the basis of the degenerate levels with spin up at oscillator number n and down at n−1, the common unperturbed eigenvalue is $2n\kappa$. The raising and lowering relation gives off-diagonal magnitude $\kappa\sqrt{2n\kappa}$. For $n\ge1$,

$$
E_{n,\pm}=b+h[2n\kappa\pm\kappa\sqrt{2n\kappa}]+O(\kappa^2).
$$

The lowest state is unpaired. For the first doublet the relative separation in units of its center above the ground state is $\sqrt{2\kappa}+O(\kappa)$. Thus the inferred g tends to two while the finite-field effect can be large. The parity-odd regulator is essential. The result is an energy difference and does not depend on a basis choice for spin. A linear term in the overlap of momentum-dependent spinors alone would be insufficient to claim an electric dipole.

For C, the static Schur equation reduces exactly to a function of the magnetic eigenvalues of $Q^2$ on the central spinor. For B at leading order $Q^2$ enters through the negative heavy state in [the return calculation](model.md). More generally, with a common Q on all momentum-dependent edges, the scalar functions of $Q^2$ follow by reducing its off-diagonal block into singular vectors.

## Direct flux test

Take one flux quantum through N cells. In a Landau gauge use a cyclic x shift and diagonal y phases $2\pi j/N$, with z fixed. The discrete graph is unexpanded. Diagonalize the upper block above. Compare to a rival $W\mapsto W^2/4$ with the same gap, small-momentum curvature, threshold current, one zero and leading g. It costs a new longer path. It has a smaller leading commutator. It need not have the same magnetic stiffness.

| N | Doublet separation / center | Divided by $\sqrt{2\kappa}$ | Flattened rival |
|---:|---:|---:|---:|
| 32 | .59993 | .95735 | .06056 |
| 64 | .43301 | .97720 | .02144 |
| 128 | .30963 | .98818 | .00763 |
| 152 | .28465 | .98999 | .00590 |
| 256 | .22022 | .99398 | .00271 |
| 384 | .18017 | .99596 | .00148 |

These are ratios of magnetic eigenvalue differences. The energy check below uses the full pole. At N=152 the script also varies a boundary phase. A proposed emulator could use N=128 and 256, calibrating only the dispersion near zero. At 256 a combined error below .049 on this ratio would separate the point means with at least 90% Gaussian design power at the recorded threshold. A joint scan tests the exponent. Reversing the field checks the sign convention, though either orientation gives the same splitting magnitude. Record both branches including failed preparations. Loss or an unresolved line is not a zero splitting.

## Comparison with a real trap

[Fan et al., page 2](https://arxiv.org/pdf/2209.13084#page=2) quote about 149 GHz cyclotron and 173 MHz anomaly frequencies at 5.3 T. Their ratio is .001161 before detailed trap corrections. Grant the recoil and rest calibration for C even though the emergent photon fails. Use the cyclotron scale alone to estimate

$$
\kappa=\frac{b}{2h}\frac{h_{\rm P}\nu_c}{E_{\rm ann}}
$$

with $h_{\rm P}$ Planck's constant in eV seconds, $E_{\rm ann}=511003.1$ eV, and dimensionless h the energy curvature coefficient. At .01 and .025 the values exceed one, so the weak-field identification is invalid. At .05 the implied flux is .04181. Neighboring integer cells N=150 and 151 give centers 149.25 and 148.26 GHz and **separations 42.76 and 42.34 GHz**. Solving the nonlinear Schur equation instead of linearizing the small energy shift changes the ratios by less than .000005. The quoted GHz values use the linearized conversion. An alternative calibration matching one line instead of their center leaves a second line tens of GHz away.

As a visibility check, reconstruct all 37 spinors in each of the first three states from the magnetic eigenvectors. With an x electric dipole on every orbital at its vertex and the periodic cut far from the guiding center, the two squared dipole matrix elements from the ground state are **5.14 and 6.80** in squared pitch units. Neither line is forced dark by the model. The missing ordinary near-degeneracy is the stronger problem. Actual spectroscopy uses driven transitions and spin readout. Transition strengths, the anomalous magnetic moment, axial confinement, cavity corrections, line searches outside the scan range and population histories would have to be modeled before quoting a detection likelihood. There is no claim that a published scan set an upper limit on a remote satellite. The comparison contradicts identifying this specific pair with the measured levels under the stated map.

[Published lattice work on the zeroth Landau level](https://arxiv.org/abs/2210.01463) provides context for sensitivity to the discretization. [Multiband spin splitting in bismuth](https://arxiv.org/abs/1507.05996) illustrates why a g factor alone does not fix the interband current. The proposed fractional-power test is specific to the stated Wilson term. Its observation in a simulator would test engineered dynamics, with no direct implication that spacetime is discrete.
