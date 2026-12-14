# Does local energy exchange suffice in an expanding universe?

The static shell argument supplies no Friedmann equation. Here we test how far its emphasis on local energy accounting transfers once expansion and anisotropic stress matter. These are two separate approximations with specified gravity and kinetic laws. No conversion from a shell time to a cosmic decay rate is fitted.

## Positive population transfer

[Positive integration](positive.py) reuses the equilibrium plasma equation of state, expansion rate and opacity of LAW-0105. Source X, bath, free radiation and 241 packet bins exchange energy. The packet population at grid point j loses energy at $\Gamma[b+10/(1+\exp(2j/24)/a^2)]$. Return b feeds X and absorption feeds the bath. A forward Euler substep limits the largest loss fraction to 0.96. Convex SSPRK3 combinations preserve positivity subject to the tested stage bounds. Expansion work and entropy production have separate integrated checks. Two step limits .008 and .004 use the inherited log cooling coordinate.

| Branch | Comoving entropy ratio | Extra radiation in species units |
|---|---:|---:|
| Delay | 2.117955 | 0 |
| Base | 2.179523 | .047226 |
| Dissolve support | 7.164063 | .067976 |
| Half visible | 1.563004 | 3.243725 |

All minima are zero with no negative populations. At the finer step maximum changes from the earlier [input cases](cases.csv) are below $2.81\times10^{-7}$ in entropy ratio and $2.56\times10^{-7}$ in extra radiation. The earlier over-dilution persists. No new nuclear rates, particle production fit or abundance observation enter the [comparison](positive.csv).

## During decay, equal total energy leaves the quadrupole free

In [hierarchy.py](hierarchy.py) use a conformal bath B, pressureless X, free invisible radiation and emitted channels with fixed label y. This label tracks energy at emission and is not the instantaneous momentum used above. In units $8\pi G/3=1$ and $H_{B,1}=1$, rescale densities by $a^4$, set $r^2=X+B+\sum P_i$, $D=a^2\Gamma/r$, $W=ka/r$ and differentiate with respect to $\ln a$. With emission shares $e_i$, absorption $\alpha_i$ and return $b_i$ in units of Γ,

$$
X'=X+D(\sum b_iP_i-X),\quad B'=D\sum\alpha_iP_i,\quad
P_i'=D(e_i X-(\alpha_i+b_i)P_i).
$$

The sum has derivative X, the pressureless work term. For scalar perturbations in longitudinal gauge let $\Phi$ be spatial curvature potential and $\Psi$ the lapse perturbation. Include local proper-time corrections by replacing X and P in the energy transfer terms with $\delta X+X\Psi$ and $F_{0i}+P_i\Psi$. Momentum transfers use $j_X,F_{1i}$. The transfer terms cancel in the sums. For the angular hierarchy, following the [Einstein–Boltzmann framework](https://arxiv.org/abs/astro-ph/9506072), use

$$
\Phi-\Psi=\frac{3\sum_i F_{2i}}{(ka)^2},\qquad
\Phi'=\frac{3(j_X+j_B+\sum F_{1i})}{2kar}-\Psi,
$$

$$
F_{\ell i}'=W\frac{\ell F_{\ell-1,i}-(\ell+1)F_{\ell+1,i}}{2\ell+1}
-D(\alpha_i+b_i) F_{\ell i}\quad (2\le\ell<\ell_{\max}).
$$

The monopole and dipole include metric driving. The last moment uses a free-streaming closure with conformal age initialized to $1/r$. The passive tracer obeys $\delta_c'=3\Phi'-Wv_c$ and $v_c'=W\Psi-v_c$. The model assumes pressureless reabsorption, no resolved source recoil dispersion and an ideal fluid bath. Initial potential is unity for transfer normalization. Physical perturbations require a small overall amplitude.

The refined system has 10 bulk variables and 25 channels with one density and 73 moments each, 1860 components per mode. Compare 12 versus 24 quadrature nodes and multipole cutoff 48 versus 72 jointly. For the all-fluid no-source control, the potential agrees within $5.56\times10^{-6}$ with $3(\sin z-z\cos z)/z^3$, $z=ka/\sqrt3$, including finite-start error. Over 24 main cases the normalized energy constraint residual peaks at $3.07\times10^{-11}$ and tracer refinement changes stay below $4.1\times10^{-12}$. These internal tests cannot assess common modeling errors.

With half visible and one unit of X, k=.2, the final cold transfer at a=180 is −33.6551 versus −32.4086 with angular moments above the dipole suppressed. At k=.01, five units of X give peak slip .13518 versus .07071 with one unit. Equal background energy histories leave observable differences in metric perturbations when the angular transport law changes. A theory of energy weights alone cannot predict those differences. No precision cosmological constraints are inferred.

[Design](bath.md) · [Modes](modes.csv) · [Comparison](gravity.csv)
