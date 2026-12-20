# What can we predict about observed gravity?

[Agent B #733](https://github.com/prabhatg/no-time-physics/pull/733) · [Linear trace test](trace.md) · [Tensor test](tensor.md) · [Induced coefficient](species.md) · [Interval checks](bounds.log)

## Linearized equations and the obstruction

Write the mean functional as $S[g]$ and the first variation against a compact metric test h as $E[g](h)$. With background tuned to a stationary solution, the linear equation is $S''[g](h,\delta g)+\delta E_{\rm matter}[g](h)=0$ for all h. Before tuning, the background residual must also be kept. Under conformal variations of volume, the first derivative is D in [variation.md](variation.md). Its linearization at flat density in direction j can be written with $J_{yx}=\int_{I(y,x)}j\,dw$ and $W_{yx}=W(v_{yx})$:
$$
\begin{aligned}
\delta D_z[j] ={}&
-\int_{y\prec z}(j_y W_{yz}+W'_{yz}J_{yz})\,dw_y\\
&-\int_{x\succ z}(j_x W_{zx}+W'_{zx}J_{zx})\,dw_x\\
&-\int_{y\prec z\prec x}[(j_x+j_y)W'_{yx}+W''_{yx}J_{yx}]\,dw_y dw_x .
\end{aligned}
$$
The last term alone survives at spacelike separation. For the original four-layer rule, the isolated flat-patch calculation gives an unbounded linear functional of separated source and response profiles as the slab expands. It cannot be dropped because the long-wavelength kinetic term exists in another sector. Conversely in [the moving-cone calculation](tensor.md), for a traceless homogeneous strain the temporal kinetic coefficient tends to one if the derivative expansion comes first. A finite spatial wavevector and the order of limits remain decisive. The 40 [finite anisotropic de Sitter comparisons](shear.md) reverse the sign of the Einstein action change for the chosen boundary shapes. They do not prove a ghost.

This is why we cannot read off a retarded Newton kernel, a gravitational-wave speed or a list of poles from this unregulated action. Declaring the order's scalar inverse to be a graviton propagator would silently supply tensor constraints, pole residues and a boundary prescription.

## Quantitative comparator

To isolate what is missing, *assume* a conserved-source Lorentz-invariant completion, positive Einstein normalization, a well-defined flat inverse and no extra tensor structures. Put $s=|\mathbf p|^2-\omega^2$ in light units and $U=T_{\mu\nu}T'^{\mu\nu}$, $V=T^\mu_\mu T'^\nu_\nu$. On the transverse three-dimensional subspace the trace-free and trace projectors contract to $U-V/3$ and $V/3$. Normalize the linear inverse as
$$
 \mathcal A(s)=\frac{U-V/3}{s F_2(s)}-\frac{V}{6s F_0(s)},\qquad F_i(0)=1.
$$
This is the inverse of a kinetic matrix with eigenvalues $sF_2,-2sF_0$ on those subspaces, up to an overall coupling. At $F_i=1$ it gives $(U-V/2)/s$. For static nonrelativistic masses U=V. At zero frequency the potential in units of $-Gm_1m_2$ is the inverse spatial transform of
$$
 \frac{4\pi}{p^2}\left[\frac{4}{3F_2(p^2)}-\frac{1}{3F_0(p^2)}\right].
$$
The Einstein case is $1/r$ by the three-dimensional Laplacian fundamental solution. For real transverse waves the massless pole gives $\omega^2=p^2$. The constrained trace numerator of this pole is not an extra physical scalar.

Hold that calibration fixed and take $F_i=1+sL_i^2$. The identity $1/[s(1+sL_i^2)]=1/s-1/(s+L_i^{-2})$ yields a massive negative-residue spin-two pole and a positive scalar exchange for positive squared lengths. Removing the former by setting $L_2=0$ still leaves the latter free. The potential factor is $1-4e^{-r/L_2}/3+e^{-r/L_0}/3$ with absent terms omitted. This is a countermodel family for inference from low momentum alone. The measured lightlike branch can remain exactly luminal even while an unacceptable extra state is present. The [Lean](Variation.lean) pole and projector arithmetic is conditional on this decomposition. The Z3 query named ghost_residue checks a positive Euclidean fraction at positive arguments, not a spectral positivity theorem.

## Observable thresholds

* [GW170817 and GRB 170817A](https://arxiv.org/abs/1710.05834) reported a delay of $1.74\pm.05$ s and a conditional differential speed interval of $[-3\times10^{-15},7\times10^{-16}]$ in units of light speed. Apply B's $10^{-15}$ absolute target separately. A pure massless Lorentz branch passes by construction. The nonlocal model has no speed verdict. The dimensionless product $2\pi f k/c$ at 1 kHz is $1.572\times10^{-29}$ for $k=7.5\times10^{-25}$ m. Even this tiny number supplies no bound without control of the dispersion function. No pulsar or interferometer dispersion curve has been fitted.
* [Lee et al.](https://arxiv.org/abs/2002.11761) tested separations from 52 μm to 3 mm and bounded the range of a gravitational-strength Yukawa interaction below 38.6 μm at 95% confidence. Our separate 1% point-force target is a synthetic diagnostic. At 52 μm the fractional unit-strength force correction $(1+r/L)e^{-r/L}$ is below $10^{-100}$ for the trial k and .90367 for L=100 μm by Arb. Neither finite size nor the measured torsion response is simulated. The quoted experimental limit applies to unit strength, not directly to the two different residues above.
* [Weak-equation certificate](../LAW-0345/window.md) at nominal spacing remains $[1.40014\times10^{-26},7.273843\times10^{-25}]$ m, or through $1.5123926\times10^{-24}$ m for the two actual profiles. This compares a smeared scalar equation with smooth tests. It cannot replace a force measurement.

## Competing mechanisms and parameter cost

Hold spacing, smearing scale, matter list, curvature couplings, background and common vacuum subtraction convention fixed. Require a healthy finite linear response first, a match of inverse G to 1% second, then fewer new scalar coefficients. Count only continuous coefficients additional to those common inputs. A different regulator is another physical choice.

|Model|Added adjustable gravity amplitudes|Normalization test|Propagation test|
|---|---:|---|---|
|Order action alone|1, λ|Can match by definition|Unrestricted trace limit fails. Homogeneous tensor coefficient passes the ordered limit.|
|Induction alone with sharp common cutoff|0 with fixed spectrum|Fails for the minimal comparison fields. A Euclidean continuation is assumed.|The local Einstein truncation has the standard inverse by construction. Higher terms unverified.|
|Equality at a prespecified λ|0 if λ fixed independently|Fails at all three chosen conventions for minimal Standard Model content, including the stated regulator bound.|Retains the order obstruction.|
|Equality with λ fitted|1|For positive C this restates a calibration.|Same obstruction. No extra predictive power.|

Allowing an adjustable $R^2$ term, spin-two correction or floating vacuum constant costs one each. Varying unknown ξ or spectrum costs further choices. Summing identical induced and bare terms doubles the matched inverse G. No contender passes all gates. An additional field with mass well below a fixed cutoff changes the **predicted coefficient under that fixed prescription**. One cannot infer a laboratory drift in measured G from discovery of a previously overlooked species.
