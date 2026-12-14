# One energy and two derivatives

## Hypothesis and domain

Use spherical symmetry in 3+1 dimensions, signature −+++, positive outward normal toward increasing areal radius, asymptotically flat exterior, and G=c=1. Fix the radial order and require positive square roots on both sides of each shell. A static shell of proper energy $\mu$ at R takes the mass inside from $m$ to the value $F_R(m,\mu)$ just outside. Require identity at zero, autonomy under subdivision at equal R, unit cost on an empty background, and an **exact** incremental self-binding curvature.

$$
F_\mu=B_R(F),\quad B_R(0)=1,\quad F_{\mu\mu}=-1/R.
$$

The last premise extrapolates the weak-field self-energy of a thin shell. It is a strong constitutive assumption. With differentiability and positivity on the connected mass interval, $BB'=-1/R$ integrates to

$$
s_R(m)=\sqrt{1-2m/R},\qquad B_R(m)=s_R(m),\qquad
F=m+\mu s_R(m)-\frac{\mu^2}{2R}.
$$

Consequently $s_+=s_--\mu/R$ with $s_-=s_R(m)$ and $s_+=s_R(F)$. The corresponding [junction condition](https://arxiv.org/abs/2204.02435) is already familiar in relativity. This gives a conditional characterization of that branch. A rival $B=\exp(-m/R)$ admits subdivision and the same first weak-field slope but $BB'=-B^2/R$. Its finite law $R\log(\exp(m/R)+\mu/R)$ separates the assumptions.

## From a layer to the assembled system

Compose from center out to obtain $M_\infty$. Direct differentiation gives $F_\mu=s_+$ and $F_m=s_+/s_-$. Let $k_i$ be the product of $s_+/s_-$ over layers exterior to i. Then

$$
N_i=\partial_{\mu_i}M_\infty=k_i s_{+,i},\qquad
\partial_{R_i}M_\infty=k_i\left(\frac{\mu_i m_i}{R_i^2 s_{-,i}}+\frac{\mu_i^2}{2R_i^2}\right).
$$

The second derivative shown is a first partial with respect to radius at fixed proper energies. Independent static metric matching uses vacuum line elements with $g_{tt}=-k^2s_r^2$, $g_{rr}=1/s_r^2$ and continuous induced time across a shell. Starting at $k=1$ outside gives exactly the same products. In a gap the marginal cost of an infinitesimal inserted clock is $k s_r$. The independent extrinsic-curvature jump below gives $8\pi R_i N_i p_i=\partial_{R_i} M_\infty$. Thus with $A_i=4\pi R_i^2$,

$$
dM_\infty=\sum_i N_i(d\mu_i+p_i\,dA_i).
$$

The positive radius derivative is the energy cost of displacement at fixed stored energy. A freely expanding layer with internal work has a different variation. See also [shell thermodynamics](https://arxiv.org/abs/1503.00018). The mixed susceptibility for two layers is $-s_a(m)/(b s_b(m))$ with empty center and interlayer mass m. Central differences agree within $4.0\times10^{-9}$ at both endpoints.

[Assembly](assembly.py) differentiates by formal signed test insertions of magnitude 0.00001. [Force](force.py) uses step 0.0001 in radius with fixed ordering. These computations share inputs with the metric evaluator and test an analytic identity. They are distinct numerical paths, with no independent empirical evidence. Across 143 stacks (seed 106), maximum clock and pressure-derivative discrepancies are $1.45\times10^{-10}$ and $2.85\times10^{-11}$. Halving all layers at unchanged radii changes mass by at most $1.80\times10^{-14}$ relative to metric assembly. The exponential alternative misses by up to 0.069231 and 0.013405 respectively. Summing bare energies misses clock rates by up to 0.30. The [closed cycle](force.log) in radius and outer energy sums to −1.73 × 10⁻¹⁷. Reusing the same radius response on opposite legs leaves −0.00164452.

[Layer records](layers.csv) · [Stack maxima](assembly.csv) · [Mechanical comparison](force.csv)

## A causal change with a fixed exterior

For dynamics supply Einstein gravity separately. Prescribe outgoing null dust between fixed shells $a=4,b=10$ with a flat cavity and exterior mass $M=1.3$. The outgoing Vaidya interval and mass history are

$$
ds^2=-s_r(m)^2 du^2-2du\,dr+r^2d\Omega^2,\qquad
m=.95-qF(u/T),\quad F(x)=10x^3-15x^4+6x^5
$$

with x clipped to [0,1]. The schedule is external input. Match the inner and outer retarded coordinates V and U by $V'=s_a(m)$ and $U'=s_b(m)/s_b(M)$. On successive outgoing fronts the center C, intermediate I and exterior D accumulate proper times per unit u of $s_a(m),s_7(m),s_{18}(M)U'$. Ratios cancel a common relabeling of fronts. A local acceleration rule calibrated at the first endpoint predicts no change at C relative to D. At $q=.45$, C/D changes by +0.100251 while I/D rises from 0.882034 to 0.907605. C remains inertial and D has constant proper acceleration. The static cavity is flat but its rate relative to D depends on both boundaries.

[Radar](radar.csv) sends an inward pulse from D. Integrate $du/dr=-2/s_r^2$ through the annulus, add $2a$ in V for reflection at the center and use constant outgoing ray labels on return. D reads $s_{18}(M)\Delta U$. Static verification uses the radial integral of $1/s_r^2$ in each region with matched time normalizations. Across 12 histories the maximum endpoint or refinement discrepancy is below $4\times10^{-9}$. Flat controls give unit ratio, zero acceleration and round trip 36. Radar length is half the proper delay. No equilibrium rod measurement was supplied. Clock phases integrate the departure from the initial C/D against D proper time times prescribed local gaps 1 and 1.7 in units of ℏ. Their ratio is imposed.

On each spacelike $t=u+r$ slice the contributions $m(t-a)$, $m(t-b)-m(t-a)$ and $M-m(t-b)$ telescope to M. The middle one is in [0,q] by monotonicity. These are spherical mass increments, distinct from the two local calorimeter readings. At fixed R the junction equations with outward-minus-inward jumps give

$$
\mu=R(s_--s_+),\quad 8\pi p=[K^\tau{}_\tau]+[s]/R,\qquad
K^\tau{}_\tau=\frac{m}{R^2 s}-\frac{dm/du}{R s^3}.
$$

Use each side's own retarded coordinate. The null energy and radial momentum flux integrated over the sphere per local time have magnitude $-m'/s^2$ on the radiating side. The inner layer loses outward momentum to the beam and the receiver takes it up. Static supports must balance the impulses locally. Area work vanishes and the net vector momentum vanishes by symmetry. At $q=.45$ the local loss is 0.565826 and gain 0.486833. Their difference 0.078993 offsets the change in binding in the static endpoints. Flux integration closes within $1.4\times10^{-13}$. For a separate free mass 10 absorbing a directed photon of local energy E equal to the gain, kinetic energy $10+E-\sqrt{100+20E}$ is 0.011306. That recoil is absent from the supported model.

[Transport](transport.csv) · [Flight](flight.csv) · [Surfaces](surfaces.csv) store area times pressure in the p columns of the surface record.

## Why one fast pulse fails

Write $P=4\pi R^2p$ and $v=-m'$. The two surface loads are $P_{a0}+av/(2s_a^3)$ and $P_{b0}-bv/(2s_b^3)$ with 0 indicating static pressure at the current m. Starting inside the dominant energy bounds, $|P|\le\mu$ requires

$$
v\le C(m)=\min\left\{2s_a^3(\mu_a-P_{a0})/a,\ 2s_b^3(\mu_b+P_{b0})/b\right\}.
$$

The integral $L=\int_{.50}^{.95} dm/C(m)=4.42337$ bounds the retarded duration below. The original quintic needs 8.54966 by numerical maximization. Its six-unit version violates the outer bound even at midpoint, independently checked in Z3. The [planned replacement](limits.csv) advances the cumulative integral at a quintic fraction over 8.73033, peaking at 95% of capacity. [Exploratory reshaping](reshape.py) uses $v=C(m)(L/6)F(x/.2)F((1-x)/.2)/.8$ with $x=u/6$. The two ramps integrate to the required total with peak capacity use 0.921535. At the same duration and endpoint the inner and outer ratios peak at 0.75194 and 0.91689. Phase at unit gap changes from 0.314292 to 0.277403. Doubling the grid changes the reported vector by $1.2\times10^{-12}$. This is only a necessary stress test. No material stability, free motion or actuator dynamics follow.

## Countermodel

[Scalar calculation](limits.py) solves a radial retarded massless convolution with conformal factor $1+\phi$, prescribed charge $\mu_R(t-R)$ on coordinate spheres and no incoming radiation. On the same flat outgoing front label u, the central factor is $1-g\sum_R\mu_R(u-2R)/R$. At D the factor is $1-(g/D)\sum_R\mathrm{mean}_{[u-2R,u]}\mu_R$. The delays come from averaging over the shell's angles. Outgoing power in this normalization is $g(\sum_R[\mu_R(u)-\mu_R(u-2R)]/(2R))^2$. External work equals wave energy plus change in $\sum_i\mu_i-(g/2)\sum_{ij}\mu_i\mu_j/\max(R_i,R_j)$.

One calibration to initial C/D fixes g=0.993809. Late C/D is 0.845238 at q=.45, low by 0.003750. At T=24 wave energy is 0.006647 and the drive supplies 0.008180. This rival changes the exterior and uses externally supplied charges and coordinate rods. Its failure does not exclude a scalar model with matched areal radii, support and closed energy. [Wave histories](waves.csv) · [Scalar comparisons](scalar.csv)
