# G22 · Can an internal material state generate the missing radial distance?

**7 December 2026.** A scalar state that changes signal delay even in an unstrained material produced a first-order radial distance excess. Ordinary elastic displacement alone gave zero in G21. On 13 held-out paths with nonzero weak-GR excess, the new rule produced 15.0%–44.6% of the target. On two paths wholly inside a hollow mass shell, it predicted a negative excess. Weak GR gives exactly zero for that observable in the cavity. The candidate failed all 15 distinct gap comparisons.

## What the instrument measures

Two spherical rings lie at labels R and T=R+L. A local signal measures the radial path and guided arc lengths at both rings. Correcting the radial propagation time for the known clock rates gives a radial signal length. Dividing each arc length by its angle gives a signal-inferred circumference radius. The **gap excess** is the radial length minus the difference of those two circumference radii. It is zero for concentric rings in flat Euclidean geometry with a uniform spatial delay standard. The study compares the first derivative of this excess with respect to central source mass. A strictly constant change in the spatial standard across an annulus cancels. A radial variation can survive.

The radial echo is also recorded directly on the supported launch clock. The second directional measurement is a guided round trip along an arc of angle 0.2 at R. The benchmark and candidate identify supports using the same reference labels. The directional measurements can consequently respond to a change of support positions even when the gap excess is the same.

## Independent state and calibration

The new degree of freedom q is readable on its own and belongs to a substrate spanning the full domain, including the source cavity. Per unit source mass its proposed static equation in three spatial dimensions is

$$-D\nabla^2 q+Pq=4\pi g\rho.$$

D penalizes gradients, P penalizes a nonzero local state, and g is its assigned coupling to source density. Its range is √(D/P)=24 reference lengths. A gate’s relative delay responds to strain e and state q as 1+10.5e+hq to first order in the applied perturbation. The inherited elastic body occupies radii 12 to 96, with a free inner surface, fixed outer surface and two stiffnesses. The internal field exerts no backreaction on the prescribed source or elastic displacement at this order. No claim of reciprocal source dynamics is made.

We set D=2, P=2/24², g=1.5 and h=0.8 before scoring. A separate synthetic bench inferred the four values from two spatial modes driven on a flat periodic chain, an independent source injection and the phase of an isolated gate biased in both directions. All four were recovered to within 2×10⁻¹¹ relative. The gravity solver uses those recovered values. This establishes that the parameters are separately readable in the specified apparatus. The constants, calibrators and association of scalar charge with mass were supplied. There was no fit to a gravitational observable and no laboratory measurement.

The three unit-mass profiles were a compact uniform ball of radius 6, a diffuse uniform ball of radius 42 and a thin spherical shell of radius 40. Each was tested on the five radial intervals [20,28], [28,36], [34,46], [48,60] and [60,70]. A separate Green-function computation recorded all 15 signed predictions before the finite-element results were scored. The elastic readouts were repeated at two material stiffnesses. The gap is independent of that stiffness at first order, so the 30 rows contain 15 distinct gap tests. No random draws were used.

## Why the hollow source separates the rules

Let v be the elastic displacement per unit mass, and let U be the positive Newtonian potential per unit mass, normalized to vanish at infinity. The lapse is supplied as exp(−MU), with source mass M. The signal's radial contribution to the spatial length slope is 10.5[v(T)−v(R)]+h∫q dr. Its circumference-radius slope at x is 10.5v(x)+hxq(x). Subtracting gives the identity

$$E_q=h\left[\int_R^T q(r)dr-Tq(T)+Rq(R)\right]=-h\int_R^T r q'(r)dr.$$

For static weak GR with nonrelativistic source stresses negligible at first order, the isotropic spatial scale per unit mass is U. The benchmark gap is therefore ∫m_enclosed(r)/r dr, where m_enclosed is the fraction of total mass inside r. That integral vanishes inside a hollow spherical shell. Both supported clocks there have the same rate, which may differ from a clock at infinity. The GR null applies to the gap excess and the differential clock and release controls. Uniform-potential coordinate-label echo shifts need not vanish. [Weak-field GR, Carroll §6](https://ned.ipac.caltech.edu/level5/March01/Carroll6.html)

For a positive thin-shell source at radius a, the regular screened solution inside is proportional to sinh(κr)/(κr), where κ=√(P/D). It grows outwards. With positive h this gives a strictly negative gap for every interior annulus. The slopes on the two cavity paths were −0.0084540 and −0.0161330 per unit source mass. Both miss the frozen absolute null tolerance of 10⁻⁷. The effect survives mesh refinement and follows from the screened field equation independently of the strain solver. [Screened Poisson equation and Yukawa Green function, Princeton Physics 501](https://kirkmcd.princeton.edu/examples/ph501set11.pdf#page=23)

## What the controls isolate

| Spatial rule | Radial echo | Guided arc | Gap excess | All three |
|---|---:|---:|---:|---:|
| Screened internal state + G21 elastic response | 0/30 | 0/30 | 0/30 | 0/30 |
| Screened state alone at original gain | 0/30 | 0/30 | 0/30 | 0/30 |
| Elasticity alone | 0/30 | 0/30 | 4/30 | 0/30 |
| Remove pinning, keep original gain and strain | 0/30 | 0/30 | 4/30 | 0/30 |
| Remove pinning, impose unit gain, keep strain | 0/30 | 0/30 | 30/30 | 0/30 |
| Remove pinning, impose unit gain, suppress strain | 30/30 | 30/30 | 30/30 | 30/30 |
| Retain screening, impose unit gain, suppress strain | 0/30 | 0/30 | 0/30 | 0/30 |
| Prescribed GR spatial factor | 30/30 | 30/30 | 30/30 | 30/30 |

The four gap passes for elasticity alone and for the original unpinned gain are the two exact cavity nulls at two stiffnesses. Nonzero targets were scored at 1% relative tolerance. On the same exterior path from 48 to 60, the GR gap slope was 0.223144 for all three equal-mass sources. The screened model yielded 0.046632, 0.062177 and 0.070981 for the compact ball, diffuse ball and shell, respectively. A multiplicative gain cannot eliminate this source-profile dependence.

The supported-clock ratio and differential acceleration on release both passed all 45 positive-mass controls (M=0.0005, 0.002 and 0.008). These reuse the prescribed Newton potential and G01 lapse independently of q. The code also tests zero source, two cavity paths and the sign of tidal compression inside the diffuse ball. The successful clock and release comparisons establish consistency of the controls only.

## What would have to change

Agreement of the gap on *every* annulus would imply (hq)′=U′ wherever the fields are smooth. With continuous potentials and both normalized to vanish at infinity, this requires hq=U throughout. For the stated constant-coefficient field equation and arbitrary compact source profiles, the exterior then requires P=0, while the source normalization requires hg/D=1. The synthetic bench gives hg/D=0.6. Removing pinning alone restores the hollow-source null and gives 60% of each nonzero GR gap. Imposing both conditions restores every gap. The fixed-label directional echoes still respond to G21 strain, and they pass once that contribution is suppressed.

These conditions concern this linear static field family and its assigned readouts. The successful control inserts the Poisson operator, normalization and a choice of probe coupling. The experiment supplies a Euclidean reference, bond and gate scales, continuous evolution for clock and phase calibration, a Newtonian source potential, and separate responses of clocks, free matter and signals. It establishes neither independently emergent spacetime nor nonlinear Einstein dynamics in 3+1 dimensions.

## Reproducibility

The archive includes the frozen protocol and signed predictions, 196 raw calibration readings, both field solvers, the mechanical solver and its continuum check, the 240 spatial observations, 60 clock and release configurations, 45 refinement rows, figure, runtime versions and checks. On meshes of 360, 720 and 1,440 radial elements, the maximum absolute gap error against the independent signed predictions fell from 3.05×10⁻⁶ to 7.64×10⁻⁷ to 1.91×10⁻⁷. The finest endpoint q error was 9.72×10⁻⁹. For the cavity slope the residual numerical error was below 2.5×10⁻⁸ absolute. The largest elastic displacement error on the chosen mesh was 6.19×10⁻⁶ per unit source mass. Source assumptions, exact scoring rules and replay commands are included.
