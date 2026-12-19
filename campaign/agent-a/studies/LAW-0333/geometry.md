# Which part of geometry can matter see?

[Forecast](medium-plan.md) · [Calculation](medium.py) · [Exact fractions and scores](medium.log) · [Lean](Transfer.lean) · [Fixed normalization](fixed.log)

## One scale, two readings

Use the same massless order as in [the clock experiment](clock.md). A 1+1 diamond with $u=t+x,v=t-x$ in $[-1,1]$ has metric $ds^2=\Omega^2(-dt^2+dx^2)$ and area element $\Omega^2 du\,dv/2$. Compare $\Omega_t=1+3t^2/5$ and $\Omega_x=1+3x^2/5$. Both preserve all causal comparisons. Proper sampling intensity $\rho=\rho_0/\Omega^2$ makes the coordinate sampling identical, including each stratified shell if the construction is extended outside. Use the **unweighted** order state throughout. Changing its measure would be a new assumption.

In flat coordinates the middle clock from −1 to 1 and the central spatial slice each have span 2. For the temporal weight the respective proper spans are 2.4 and 2. For the spatial weight they are 2 and 2.4. Reflection makes both central curves geodesics. The temporal model is a homogeneous conformal expansion away from a bounce. The spatial model is static. Their scalar curvatures at the center have opposite signs, +2.4 and −2.4 with $R=2\Omega^{-2}(\partial_t^2-\partial_x^2)\log\Omega$. Neither has been obtained from a sourced gravity equation. The order alone fixes neither reading with variable intensity. A smooth rank-preserving distortion of each null coordinate, for example $u\mapsto u+0.2(u^3-u)$ on the unit square, also preserves the order and changes the uniform sampling prior.

Consider the shared matter action in this dimension

$$
S=-\int d^2x\sqrt{-g}\left[
\tfrac12 g^{ab}\partial_a\phi\partial_b\phi
+\tfrac12 m^2\phi^2+\sum_i \frac{F^i_{ab}F_i^{ab}}{4g_i^2}+\Lambda
\right].
$$

Here the scalar is neutral. Pure gauge sectors have the coupling outside the field strength. There is no microscopic scalar–gauge vertex. The candidate unification is a common local conversion from count to dimensional coefficients. With $m^2=\alpha\rho$, $g_i^2=\beta_i\rho$, $\Lambda=\lambda\rho$, the coordinate scalar kinetic term is unchanged, the three relevant coefficients are $\Omega^2 m^2,1/(\Omega^2g_i^2),\Omega^2\Lambda$, and **all dependence on Ω cancels**. A local clock phase $m\,ds$ is also invariant. The constants α, β and λ remain independent. This is a degeneracy of the stipulated classical actions and order prescription. Quantum measures, trace anomalies, running, gravity and the dynamics of ρ could break it. In four dimensions the gauge kinetic term has a different conformal weight.

With spatially constant physical parameters instead, the shared weight becomes $w=\Omega^2$. The mean on both diamonds is 153/125. Even a full collection of single integrated heat readings $\exp(-\kappa C_R\mu)$ is identical between them. Here $\mu=\int m^2 dV/2$ is the dimensionless mass insertion, κ is a supplied gauge-to-mass squared ratio, and $C_R$ is a quadratic Casimir. This is an imposed two-dimensional Euclidean heat evolution benchmark, not a derivation of a Lorentzian Wilson loop. At κ=1/4, μ=1 the charge-one, fundamental SU(3) and adjoint weights are .778801, .716531 and .472367. Subregion readings could already distinguish the shapes. Integrated vacuum action equality supplies no conservation law for a time-varying cosmological term.

## Why the massive response separates them

Use two formal tips and the [two-dimensional retarded mass expansion](https://arxiv.org/abs/1701.07212), with $G_0=1/2$ for strict causal precedence. Normalize by this direct transmission. Each intermediate insertion adds $-m^2 dV/2$. With $p_i=w_i/\sum_jw_j$, the exact finite recursion in any linear extension is

$$
y_j=1-\mu\sum_{i\prec j}p_i y_i,\qquad
T=1-\mu\sum_jp_j y_j=\sum_{k\ge0}(-\mu)^k C_k .
$$

$C_0=C_1=1$ and $C_k$ is the probability of a prescribed strict ordering of k independent draws with weights p. Thus $k!C_k$ is the probability they form a chain in any order. Deleting a draw preserves this event, so $(k+1)C_{k+1}\le C_k$. This proves absolute convergence in the continuum and an alternating enclosure from term one for $0<\mu\le2$. The flat continuum has independent null coordinates, $C_k=1/(k!)^2$, giving $J_0(2\sqrt\mu)$. T is a signed field amplitude, not a detection probability.

Write $U=(1+u)/2,V=(1+v)/2$. With normalized weight $p=w/\langle w\rangle$ on the unit square set $F_0=1$ and integrate $pF_{k-1}$ over $[0,U]\times[0,V]$ for $F_k$. Then $C_k=F_k(1,1)$. [Exact rational integration](medium.py) through k=8 and an [independent monomial sum](report.py) at k=2 give

|Weight|C₂|C₃|
|---|---|---|
|Temporal|1099979/3932712|86037099923/2409226563744|
|Spatial|866377/3932712|4187165845/200768880312|

There is a structural reason for the sign. Reflection of V interchanges the two weights and swaps ordered with discordant pairs, so the C₂ values sum to 1/2. On an ordered rectangle, write $z=U+V-1$, increments l,r positive and $h(z)=1+kz^2$. The determinant of the two by two corner values is

$$
klr[2-k\{z(z+l+r)+(z+l)(z+r)\}]>0
$$

for all four arguments in [−1,1] and $0<k<1$. Squaring positive entries preserves that sign. Integrating the determinant for $w=h^2$ compares the two ordering probabilities. Lean checks the rectangle inequality for this entire family. The integral interpretation is analytical.

Let Δ denote temporal minus spatial. The lower cubic truncation for the first and upper quartic for the second yield

$$
\Delta T\ge\mu^2(\Delta C_2-\mu\Delta C_3-\mu^2 C_{4,x})>\mu^2/40,\qquad 0<\mu\le2 .
$$

Here $C_{4,x}=8449345593795985/7720202696111313408$. Lean checks the last strict inequality given the truncation and coefficients. Z3 independently excludes a violation of the polynomial bound. Neither kernel proves the physical Green function ansatz. [Rational brackets](medium.log) from orders seven and eight give $.0459587117<\Delta T(1)<.0459587137$.

## Tests on the same eight interiors per count

|n|Flat T at 1|Temporal|Spatial|Paired difference ± SE|
|---|---:|---:|---:|---:|
|512|.22120|.24420|.19791|.04628 ± .00055|
|1024|.22489|.24684|.20175|.04509 ± .00046|

The flat target is .22389. Both counts pass. At n=1024 all eight differences are positive, with a paired 95% Student half-width .00109. The finite comparison normalizes the two sample means independently, equalizing first order by design. A [post-score check](fixed.py) with the single exact population normalization instead gives .04341 ± .00657 (95%), still positive in all eight. Density tracking erases the difference to within 1e−12 by construction. No independent mass or gauge scale has been measured.

**Strongest rival.** In exactly flat space, multiply each squared coupling, squared mass and vacuum coefficient by the same external field $h=w$. It reproduces the raw integrated weights and the entire retarded curve, including on the finite samples. The signal tests the placement of the insertion weights along causal paths. Assigning it to gravity requires a species or a mechanical standard with an independently established response to h. Spacetime-dependent prescribed parameters exchange stress with their source. A dynamical source and its stress must be included before using either model for backreaction. No acceleration fit, Newton constant or new force follows.
