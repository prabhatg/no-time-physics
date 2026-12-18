# Mobile quartet test at intermediate coupling

[Plan](review-plan.md) · [Two-orbital extension](escape.md) · [Code](mobile.py) · [All poles and detectors](mobile.log) · [Bounds](controls.log)

The [306 quartet interaction](../LAW-0306/mirror.md) has isolated on-site Hamiltonian $-g(c_1c_2c_3c_4+\mathrm{h.c.})$ up to a constant. A charge-four SU(4) singlet preserves number modulo four. This is a different representation from the older Spin(10) interaction. No measured particle mass, continuous number symmetry or confinement follows.

## Two approximate mobile propagators

Use the same translation-invariant Wilson slab with open depth of 2m cells, m=4,16,64. The last weak layer is $A_m$. The strong side begins at $B_m$. Inspect each of the t=2,4,6 corners where the kinetic spin term vanishes. For every integer ratio g/t=1…30 embed two different local descriptions into the hopping problem. Spatial mobility is present in the inherited dispersion. Only corners are sampled. Momentum scattering and intercluster vertex corrections are omitted. This is not a full mobile many-body diagonalization.

* **Atomic.** The local ground state has half occupation, and addition and removal each cost g. Use $G(z)=z/(z^2-g^2)$ or its equivalent auxiliary level. The atomic zero is built in.
* **Vertical dimer.** Keep the vertical hopping −1 and both quartet interactions in every strong pair $B_j,A_{j+1}$. Compute the isolated 256-dimensional Fock problem. For one flavor form the two-by-two addition and removal resolvent from ground-state matrix elements, grouping degenerate poles. This real problem has $G(z)=W(z-P)^{-1}W^T$ with $WW^T=I$ checked. Keep the terminal $B_{2m}$ as an atom. Connect projected physical modes by the remaining hopping t and free weak-chain terms. The resulting banded single-particle pole Hamiltonian is diagonalized in the two detector windows. The representation conserves spectral weight. The self-energy approximation is the use of isolated cluster poles in the coupled system.

At zero frequency the dimer's diagonal response vanishes by particle-hole symmetry. Write $c=G_{BA}(0)$, $d=\sum_\alpha W_{B\alpha}^2/P_\alpha^2$ and $r=|tc|$. Driving each cluster from the preceding A amplitude passes its magnitude forward multiplied by r, with no B component at zero. The cluster norm cost is $t^2d$ times the incoming weight. This gives a second evaluation of the normalized interface residue
$$Z_{A_m}^{-1}=\sum_{j=0}^{m-1} t^{-2j}+t^2\left[d\sum_{j=0}^{m-1}r^{2j}+r^{2m}/g^2\right].$$
The terminal term is the atom. The atomic comparison uses c=0 and $d=1/g^2$. All 540 combinations agree with the independently projected near-zero eigenvectors within $10^{-6}$. Growth or decay into the strong side changes at r=1 in the approximation. The predicted possibility of a transfer to the far boundary **did not occur** in this grid.

| t | Largest r | Atom A at g/t=1 | Dimer A at g/t=1 | Dimer A at g/t=30 |
|---:|---:|---:|---:|---:|
| 2 | .780016 | .428571 | .209017 | .749375 |
| 4 | .106124 | .483871 | .464406 | .936524 |
| 6 | .029057 | .492958 | .484852 | .971173 |

At m=64 the .05 and .1 addition-plus-removal windows coincide to the displayed precision. The strong B detector has no resolved weight there in these approximations. A measurement of B alone would thus miss the retained mode. An emulator should vary m, measure both sides, and test near t=2, g/t=1 where the A estimates differ most. A different termination or a self-energy connecting more than two orbitals remains a serious rival.

## Full mobile inequality, independent of the pole embedding

Use the [303 hopping-star proof](../LAW-0303/slab.md) with the quartet gaps and the same assumptions on periods and zero background. For one fixed spin quartet let P project onto its local ground state. The star norm bound is $M=4\sqrt{13}$. Half occupation and zero pairing give $\|SP\|\le C=\sqrt{26}$ since each of four orthogonal external channels contributes 13/2. A removed intersite edge has the conservative bound 2 used in 303. Both odd and excited-even local gaps are at least g. Projecting the ground-state equation separately onto these parities bounds their norms by
$$o=C/(g-M^2/g),\qquad e=Mo/g,\qquad q=o^2+e^2$$
for g>M. For the interface annihilator b and dressing $X=[b,P]$, $[D,X]=b-QbQ$ with $Q=1-P$. The same disjoint and overlapping-star estimate as 303 gives
$$Y_*^2=C^2[(1+2\sqrt{2q})^2+24(8e+8q)+144o/C].$$
Here $P[S,X]P=0$ by the singlet half occupations and no pairing. The same-site term uses the sum of squared b and adjoint norms on SP and the two excited blocks. There are at most 24 other centers within two spatial steps. The term for a removed nearest-neighbor hopping uses six centers with the conservative edge bound. This imports the written operator estimates in 303, with no fitting to the mobile spectra.

For m≥2 use $c_*=t^2/\sqrt{1+t^2}$. Outside the window of half-width δ the escaped profile amplitude is bounded by $b_* = c_*/g+c_*(\sqrt q+Y_*/g)/\delta$. When this is below one, a lower bound on adjacent amplitude is $\sqrt{1-t^{-2}}\sqrt{1-b_*^2}-\delta/[t(t-1)]$, clipped at zero, from the weak B equations. The [Arb evaluation](controls.py) at g/t=30 is vacuous at δ=.1. Even the profile estimate requires δ above .6655, .5079, .4529 respectively to be useful there. At g/t=120 it already guarantees more than .0659, .1439, .1795 adjacent weight respectively in the .1 window. Positive lower bounds persist as g increases since every error term decreases.

**Scope.** A symmetric phase with a uniform gap larger than .1 cannot persist into this large-coupling regime. The exact intermediate mobile problem, including whether the gap could be smaller or vanish, stays open throughout the requested 1…30 scan. Both numerical embeddings disfavor such a phase at the corners. Their agreement is correlated through the cluster ansatz. The result changes neither the dark matter ledger nor the nuclear spectrum.
