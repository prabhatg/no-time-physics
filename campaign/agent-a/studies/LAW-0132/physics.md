# How the same return count enters different physical measurements

## One conserved quantity and its limits

The [LAW-0131 interaction](../LAW-0131/scattering.md) gives an integrated longitudinal difference $A=\int(\rho-T_{xx})\,dt\,dx=27(1+H)/8$ and a delay of G equal to $3(1+H)/2$. Unit area and vacuum speed one are supplied. A is action-like, not the energy consumed by the source. Distinct measurements are linked only if that interaction transfers unchanged, the emission energy calibration is valid and contacts are controlled.

For any vector of readouts $Y_j=b+vH_j$ a single inventory identity gives

$$\sum_{j<N} Y_j=N(b+5v/8)+v(S_0-S_N)/8.$$

For readouts with additional terms of the form $g_j-g_{j+1}$ only a boundary correction survives. Agreement of steady means can therefore hide a different mechanism. The unknown action, couplings and reference scales cannot be inferred from conservation alone.

[64-return ledger](account.csv) assumes the same geometry each time, F detoured by 1/4, gap 1 and fixed orientation. Vacuum speed, effective guide and pulse directions are inherited. Each intact event has F₁ first iff high. The record at the local probe x=18 is normalized by the gain of the ideal integral meter in [LAW-0131](../LAW-0131/review.md).

| High count | Total A | G delay sum | Launch energy including bypass | Stock energy change | Probe sum at 18 |
|---:|---:|---:|---:|---:|---:|
| 39 | 347.625 | 154.5 | 158.25 | +.75 | 60⅓ |
| 40 | 351 | 156 | 159 | 0 | 61⅓ |
| 41 | 354.375 | 157.5 | 159.75 | −.75 | 62⅓ |

The chamber and the stock together use exactly 159 feed units per block. With the parent's full gap and detour range, a finite probe of half-width 1/16 has only the bounds $(64-K)/4+35K/36$ through $64/3+K$ for its sum. The pressure area is unchanged by complete shifts of crossing position. With a bypass directed along positive x the main-plus-bypass reaction at launch is $3(2K-64)/8-3$. Subsequent support, supply and return impulses must be included for a complete device. A time-shifted frequency component also needs an independent reference. If an elastic diagonal quantum phase exists as in the parent, the sum of interaction actions is A-total divided by two, up to phase constants. Angles use ℏ per radian and h per cycle. Measuring a wrapped phase cannot verify this identification without unwrapping and source compensation.

## What averaging erases

[Exact stationary comparisons](transfer.csv) use uniform phase on the 144-cycle. Both rival detectors preserve the two-pulse calibration by activating only on three-pulse preparations.

1. A detector reporting $A'=A+(27/8)(H-5/8)$ has the same mean 351/64. Its conditional high minus low response doubles. Read the conditional sums separately to distinguish it.
2. A hidden memory reporting $A''_i=A_i+(H_{i+1}-H_{i-1})/4$ preserves even the two conditional means. This is causal if a common preloaded phase determines both the detector setting and the future label, or if the report is delayed. It cannot anticipate an independently randomized later intervention. On the complete cycle, the residual and its product with H sum to zero by index shift. The neighboring covariances change from −231/512 on both sides to −199/512 and −263/512. Residual mean square is 1/32. Over a finite block the extra sum is a boundary term of magnitude at most 1/2.

Thus a returned average is useful for stable forecasts, yet can be the wrong test of a microscopic theory. Retain each pairing, reverse the sequence, vary the source and compare local stress directly. An arbitrary record-dependent detector can still imitate selected statistics.

## Exploratory test outside the guide

Take flat 3+1 geometry, two neutral scalar gradients $\partial_t\phi_1=a,\ \partial_x\phi_2=b$ and a longitudinal magnetic field $F_{yz}=m$. On constant backgrounds the parent scalar plus gauge determinant, κ=2, gives

$$L_0=\frac{1-\sqrt{(1-2a^2)(1+2b^2)(1+2m^2)}}{2}.$$

Restricted transverse tests cannot see the square of the dual of $d\phi_1\wedge d\phi_2\wedge F$, here $z=(abm)^2$. Add a function f(z) vanishing at zero. The homogeneous energy density is $aL_a-L$, and longitudinal pressure $L-bL_b$ since the magnetic component has neither t nor x index. The change in their difference is $4zf'-2f$.

At $a=b=m=1/2$, f=z shifts the difference by +1/32. This response could discriminate if the two models' total absolute uncertainty bands are each below 1/64. The rival $f=z(1-64z)^2$ hides both value and first derivatives there. At m=1/4 the difference shifts by −3/2048. A magnetic susceptibility measurement exposes it already at the matched bias. Its differential magnetic response at m=1/2 is $-1/2+\sqrt2/3<0$. The [table](bulk.csv) retains this warning and the scaled correction f/100, which has positive slopes at all four sampled biases. Neither positivity at four points nor this homogeneous calculation proves full stability, hyperbolicity or a viable vacuum. These are proposed tests, with no measured sample.

## Coverage

| Area | What the calculation assumes or predicts | Next discriminator |
|---|---|---|
| Mechanics and waves | Block impulse, stress and delay with fixed supports | Vary support mass and retain endpoint momentum |
| Special relativity and optics | Unit speed and straight guide supplied. Event order can survive unequal dwell | Test another geometry and compare held-time with contact-weighted results |
| Electromagnetism and fields | Shared determinant proposed. A longitudinal field activates an invisible coupling | Compare magnetization slope with signed pressure at a second bias |
| Quantum theory and information | Energy-covariant instrument assumed, count support and persistent phase derived | Recombine stock and work branches and compare with a purely classical source |
| Atoms and molecules | Discrete energies and gains are inputs | Recalibrate with two transitions having independent storage defects |
| Condensed matter, fluids and plasma | Material dwell, trace contributions and loss can bias the records | Measure density, flow, energy and detector efficiency on each return |
| Weak, strong and nuclear physics | No representation, interaction strengths or binding dynamics derived | Include binding and all escaping particles in a proposed returned charge ledger |
| Statistical physics | Stationary returns, conditional means and bounded fluctuations distinguished | Vary preparation, monitor heat and test for hidden invariant sectors |
| Gravity and general relativity | Energy redistribution alone. No metric dynamics, G or Einstein law derived | Compare complete sources at the same certified return section |
| Astrophysics and cosmology | Event-selected catalogs may differ from duration samples. No observation used | Calibrate duty cycle and selection before interpreting event ratios |

For scale only, suppose the stock gains energy Δ while a stationary source at −R loses Δ and the stock is at +R. With an externally supplied weak-field Newtonian model, the change at the midpoint is $+2G\Delta/(c_0^2R^2)$ toward the store for a gain. Loss reverses the sign. A real feed, simultaneous pulse dumps, supports, stresses and signal transport invalidate this two-body approximation unless separately controlled. Physical length R, the speed $c_0$ and the gravitational coupling are inputs.

The same recorded histories permit a time-parametrized theory with different intervals, or a relational account of the return map. Event phase does not determine metric time. Length survey, a dynamical spacetime and an irreversible preparation arrow remain independent open problems.
