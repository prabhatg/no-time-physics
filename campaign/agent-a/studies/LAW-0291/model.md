# Protecting a species and exchanging momentum

## What a stress coupling protects

[B #619](https://github.com/prabhatg/no-time-physics/pull/619) asked whether a species label eliminates the [parent decay](../LAW-0290/decay.md). The charged parent already has a common U(1). The energy-2 state emits a reference quantum of momentum magnitude 1/2 and leaves a transverse C state of energy 3/2 and the **same** charge. A generator diagonal in the original fields obeys $[Q,A_i]_{0C_i}=(Q_0-Q_{C_i})/2$. A distinguishing charge and a neutral rod require that matrix entry to vanish. Removing the lower coupling spoils the cancellation of the light and heavy contributions to the slope.

In the diagonal control start with independent complex species, independent phase rotations and a neutral perturbation multiplying their symmetric stresses. Covariant derivative bilinears within each species are invariant under its constant phase. Thus each stress and the neutral factor commute with every such charge. [Lean](Stable.lean) proves closure under the product, sum and powers, and the vanishing matrix element between distinct charge eigenvalues. The conserved quantity is net species charge. Total particle plus antiparticle count need not be conserved. Mere symmetry of the stress indices does not imply any internal symmetry. In the metric-only control there is zero direct conversion width, no reference recoil at zero G and no curved pole of the kind sought.

**Stronger analytical test.** Hold the spatial pencil and canonical massless reference kinetic term fixed. In a shift-invariant two-derivative scalar metric with no timelike strain the cubic terms with one reference wave χ and two charged fields have two origins. A mixed metric entry gives $\partial_\mu\chi_i\,\partial^\mu\Phi_a\Phi_b$. Its symmetric field-index part integrates to a term proportional to the free wave equation. Its antisymmetric part is fixed by the spatial mixing. The term with two X gradients leaves a single spatial derivative on χ when expanded on X=x. For the pure transverse daughters this new amplitude is odd under momentum reversal while the fixed on-shell amplitude is even. The transverse projector is unchanged. Pairing directions gives $(|a+b|^2+|a-b|^2)/2=|a|^2+|b|^2$. Apply the Lean real identity separately to real and imaginary parts. Therefore the partial width remains at least $1/(32\pi F^2)$ for the parent transverse sector. Its two computed channels without extra terms gave $0.01520<F^2\Gamma<0.01532$. The bound assumes unchanged external modes and fixed two-derivative quadratic action. Additional timelike strain can supply even terms. A cancellation allowed by algebra is not a symmetry proof.

## New action

**Assumptions.** Keep minimal Einstein and Maxwell actions. For neutral shifts X and Y take background $X^i=x^i,\ Y=t$ in a weak-gravity local patch, and a complex multiplet $\Phi=(\phi,B_i,D_i)$ with one common charge. In signature −+++ use the kinetic target

$$F^2|dX|^2+K^2 dY^2+\left|D\Phi+\sum_i A_i\Phi\,dX^i+i\mu\Phi\,dY\right|^2.$$

Contract with $-g^{\mu\nu}/2$ in real-component normalization. Use the parent quartic $\lambda|\phi|^4/24$ with λ positive for the contact test. Spatial $2A_i$ are real skew with entries g on 0–B_i and h on B_i–D_i. Use $M_b^2=\operatorname{diag}(1,M^2,2)-\sum A_i^\dagger A_i$ with repeated satellite masses. Take $g=h=\sqrt{4/27}$ and $\mu_0=\mu_D=1/3$. Compare

| Case | M² | μB | Status |
|---|---:|---:|---|
| A | 931/432 | 1/12 | original forecast |
| B | 169/81 | 1/9 | repair after finding a quartic error |

These are supplied dimensionless scales. A positive triangular target gives the common metric principal symbol as in [LAW-0290](../LAW-0290/cone.md), including Einstein and Maxwell in wave gauges. The full canonical matter Hamiltonian has positive squares. For evolution about Y=t, use $H-Q_Y$ with unit background rate. Completing the Y momentum square and translating the matter momentum by $i\mu\Phi$ leaves the potential block $M_b^2-\mu^2$, up to a constant background energy. Its minimum diagonal-minus-absolute-off-diagonal row bound is 2/3 for both cases ([exact arithmetic](poles.log)). The homogeneous energy curves spacetime at finite G. Treat the test as local, with finite positive F,K and negligible changes in the homogeneous charges per unit volume. No cosmological Minkowski solution or UV completeness is assumed.

## Dispersion and source readings

In a real phase convention the free pencil at charge q=±1 is

$$D_q=\operatorname{diag}(1,M^2,2)+sI+\sum_i k_i T_i-(E-q\mu)^2,\qquad s=|k|^2,$$

where the real symmetric T have the g,h edges above. Equivalently $T_i=-2iA_i$ before the constant phase rotation. Let $t_i=k_i^2,\ P=\sum t_i^2,\ x=1+s-(E-q/3)^2,\ b=M^2+s-(E-q\mu_B)^2,\ z=x+1,\ G_0=g^2=h^2$. The central mode solves

$$x=\sum_i G_0 t_i/R_i,\qquad R_i=b-G_0t_i/z.$$

At $w_q=1+q/3$ each $R_i\ge16/27$ and the Schur complement is at least $3s/4$. Positivity at zero energy and matrix concavity between 0 and $w_q$ give a global minimum at rest. Define $\Delta_q=M^2-[1+q(1/3-\mu_B)]^2$ and $\alpha_q=1-G_0/\Delta_q$. Then $E_q=w_q+\alpha_q s/2+\cdots$.

A common shift $\mu\to\mu+cI$ is removed locally by rephasing with Y. E shifts by qc and the generator of Y translations changes accordingly. This argument assumes no externally pinned charged phase, winding obstruction or reservoir fixing a separate chemical potential. A **single uncentered squared frequency** is not an invariant calibration. Use equal-charge differences $d=E_+(k)-E_+(0)$ and kinetic mass $1/\alpha_+=4/3$ to form $W=2d/\alpha_++d^2$. In this convention it equals $E_+^2-16/9$. Its slope is one by calibration.

**Exact checks** in [poles.py](poles.py). For A, $W=s-P/12-3s^2/256+O(s^3)$. The original prediction failed. For B the radial quartic cancels. Writing $e=4/3$, the conditions $M=e+\mu_B,\ g^2=4\mu_0\mu_B$ make the h=0 active determinant factor into $(e^2+s-E^2)[(e-\mu_0+\mu_B)^2+s-(E-\mu_0-\mu_B)^2]$. Restoring h leads to

$$W_B=s-P/12+(73/768)sP-\sum_i t_i^3/48+O(s^4).$$

For rays with one, two and three equal nonzero components k, the coefficients of $k^6$ are 19/256, 65/192 and 203/256 versus 1/360, 1/180 and 1/120 for nearest neighbors. Agreement ends at quartic even for the calibrated positive pole. There is no nonzero minimum energy for a discrepancy. On axis a resolution ε in W estimates onset of resolvability as $k\sim[\epsilon/(19/256-1/360)]^{1/6}$ only in the expansion regime.

**Charge-balanced tests.** The squared half-energy of a tagged opposite-momentum pair has slope $(\alpha_++\alpha_-)/2$. Minimizing the total energy at fixed small total momentum instead gives squared-energy slope $2\alpha_+\alpha_-/(\alpha_++\alpha_-)$ by completing the square. These are 285/344 and 78/95 for A, 33/40 and 9/11 for B. A relativistic particle and antiparticle with the same common speed would give one for both. B has sum of kinetic masses 22/9 against pair rest energy 2.

More generally, center the two positive rest thresholds by opposite shifts so each becomes w. In a conjugate basis both rest pencils $M^2-(w\mp\mu')^2$ are positive semidefinite, assuming isolated first roots on both sides with positivity between. A unit positive-sector kernel vector v then has $\langle\mu'\rangle\le0$ by the opposite pencil. Testing the moving lowest pencil on v along ±k forces zero linear expectation for a stationary edge and squared slope at most $1/(1-\langle\mu'\rangle/w)$. Equality forces the opposite pencil to kill v, hence $\mu'v=0$. Matrix Cauchy–Schwarz at the moving edge then forces $Tv=0$ as in the [parent proof](../LAW-0290/cone.md). Exact saturation decouples the mode in this class. A slope measured after freely choosing a charged energy origin can hide this obstruction.

## Mechanical recoil survives

In the positive sector let $L=E-\mu,\ P_i=k_i I+T_i/2,\ B_v=v^\dagger L v>0$. Varying the kinetic term with respect to the metric gives the intrinsic stress energy and momentum per normalized excitation
$$H_v=v^\dagger L^2v/B_v,\quad J_i=v^\dagger\{L,P_i\}v/(2B_v),\quad
\partial_iE=v^\dagger P_i v/B_v.$$
The shift records per wave are $Q_Y=H_v-E$ and $Q_{X_i}=k_i-J_i$. A homogeneous shift adjustment balances them at fixed total charges, giving E and k for the compensated excitation in the infinite-volume limit. The local stress is invariant under simultaneous energy rephasing. Generally $J_i\ne E\partial_iE$. Translation balance and conservation of the intrinsic stress alone are different tests.

Use [Arb](waves.log) for the parent's elastic interchange $(2u,u),(0,u)$ with its axis swap, $u=2\pi/L_{\rm box}$. The fixed-momentum central component and contact coupling are nonzero. In B at size 8, the x stress change divided by u³ is −0.06682484, while using frequency times group velocity gives +0.08375030. At size 64 these are +0.04841387 and +0.94312888. The true asymptotic ratio is 1/16 for B and 87/1024 for A. The missing x and y impulse goes into the X background, with a mechanical energy cost at finite volume. Y charge is unchanged by exchanging axes. These are wave projections and kinematic exchanges, without a claim that a finite isolated resonator stays exactly on resonance after recoil.
