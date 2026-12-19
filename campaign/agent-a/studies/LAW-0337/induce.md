# Can a calibrated field predict the response of a fluctuating order?

[Protocol](induce-plan.md) · [Host protocol](phase-plan.md) · [Orders](orders.dat) · [Weights](induce.dat) · [Chain scores](induce_chain.dat) · [Report](induce.log) · [Exact challenge](induce_exact.log)

**The ensemble transfer is unresolved.** Reweighting gives almost the whole gauge signal to one order in a chain. The phase calibration is also incomplete. There is a separate exact obstruction. Two gauge actions can agree on every normalized field observation on every fixed order and produce different geometric susceptibilities.

## What counts as the geometric response

The unit square uses the two supplied null ranks. Splitting at their medians gives four equal reference volumes with counts $k,n/2-k,n/2-k,k$ in checkerboard order. Uniform permutations have mean count n/4 per cell. With marked cell corners these are interval volumes, with no need for an event at a corner. The marks require more information than the abstract partial order. The raw log density is regularized with half an event per cell. For volume element $e^{2σ}$ take half the log density and project it on $f(u,v)=\sin(2πu)\sin(2πv)$. Each quadrant integral of f is $±1/π^2$, and its squared norm is 1/4. The amplitude is

$$
x=\frac4{π^2}\log\frac{k+1/2}{n/2-k+1/2}.
$$

For each choice of field partition weight W, multiply the sampled order law by $W e^{h x}$ and renormalize over **all** orders in that chain. The prescribed source h is dimensionless. The target $χ_W=\partial_h\langle x\rangle_{W,h}|_0$ equals the weighted variance. Compare $χ_W-χ_1$ on exactly the same hosts. This is an equilibrium derivative. It assumes an external control of the order weights and a sampler for the resulting ensemble. It provides no local protocol for matter to deform its own past.

## A conditional prediction, including its sign

Use [Codello, Eq. 16](https://arxiv.org/pdf/1004.2171) with positive Euclidean Laplacian. His exponential metric variable equals twice the σ used here. On a flat periodic reference square with only $σ=xf$ retained, remove the zero mode and hold the area fixed by an additive constant. The scalar effective action has the negative sign. The partition weight has the opposite sign because $\log Z=-Γ$.

$$
\log W_L=\frac c{96π}\int\sqrt g RΔ^{-1}R
=\frac c{24π}\int|\nabla(xf)|^2
=\frac{cπ}{12}x^2 .
$$

For a symmetric base the derivative of χ with respect to the coefficient of $x^2$ is $\operatorname{Var}(x^2)$. We did not enforce symmetry on the chains. Transfer the [LAW-0330 cross-stress extrapolation](../LAW-0330/orders.md) $c=.975±.111$ nominal SE without fitting. At the center $c/(96π)=.00323283478…$. At the nominal 1.96 SE endpoints Arb bounds it between .00251146500 and .00395420457, rounded outward. These enclosures condition on rounded inputs. They do not bound boundary or extrapolation error. That c came from a Lorentzian scalar state on other orders. No analytic continuation, local density reconstruction, or equality of regulators has been demonstrated. The reference square and Euclidean gradient are added hypotheses.

For pure continuum Maxwell theory on a closed orientable 2D surface every nonzero scalar Laplacian eigenmode generates two one-form modes, exact and coexact. In covariant gauge the inverse square root vector determinant cancels the ghost determinant mode by mode. We hold total area, topology and harmonic sector fixed and predict zero local shift. This is distinct from adding charged matter or a second real scalar.

## Three finite integrals

* **Retarded.** The local 2D massless layer matrix R in diagonal units has entries −2, 4, −2 on strict past intervals containing 0, 1, 2 intervening events, zero elsewhere off diagonal. It is unit triangular. Thus $\det R=\det(R^T R)=1$ on every order, even with phases for the first determinant and a Hermitian adjoint for the second. A convergent Gaussian made from the square has zero geometric shift. The retarded matrix alone does not define a Euclidean vacuum integral.
* **Massless scalar.** On the undirected cover graph use action $\tfrac12\sum_{ij\in E}(φ_i-φ_j)^2$ counting each edge once. Pin one value to zero per component and integrate each remaining variable with measure $dφ/\sqrt{2π}$. By Gaussian integration and the matrix-tree identity $W_s=T^{-1/2}$, where T is the product of spanning-tree counts. Every sampled cofactor determinant is evaluated as an exact integer. The pin is a zero-mode convention. There is no assertion that the graph approximates the Euclidean Laplacian.
* **Compact U(1).** For b independent cycles from a spanning forest use action $\sum_{j=1}^b(1-\cos F_j)$, where $F_j$ is oriented link angle around the fundamental cycle. Here $b=|E|-n+\#\mathrm{components}$. Given the forest angles each cycle has its own chord. Translating those chord angles to fluxes preserves product Haar measure. Thus $W_g=r^b$, $r=e^{-1}I_0(1)=.4657596…$. This integral is forest independent although individual loop correlations can depend on the forest. It supplies a nonlocal choice of faces and unit Wilson coupling. It is a gauge field without charged sources. The joint model multiplies the two weights and has no direct scalar charge coupling.

The four-vertex diamond gives $W_s=1/2$ and $W_g=r$, a chain gives both one. The code checks a pure gauge, the single-cycle integral by quadrature, and a direct Hermitian-square determinant on both controls.

## Sampled result

Each entry is the mean shift over three independent ladders of 100 saved snapshots per condition. The ± entries are 95% Student half-widths over paired chain differences. Values are diagnostic because self-normalized weights can be severely biased when support collapses. The second β at each size is 40% of the transition forecast. All rows use ε=.5.

|n|β|Liouville shift|Graph scalar shift|Gauge shift|Minimum weighted support, scalar / gauge|
|---:|---:|---:|---:|---:|---:|
|30|0|.000322|.00548 ± .06072|−.00731 ± .05115|3.85 / 1.40|
|30|.053707|.000311|.00360 ± .02627|−.01284 ± .01874|3.71 / 1.04|
|50|0|.000098|−.00211 ± .00885|−.01030 ± .00983|8.09 / 1.02|
|50|.040582|.000116|.00837 ± .02890|−.00941 ± .00187|1.93 / 1.05|
|80|0|.000032|.00328 ± .02404|−.00285 ± .02222|3.34 / 1.03|
|80|.028303|.000030|.00032 ± .01386|−.00784 ± .00400|2.22 / 1.001|

At the last row, the frozen holdout, baseline χ is .0078756. The conditional forecast is +.00002960 ± .00002283, varying from +.00002298 to +.00003623 at the c endpoints. At c=1 it is +.00003036. The measured scalar minus forecast is +.0002883 ± .0138651. Even its half-width is 468 times the target. The largest weights in a chain are .6454 for the scalar and .99970 for the gauge model. Every row fails the minimum 20 support criterion $1/\sum_i p_i^2$. This quantity does not account for autocorrelation. Neither apparent gauge suppression nor scalar agreement is established. The centered-source check differs from the variance by less than $6×10^{-10}$ across these chains. More accurate derivatives cannot repair missing support. Direct sampling with matter included and independent overlap checks are needed.

## Exact obstruction independent of the Monte Carlo

The frozen six-event enumeration finds that permutations 012345 and 012435 have identical k=3 but T=1 and 4 and b=0 and 1 respectively. Even fixing k=2 and b=1, permutations 013245 and 013425 have T=4 and 5. All are connected. In an ancillary sum over all 720 equiprobable permutations the scalar and gauge shifts are +.005514 and +.005188, versus +.008173 and zero. Their joint shift +.008095 nearly matches the scalar forecast. The joint mean x is −.07935 where the reference gives zero.

A [post-score construction](induce_exact.py) makes this ambiguity quantitative at n=80. Give three connected permutations equal prior mass, one for each k=19,20,21. Concatenate increasing integer blocks $[0,k),[40+k,80),[k,40+k)$. The cover graphs are trees and the source takes values $-δ,0,δ$ with $δ=.03957138…$. In the central order alone replace its first five ranks by 02134 or 02314. This inserts a single cycle of length four or five, preserving the entire source distribution. For central weight a and unchanged outer weights,

$$
χ/δ^2=2/(2+a).
$$

The base gives 2/3, the Liouville reference .66675548, the four-cycle scalar .8000, the five-cycle scalar .817256, and the gauge rule .811109 for either cycle. These are selected finite orders, with no claim of typicality or continuum shape.

More strongly, change the gauge log weight by a constant λ per cycle. Every normalized field measurement at fixed order remains unchanged because that factor cancels. Yet the last formula now uses $a=e^λ r$ and spans the open interval (0,1) in normalized susceptibility. Choosing $λ=-\log r$ normalizes each plaquette integral to one and restores the unweighted law on **every** order. This is an extra geometry coupling, invisible to fixed-order flux calibration. If the number of faces were fixed, it would cancel. The distinguishing observation is the relative population of orders with different b after switching the field on, with the bare geometry weights independently controlled. Neither durations nor lengths are inferred by a dimensionless static susceptibility. A fundamental metric producing identical records survives.

## Replay

With [orders.dat](orders.dat) present set `OPENBLAS_NUM_THREADS=1` and run `python -B induce.py >induce.log` then `python -B induce_exact.py >induce_exact.log`. The [main script](induce.py) also writes [induce.dat](induce.dat) with n, β, ε, chain, snapshot, k, x, edges, components, T, log scalar and log gauge weight. [induce_chain.dat](induce_chain.dat) gives n, β, ε, chain, sample count, model, mean x, χ, support, largest weight and absolute centered-difference discrepancy. Llo, Lhi, L1 and L2 vary c to its endpoints, one and twice the central value. The paired residual in the log subtracts L for retarded, scalar and joint models, L2 for doubled scalar, and base otherwise.
