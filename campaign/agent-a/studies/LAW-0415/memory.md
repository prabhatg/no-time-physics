# From reversal to a quark interaction

## Prior work and decision order

The [0413 historical screen](../LAW-0413/history.md), [0414 orientation test](../LAW-0414/study.md) and [phase rival](../LAW-0414/math414.md) precede this study. For the supplement we checked [0164](../LAW-0164/loops/README.md), [0165](../LAW-0165/axion/README.md), [0166](../LAW-0166/anomaly/README.md) on thresholds, shift directions and anomalies, [0258](../LAW-0258/cp/README.md), [0259](../LAW-0259/axion/README.md), [0260](../LAW-0260/bridge/README.md) on spin, EDM vulnerability, curvature and reheating, and [0411](../LAW-0411/study.md) on cutoff operators. None forces a map from record order to the quark phases.

Prior art includes [Bég–Tsao](https://doi.org/10.1103/PhysRevLett.41.278), [Mohapatra–Senjanović](https://www.sciencedirect.com/science/article/abs/pii/0370269378902435), [Babu–Mohapatra](https://doi.org/10.1103/PhysRevD.41.1286) and [Hall–Harigaya](https://arxiv.org/abs/1803.08119) on discrete symmetries and parity. Compare [Nelson](https://www.sciencedirect.com/science/article/pii/0370269384920252), [Barr](https://doi.org/10.1103/PhysRevLett.53.329) and [Bento–Branco–Parada](https://inspirehep.net/literature/29929) on spontaneous CP and vectorlike matter, [Dine–Draper](https://arxiv.org/abs/1506.05433) on quality and radiative issues, [one-loop matching](https://arxiv.org/abs/2506.03257), [two-doublet flavor solutions](https://arxiv.org/abs/2506.13853) and [Peccei–Quinn relaxation](https://doi.org/10.1103/PhysRevLett.38.1440). Historical checks include abstracts and citations. We did not reproduce their UV models. No priority claim for parity, a triangular determinant, spontaneous CP or a vectorlike quark. The campaign's new tests combine an operational reversal of a local record with a one-path obstruction, and derive a matrix criterion and cubic leakage invariant for the earlier directed interaction.

The [supplement](arrow-lock.md) ranked below #857 before its measurement tests. The original question was already under calculation. B's observation that a real cubic can be solved with two phases rules out using the cancellation alone as evidence.

## What reversal actually constrains

Take equal probability for an order and its dual. Tensor this with a gauge theory with arbitrary angle. The order marginal is unchanged. An entropy gradient can distinguish ends while staying invariant under charge conjugation and spatial inversion. No representation of CP on matter has been specified. Time reversal in quantum mechanics additionally conjugates amplitudes. With true microscopic T, a physical color angle that changes sign, conventional integer sectors including charge one and no massless rotation, $e^{i\bar\theta}=e^{-i\bar\theta}$. This permits 0 and π modulo $2π$. Positivity of the mass determinant and the zero bare branch are additional choices. A CP-odd curvature density needs its own transformation law, topology and coefficient.

Put a two-state memory on adjacent records with Hamiltonian $-J\sum Y_iY_j$, $J>0$, where Y is Pauli Y. Conjugation K reverses Y, and a unitary product of Pauli X also reverses Y. Assign these to T and the memory part of CP. Both preserve the energy. A connected domain has two minimum-energy product states with opposite readings. A disagreeing link costs $2J$. The finite Gibbs state has zero odd mean without boundary selection. Preparation, graph, coupling and Y reference are supplied. Reversing arrival order at fixed Y leaves the proposed interaction unchanged. A CP-even arrow cannot linearly polarize this CP-odd field in a CP-symmetric state.

Represent the memory by a real pseudoscalar a with potential $\lambda(a^2-f^2)^2/4$ and an even Higgs portal. A static domain has $a/f=\sigma=\pm1$. Add a vectorlike $(3,1,-1/3)$ pair with mass M and an exact sign symmetry on D and a. Take real light Yukawas, $M\bar D_LD_R$ and $ia\bar D_L g d_R$ plus conjugates, with $fg=M(1,1,1)/\sqrt3$. The sign symmetry forbids the bare upper-right Yukawa. Local kinetic terms allow stress and charge exchange. Prescribing a varying background requires work. The EFT uses a spacetime metric. No embedding of a lone triplet in a complete Spin(10) threshold is assumed.

$$
\mathcal M_d=\begin{pmatrix}m&0\\i\sigma f g&M\end{pmatrix},
\qquad m=O\,{\rm diag}(d,s,b),\quad O\in SO(3).
$$

Rephase both chiralities of D by i. All entries become real, the determinant stays positive and the color angle does not shift. CP times the sign symmetry leaves each domain invariant, including scalar fluctuations. Without another CP source, anomalous breaking or a subsequent phase transition, perturbative CP-odd contributions vanish to every order. This also kills weak CP for any real row g. It rules out the nine-parameter fit. One can measure an odd memory locally while light quarks cannot distinguish its sign.

## A constructive escape, outside the lock

Add a CP-even memory E odd under the same sign symmetry. Let the first contact address adjacent ports 1,2 and the second 2,3. In units of M the lower row is $B=F+i\sigma G$, $F=(1,1,0), G=(0,1,1)$. The imaginary part of $B^\dagger B$ is $\sigma(F^T G-G^T F)$. This vanishes for one common family direction regardless of its phase. Two nonparallel directions are necessary here and still need real flavor misalignment.

Take $m=((1,1,0),(0,2,0),(0,0,3))$ in light units and $P={\rm diag}(1,4,9)$ the up squared matrix. The Schur complement of the heavy block of $\mathcal M_d\mathcal M_d^\dagger$ gives in the large M limit
$$H=m[I-B^\dagger B/(1+BB^\dagger)]m^T.$$
[Exact calculation](arrow.py) gives $\det[P,H]=-1728i\sigma/5$ and $\det\mathcal M_d=6M$. The nonzero invariant persists at sufficiently large finite mass by continuity. Changing both signs is an unobservable common rephasing. Changing just the odd path reverses the weak invariant. This proposed correlation needs an independent sign readout. A domain flip is neither available in a quark lab nor predicted to happen. No second fit or evidence claim.

## Gravity and quality

Compare unit coefficients as in 0411. At $f=M_I$, $\epsilon=f/(2.435\,10^{18}\ {\rm GeV})=2.111\,10^{-10}$. Without the sign symmetry, $c(a/M_*)g_s^2G\tilde G/(32π^2)$ is CP allowed. A fixed-slope translation of the neutron ceiling gives $|c|<0.576$ or $0.171$, assuming this term alone. Exact sign symmetry forbids it. For two memories the direct $Ea/M_*^2$ version gives $4.46\,10^{-20}$ at unit coefficients and equal scales. That estimate alone is unsafe. A dimension-five $iEa\bar D_L D_R/M_*$ changes the determinant by order ε. Also $\bar Q H D_R(E c+i a c')/M_*$ gives an upper-right column h. Exactly,
$$\det\mathcal M_d=M\det m(1-Bm^{-1}h).$$
For $q=\|B\|\|h\|/\sigma_{\min}(m)<1$, the disk bound on the phase is $\arcsin q$. At unit row norm and minimum Yukawa $4\,10^{-6}$ a worst aligned imaginary insertion requires effective coefficient below $2.31\,10^{-6}$ or $6.83\,10^{-7}$ for a uniform guarantee. Scale inversely with row norm. These are single-source benchmarks. For the single odd field both row and allowed column have the same imaginary character and the product is real. The two-path escape has no such general guarantee.
