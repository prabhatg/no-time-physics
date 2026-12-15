# Does the bond exchange select one speed?

**Phase first.** The compact phase of this separate Hamiltonian rival is **unresolved**. The quadratic, noncompact comparison has a massless transverse pole by construction. Its coefficients imply an isotropized stiffness $\beta_{eff}=\sqrt{I\kappa}$. At the tuned unit-speed crossing below it is only .18844 at m=.1, versus the roughly 1.01 Wilson-action benchmark in [B's review of #395](https://github.com/prabhatg/no-time-physics/pull/395). That transition cannot be imported into this Hamiltonian with dynamical charges, anisotropy and a nonlinear square action. The small value warns against extending the expansion to a deconfined photon. We have no measured compact light pole, charged pole, asymptotic string tension or phase boundary here. Dynamical matter can break a flux string.

**Result in linear response.** The proposed LAW-0179 exchange scale cannot give equality in the assignment below. Another level of the same four-state bond can be tuned to give equality. The required tuning changes with the speed measurement. This is a separate continuous-time mechanism test, not evidence for the Euclidean transfer vacuum.

## What actually follows from exchange

Use J=1, $u=U/J\ge0$. The [old bond](../../LAW-0179/ring/README.md) has two distinguishable paths on left and right endpoints, hopping −1 on each, and penalty 2u for LL or RR. The even block of aligned and opposite assignments has diagonal 2u and 0 with off-diagonal −2. The two odd combinations have eigenvalues 2u and zero. Relative to the ground the odd opposite and odd aligned gaps are
$$
 \Delta=\sqrt{u^2+4}-u,\quad \Lambda=\sqrt{u^2+4}+u,\quad \Delta\Lambda=4.
$$
The first is the neutral exchange splitting. Neither is automatically a coefficient of link flux. The old neutral swap alone cancels its Peierls phase.

**Explicit extra assumption.** Use the same matrix on neutral ancillary two-state labels per path. At a link store integer E. For magnitude n excite all bond copies in tiers 1 through n with multiplicities $2j-1$ in tier j, choosing the same odd branch of gap G throughout. A separate sign register resolves orientation. On this constrained code the vacuum-subtracted bond energies sum to $GE^2$. A unit shift changes the sign or tier labels as required. Positive flux makes the plaquette fail to commute with this cost in general. This construction fixes the coefficient once one chooses the code. It assumes a constrained subspace, a prescribed shift and an unbounded resource as the cutoff grows. It is not a derivation of a Gauss law or of the shift from the bond. Using electrically charged dimers instead would require additional Gauss dressing. U remains a second microscopic parameter.

At cutoff M a truncated shift has one blocked raising arrow. A spin-M quantum link $S^+/\sqrt{M(M+1)}$ instead has increasingly reduced matrix elements near the wall. Both give $[E,X]=X$. At E=1 the truncated shift commutator with its adjoint is zero for M≥2, the quantum link gives $2/[M(M+1)]$, checked at 2,4,8,16. Neither supplies an infinite-volume test. The energy commutator $[GE^2,X]=GX(2E+1)$ survives away from the wall.

## Magnetic and electric responses from the same charged squares

Put two hard-core bosons on each spatial square, with −J hopping and total twist φ, and energy 2U on adjacent pairs. Use a separate species per face, same u, one copy. A compensating background of six units per cubic vertex neutralizes the face filling on average, in addition to the Wilson half-filling reference. The penalty and matter inventory are new. This test starts from neutral filling at fixed trivial background links. Gauss-compatible hopping includes the oriented link shift. The response is calculated with prescribed external links, without dynamical backreaction.

The two opposite-pair configurations have zero diagonal energy. They connect to four adjacent pairs with Gram diagonal 4 and off-diagonal magnitude $4|\cos(\phi/2)|$. Thus
$$
 E_0(\phi)=u-\sqrt{u^2+4(1+|\cos(\phi/2)|)},\qquad R=\sqrt{u^2+8},\qquad \kappa_f=E_0''(0)=1/(2R).
$$
This is a periodic nonlinear ring exchange. The cusp at π reflects a level crossing. The ground probability of adjacent occupation is $(1-u/R)/2$. For a uniform x-link phase the generator is the number on the right two corners. Subtract its mean one. Only the fully left and fully right configurations contribute, with equal amplitudes and opposite signs, so the resulting vector is dark at energy 2u with squared norm $(1-u/R)/4$. The dipole spectral response is twice this weight divided by the gap $R+u$ per face. Two face orientations contribute per axis. Therefore
$$
 I_f=(1-u/R)/(R+u),\qquad
 I_f(i\nu)=I_f(R+u)^2/[(R+u)^2+\nu^2].
$$
The static transverse kernel of a single square is exactly proportional to the lattice curl squared at quadratic order. Direct six-state diagonalization verifies the dipole sum to 1e−11 and extrapolated curvature to 1e−8 over ten u settings. At large u the stiffness falls as $1/(2u)$ and inertia as $2/u^3$.

## Two link assignments, one carrier calibration

Use the continuous-time [LAW-0180 Wilson sea](../../LAW-0180/polarization.md), r=1 and one species. Add **external** kernels to the bare rotor kinetic term in the noncompact derivative expansion,
$$
 I=1/(2G)+I_f+I_W,\qquad \kappa=\kappa_f+\kappa_W,\qquad c=\sqrt{\kappa/I}.
$$
The static potential has coefficient $1/(4\pi I)$ in front of inverse separation for unit magnitude charges. This assumes the same leading temporal kernel by gauge invariance. At m=.1 the carrier input kinetic speed is 1, its small-k squared-energy coefficient is 1.1, and the axial group speed at $k=\sqrt m$ is .991286. The speed at k=0 for this massive carrier is zero. Neither hopping nor mass is readjusted with u.

| u | c for Δ | c for Λ | Wilson kinetic speed |
|---:|---:|---:|---:|
| 0 | .59819 | .59819 | 1 |
| 1 | .60019 | .77790 | 1 |
| 2 | .52459 | .93816 | 1 |
| 4 | .37446 | 1.11868 | 1 |
| 8 | .23486 | 1.19191 | 1 |
| 16 | .14602 | 1.17649 | 1 |
| 64 | .06298 | 1.12319 | 1 |

**No Δ match at any u.** For the three masses below let $\delta=\kappa_W-I_W$. The inherited numbers have $0<\delta<.012$. Then $\kappa-I\le1/(2\sqrt8)+.012-1/4<0$ because $\Delta\le2$.

**Exactly one Λ match against unity.** The difference now equals
$$
 F=\delta+(3u-R)/[2R(R+u)]-1/(2\Lambda).
$$
It starts negative. Through u=3.1 set $t=u/R\le.75$. The middle term has derivative in t of sign $4-3t-3t^2>0$. The last term also increases. Above 3.1 use $5u^2-8>3uR$ and $\Lambda>2u$ to see the middle term exceeds $1/(2\Lambda)$. The root is unique in this response calculation.

| Wilson m | u at c=1 | dc/du there | Effective stiffness | Coulomb coefficient |
|---:|---:|---:|---:|---:|
| .1 | 2.494314 | .112403 | .188435 | .422307 |
| .001 | 2.437265 | .081058 | .277171 | .287106 |
| 10⁻⁸ | 2.435866 | .047676 | .471922 | .168624 |

At .1 matching the massive dispersion parameter requires u=2.980206 and matching the specified packet requires 2.418107. Even exact agreement with unity misses the former by more than 1%. These are nonzero-slope tunings. No preservation under dynamical dressing is known.

## Flow test and evidence

At m=.001 use [previous Wilson secants](secants.log) at fixed mass with $q=.25$ through .001953125, seven halvings, $\nu=2\sin(q/2)$. The absolute difference from 1 decreases on all seven halves at u=0,2,3,8,64 for both assignments. At u=3 the Δ estimate rises .44967 → .51210, the Λ estimate drops 1.05499 → 1.03897. These are external spatial and temporal secants. The sign of a coupled renormalization flow, including a change in the carrier dispersion, is unmeasured. At fixed finite u the common Wilson infrared log dominates in the formal massless limit, where the Coulomb coefficient also goes to zero.

[Pre-score protocol](protocol.md) · [Wilson coefficients](wilson.log) · [script](exchange.py) · [all scores](exchange.log). Run `bash replay.sh` with parent packages. The two Wilson input files are selected lines from LAW-0180 polar.log and flow.log. This audit reuses them for a new rival. Seven Z3 exclusions and one feasible assignment cover bond identities, charging and crossing inequalities. The external calibration, physical state, matrix elements and continuum limits are outside those proofs. Units of time ℏ/J and spacing one remain supplied.
