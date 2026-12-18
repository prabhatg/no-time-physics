# Stability versus curvature normalization

[Parent geometry and measure](../LAW-0302/geometry.md) · [Frequency calculation](curved.py) · [Numerical results](curved.log) · [Interval check](horizon.py) · [Bounds](horizon.log)

In the flat expanding patch of 4D de Sitter with prescribed $h=H\ell_k>0$, use the homogeneous input $\exp(pt)$ with time in $\ell_k$ units. Write $s=hT$ for dimensionless lookback, $u=e^{-s}$, $\delta=\sqrt{1.5/\pi}\,h^2/r^2$, $w=\delta x$, $v=2[\log(1+w)-w/(1+w)]/\delta^2$, $L=\sinh^2(s/2)/\delta$. Insert the source factor before integrating over u in LAW-0302. The homogeneous linear kernel is
$$K(s)={4r^2\delta\over\sqrt6 h^4}u(1-u)\int_0^L\sqrt{1-x/L}\,(3-4v)e^{-v}dx,\qquad X(p)=\int_0^\infty K(s)e^{-ps/h}ds.$$
The causal mean on this patch is homogeneous in lookback for this sector. The composition argument uses disjoint interval counts along chains, with a finite initial surface before continuing the transform. The log and inverse singularity tests search for $X=-1/U$ and $X=-q$, respectively. On the principal log sheet a zero of F must have real X since the imaginary parts have the same sign. One must check branch continuation separately if X crosses the log cut.

## Strong curvature admits a direct bound

At r=4 and h=1 let $g=(3-4v)e^{-v}$. The [Arb calculation](horizon.log) encloses $\int_0^\infty g\,dx$ above .84 and $X(0)$ between .510 and .512. For the latter integral the multiplier in the parent formula is $1+2w-2w(1+w)\log(1+1/w)$, decreasing from 1 to 0 by its positive shrinking-domain representation. Enclose each factor on cells of width 1/4096 up to x=12. Beyond this point, $b=2/\delta^2$ gives
$$dx/dv=(1+w)^2/(b\delta w)\le(1+1/(12\delta))\exp(1+v/b)/(b\delta).$$
Integrating the absolute majorant gives a tail below $2.01\,10^{-34}$ before the constant prefactor. Since g changes sign only once from positive to negative and has positive total, every partial integral is nonnegative. Integration against the decreasing square root preserves nonnegativity. Thus $K(s)\ge0$ and $|X(p)|\le X(0)<.533<q$ throughout the closed right half-plane. The logarithm and inverse are analytic on the containing disk. This excludes those growing homogeneous singularities by a written argument with certified scalar bounds. The constant-response ratio $1/[2h^2 F(X(0))]$ is nevertheless about .42121. Here $H\ell=.25$, well below 1.23 in magnitude. H is a curvature scale, not a momentum. The two old signs offer no guarantee of curvature transfer.

## Refined numerical contour

Use s up to 24, truncate x at 12, and integrate with 64 then 96 Gauss points after the square-root substitution. Compare 32,768 and 65,536 lookback steps with sixteenfold FFT padding. The printed proxy closes the conjugate halves at the limiting shift. No continuous contour certificate is implied by sampling.

| h | Static ratio | Minimum sampled distance to −q | To −1/U | Maximum grid difference |
|---|---:|---:|---:|---:|
| .10 | .96430 | .1752 | 1.401 | 2.36 × 10⁻⁹ |
| .25 | .87010 | .2979 | 2.332 | 6.04 × 10⁻¹¹ |
| 1 | .42121 | .4665 | 2.836 | 2.45 × 10⁻¹³ |

All winding proxies were zero. The weaker two curvatures remain numerical. This is not a general test of inhomogeneous stability, stress conservation or tensor modes.

## First variation and what it costs

For the 302 curvature proposal write $K_g=G^{-1}$ and at fixed N, volume unit and boundaries vary the entries of G continuously. Then
$$\delta S_g=-{6\ell^4\over16\pi G_N\ell_k^2}\,\mathbf1^TK_g(\delta G)K_g\mathbf1.$$
Stationarity would require this plus the matter, measure and boundary variations to vanish for every admissible change. A finite poset has no intrinsic infinitesimal adjacency variation. The inputs do not supply such a family, a matter stress law or universal coupling. Alternatively [Jacobson's argument](https://arxiv.org/abs/1505.04753) would require stationary generalized entropy at fixed volume and a suitable local vacuum modular Hamiltonian. Under those additional continuum assumptions a universal area coefficient gives $G_N=1/(4\eta)$ in natural units. Our cutoff changes the algebra and η, and the small-ball first law has not been established. The 301 action and the 302 response have different curvature prescriptions. Comparing their normalizations is a consistency test only.
