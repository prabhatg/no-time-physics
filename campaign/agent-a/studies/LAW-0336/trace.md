# Direct spacelike conformal response of the 4D layer sum

[Protocol](trace-plan.md) · [Quadrature](trace.py) · [Raw and subtracted coefficients](trace.log) · [Small-q calculation](trace_limit.py) · [Analytic checks](trace_limit.log)

## Observable

Take $g=e^{2ε\cos(qz+φ)}η$ in the unit time slab, signature (−+++). Average over phase φ, equivalently over the spatial coordinate volume for nonzero q. Hold the proper Poisson intensity ρ fixed. Let $A_2$ denote the ε² coefficient of the mean dimensionless BD action times $ℓ_p^2$ per unit spatial coordinate volume, with [the parent normalization](../LAW-0335/geometric.md). No boundary counterterm is added. At q=0 average over the same phases to take the long-wavelength limit. Subtract this uniform-scale response. Along this path the phase average of the second metric perturbation is independent of q, so its contraction with a homogeneous first variation cancels in this subtraction. The subtraction does not remove general boundary effects.

The bulk Einstein–Hilbert comparison uses $\sqrt{-g}R/2=-3Ω\Box Ω$ with Ω the conformal factor. Spatial integration by parts gives $3\langle(\partial_zΩ)^2\rangle$, hence $A_2(q)-A_2(0)=3q^2/2$. The time boundaries have zero extrinsic curvature in this static metric. The positive sign here refers to the Lorentzian action along this path and is not a scalar particle residue.

## Phase and diamond integrals

For a pair separated by time T and spatial radius r<T, write $μ=r_z/r$, $τ^2=T^2-r^2$, $y=ρπ τ^4/24$. The BD pair function is $F(y)=e^{-y}(1-9y+8y^2-4y^3/3)$. Put $C=\cos(qrμ/2)$ and let f be the mean of $\cos(q\,δz)$ over the unperturbed causal diamond relative to the midpoint. Causal cones are unchanged. If θ is the phase there, the endpoint weights multiply to $\exp(8ε C\cos θ)$, while the volume argument of F changes to $y[1+4ε f\cos θ+O(ε^2)]$, with phase-mean second coefficient $4y$. The full quadratic coefficient of the weighted pair is therefore

$$
Q=16C^2F+(4+16Cf)yF'+4f^2y^2F''.
$$

The single-event weight contributes 4. With integration per coordinate spatial volume the result is

$$
A_2=\frac4{\sqrt{6ρ}}\left[4ρ-4πρ^2\int_0^1 (1-T)dT\int_0^T r^2dr\int_0^1 Q\,dμ\right].
$$

At q=0 one can integrate by parts in T at fixed r/T. In the temporal integral $T^3(1-T)Q$ becomes $T^3(4-9T/4)F$ plus the endpoint term $F|_{T=1}/4$ outside that integral. This checks the homogeneous subtraction independently.

Boosting to the rest diamond gives half-phases $a=qrμ/2$, $b=q\sqrt{τ^2+r^2μ^2}/2$ for its time and spatial axes. The cross sections are balls with normalized form factor $3j_1(s)/s$. Hence

$$
f=4\int_0^1(1-v)^3\cos(av)\frac{3j_1(b(1-v))}{b(1-v)}dv
=24\sum_{n=0}^∞\frac{(-1)^n}{(2n+4)!}\sum_{k=0}^n(k+1)b^{2k}a^{2(n-k)} .
$$

Both half-phases are bounded in magnitude by 4. Truncating after n=20 leaves an absolute series tail below $2.16\times10^{-29}$ before roundoff, by replacing both squares by 16 and bounding successive term ratios by .01. A direct ball quadrature checks 24 parameter pairs to 1e−10.

## Results

The entries are $[A_2(q)-A_2(0)]/(3q^2/2)$.

|ρ|q=1|q=2|q=4|q=8|
|---:|---:|---:|---:|---:|
|1|.07508|.07035|.05459|.02298|
|16|1.40887|1.27571|.85139|.15275|
|256|1.09945|.82265|.03184|−.76090|
|4096|.97743|.79941|.24474|−.80752|
|65536|.98346|.90824|.65625|.02185|

At the largest density all four coefficients are positive. **Only q=1 meets the 5% local comparison.** The 96×96×10 to 192×192×16 Gauss–Legendre refinement failed the 1e−6 target with a maximum change .05973. Refining to 320×320×20 reduced that change to 8.18e−8. The homogeneous check agreed within 1e−6 absolute on the final grid. This is numerical evidence, not an interval error certificate.

## Long-wave coefficient derived after the finite-q scores

Taking q to zero first gives an independent reference. In the diamond, the spatial variance in the wave direction is $τ^2/30+r^2μ^2/20$ from boosting the rest-frame spatial and temporal variances $τ^2/30,τ^2/60$. Expanding the phase averages, the coefficient of q² in $-Q$ is

$$
\frac43 r^2 F+\frac4{15}(T^2+2r^2)yF'+\frac1{15}(2T^2-r^2)y^2F'' .
$$

Change variables to $v=T^2-r^2$. For each of these three polynomial prefactors integrate against $(1-T)\sqrt{T^2-v}/2$ from $T=\sqrt v$ to 1. The coefficients of $v^2\log v$ are $(-1/8,-1/24,1/96)$, and those of $v^3$ are $(1/48,1/240,-1/320)$. The [symbolic calculation](trace_limit.py) uses the elementary recurrence for $I_n=\int T^n/\sqrt{T^2-v}\,dT$ over these endpoints, $nI_n=\sqrt{1-v}+(n-1)vI_{n-2}$.

The three Mellin transforms are $M(p)$ times $1,-p,p(p+1)$ respectively, with $M(p)=-Γ(p)(p-1)(2p-3)(2p-1)/3$. These roots cancel the ordinary powers $1,v,v^2$ under the substitution $y=ρπ v^2/24$. The surviving log term uses $M'(3/2)$ and the cubic uses $M(2)$. Absolute integrability of the fourth moment bounds the higher terms, as in [the homogeneous shear limit](../LAW-0335/geometric-limit.md). The result is

$$
\lim_{q\to0}\frac{A_2(q)-A_2(0)}{q^2}
=\frac32+\frac{144}{5\sqrt6\,π\sqrtρ}+O(ρ^{-1}).
$$

At ρ=65536 the direct coefficient is 1.51480849, compared with 1.51461932 through the first correction. The asymptotic claim does not assume uniformity in q.

**Scope.** This is the ensemble mean along a conformal path at static spacelike wave number, with a finite time window. The conformal variation has a longitudinal component. There is no proof here of stationary Ward identities with boundaries or of the equivalence between inverse mean and mean inverse. A sign change in a windowed coefficient alone cannot identify a pole or a ghost. Replay with Python, NumPy, SciPy and SymPy.

~~~bash
python -B trace.py >trace.log
python -B trace_limit.py >trace_limit.log
~~~
