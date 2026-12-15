# Species, contact and sea energy on three heat scales

**Conditional audit of [B #394](https://github.com/prabhatg/no-time-physics/pull/394), items 1–2.** Take the half-filled free carrier response at zero background and extend its long-wave Maxwell coefficients to the whole Brillouin zone. This is an added effective description. The bare compact register with no electric dynamics does not supply these two oscillators. The sea and the induced field need an interacting vacuum subtraction before their sum can be interpreted as microscopic energy. [Protocol](protocol.md) · [inputs](../polar.log) · [calculation](trial.py) · [all grids](trial.log).

## Which trace is counted?

Use continuous time, unit lattice spacing, bare kinetic parameter 1 and m=.1. Let $d_i=4\sin^2(k_i/2)$, $d=\sum d_i$, and $d_\perp=d_y+d_z$. Import I and $c=\sqrt{\kappa/I}$ separately for each carrier. For two Maxwell modes of frequency $c\sqrt d$ the transverse ground displacement covariance is $Ic\sqrt d/2$ times the transverse projector. On a plane the normal component has eigenvalues $\lambda=(Ic/2)\langle d_\perp/\sqrt d\rangle_x$. The rival surface heat operator has eigenvalues $d_\perp$. The latter asks how much of the discrepancy is specific to reading flux as a heat operator. It changes the meter.

Write $s=r/(4\pi)$, $D=\sum e^{-s\lambda}/L^2$, $C=-\sum E_1(s\lambda)/(2L^2)$ over positive eigenvalues. For a continuum plane $D=1/r$, $C=-1/(2r)$. Compare dimensionless weights in resolution units, equivalently multiply all per-primal-area weights by r. Adopt the [earlier continuum proper-time threshold](../../LAW-0173/induction.md)
$$
 W_f=2n\,[e^{-x}-x E_1(x)],\quad x=m^2s,\qquad W=W_f+2+12rC.
$$
Here n=1 Wilson or 2 staggered light Dirac tastes. Two Weyl components count per Dirac. Vector polarization and contact are counted once. This uses the light inventory and a continuum covariant metric dictionary. It omits finite-cutoff Wilson partners in the heat coefficient and does not model an anisotropic gravitational regulator. In particular the massive Wilson squared dispersion starts with $m^2+(1+m)k^2$, and the photon speeds differ from the bare matter speed. No lattice curvature or Newton response was derived.

| Carrier, L=256 | r | rD flux | rC flux | W flux | W surface | W continuum |
|---|---:|---:|---:|---:|---:|---:|
| Wilson | 1 | .997 | −2.640 | −27.693 | −2.473 | −2.012 |
| Wilson | 4 | 3.949 | −7.807 | −89.723 | −3.579 | −2.039 |
| Wilson | 16 | 15.197 | −20.442 | −241.428 | −2.480 | −2.122 |
| Staggered | 1 | .994 | −2.347 | −22.189 | −.485 | −.024 |
| Staggered | 4 | 3.908 | −6.650 | −73.882 | −1.619 | −.079 |
| Staggered | 16 | 14.586 | −16.051 | −186.860 | −.602 | −.244 |

Neither meter meets both 1% gates at these scales. On the surface Laplacian rD is .737, 1.364 and 1.142. Its small-k symbol approaches the continuum form. In contrast, integrating over normal momentum gives the flux symbol a leading dependence proportional to $d_\perp\log(1/d_\perp)$ in infinite volume. The discrepancy cannot simply be assigned to the first subcell comparison.

## A cancellation that moves with the regulator

For Wilson use $-2\langle\sqrt{\sum\sin^2 k_i+(m+d/2)^2}\rangle$ per cell. For the one-component continuous-time staggered problem the negative band has half the full zone's states, giving $-\langle\sqrt{\sum\sin^2 k_i+m^2}\rangle/2$. Its two Dirac tastes are already included. Add $+c\langle\sqrt d\rangle$ for the two transverse half-quanta. The largest step in the separate integrals from 128 to 256 is below 6×10⁻⁹.

| Carrier at m=.1 | Sea | Maxwell | Sum | Sum with harder / softer photon cutoff |
|---|---:|---:|---:|---:|
| Wilson | −6.734713 | 2.615395 | −4.119319 | −2.691126 / −5.739319 |
| Staggered | −.599167 | 2.180808 | 1.581641 | 2.772519 / .230828 |

The last column multiplies the photon frequency by $1+d/12$ or $1/\sqrt{1+d}$. Holding c at its m=.1 value, the primary sum crosses zero at staggered m=4.18672, moving to 6.63137 or 1.13598 under those changes. No Wilson crossing is possible at that fixed c because the sea magnitude is at least $2(m+3)$ and the photon contribution is constant.

**Exploratory after scoring.** Recomputing c(m) using [the parent polarization](../polar.py) gives a staggered zero at **m≈3.23939** for this effective extension. Changing the grid and quadrature together from (64,32) to (128,48) shifts it by 1.4×10⁻⁷. Wilson stays negative at the sampled masses .01 through 8. No global root exclusion for running c is claimed. At any fixed mass the same slope allows photon multipliers $1/(1+bd)$ or $1+bd$ for $b\ge0$, continuously reducing the photon sum towards zero or increasing it without bound. Hence a cancellation can be arranged arbitrarily. Nothing fixes the residual counterterm or a regional stress balance.

Run **bash replay.sh** with the parent polarization source and log present. All results are synthetic. No new matter fits, physical temperature, clock or spatial standard are inferred.
