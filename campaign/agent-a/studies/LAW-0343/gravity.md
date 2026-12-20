# Null flux, shear and the cost of calibrating one wave amplitude

[Forecast](gravity-plan.md) · [Probability sums](gravity.py) · [Output](gravity.log)

Equal ray flux fixes the square of the geometric amplitude in a transparent beam. A coherent scalar response requires the square root, with an independent sign or phase convention. The angular integral needs a further Jacobian. A null screen can estimate the required factor without evaluating curvature, at the price of a calibrated screen, a stationary ray ensemble and a random packet budget.

## Which power of the ray density?

Use the [previous Rosen waves](../LAW-0342/gravity.md), with metric $-2\,du\,dv+d{\bf x}^{T}h(u)d{\bf x}$, source slice a, observer slice b, $U=b-a>0$ and $H=\int_a^b h^{-1}du$. Let $S=v_b-v_a-\tfrac12({\bf x}_b-{\bf x}_a)^TH^{-1}({\bf x}_b-{\bf x}_a)$, so the world function is $\sigma=-US$. Before caustics, the endpoint separation in physical screen coordinates at a is
$$
{\bf X}=h(a)^{1/2}Hh(b)^{1/2}{\bf w}=B{\bf w},
$$
where w is the backward transverse slope in an orthonormal frame at b per affine U. This follows by conserving transverse momentum on each ray. These are slopes at fixed longitudinal normalization, with measure $d^2w$, not uniform solid angles. For the reverse launch B is transposed. Write $D^2=\det B$.

Uniform slope density sends equal packets to screen areas with density proportional to $1/D^2$. The positive amplitude ratio to flat propagation from flux conservation is $U/D$. Independently, the mixed transverse derivative of $\sigma$ contributes $U H^{-1}$ to the Van Vleck matrix. The two longitudinal off-diagonal entries have unit magnitude, and expansion along the v row and column removes all remaining transverse-longitudinal terms. Dividing the determinant magnitude by the endpoint volume factors gives $\Delta=U^2/D^2$. Thus the direct field kernel is $\sqrt\Delta\,\delta(\sigma)/(4\pi)=\delta(S)/(4\pi D)$ in the retarded patch. This also solves the scalar massless wave equation here, by the direct substitution in the previous study.

Integrate against the physical source volume. The v integral evaluates the source on the ray, and $d^2X=D^2 d^2w$. The resulting operator is
$$
(G_0 f)(b)=\int \frac{D(a,b)}{4\pi}\,da\int d^2w\,f(a,{\bf w}\text{ ray}).
$$
Thus a sampler using the flat angular weights **multiplies by $D/U$**, although the point impulse gains $U/D$. For angular power $\gamma$ of $D/U$, the relative field is $(D/U)^{\gamma-1}$. At zero curvature all powers agree. For a fixed mass feedback each successive hop needs its own Jacobian. Exact direct kernels then compose to the [massive convolution](../LAW-0342/gravity.md), with no extra direct delta from higher hops. Independent unbiased calibrations conditional on the geometry preserve each finite product in mean. Reusing a common random multiplier generally biases the product. This calculation has no claim about the variance of an unrestricted sequence of hops, curvature tails outside these waves or caustic phases.

## Reading the area from packets

Launch independent calibration packets uniformly over the unit slope square. Count arrivals on a centered physical square of side $1/16$ at $U=1$. In all our cases its inverse image lies inside the launch square. With perfect transmission the hit probability $p=p_0(U/D)^2$, $p_0=1/256$. The desired angular weight is $\sqrt{p_0/p}$. No statistic of at most a fixed N independent hit bits with parameter-independent apparatus randomness can be unbiased for this weight throughout an open p interval. Its mean is a polynomial in p of degree at most N.

Instead stop at r successes, storing the failure count n. With rising factorials use
$$
C=\sqrt{p_0}\frac{(r+1/2)_n}{(r)_n},\qquad
P_r(n)=p^r(1-p)^n\frac{(r)_n}{n!}.
$$
The binomial series gives $\mathbb E C=\sqrt{p_0/p}$ exactly. The expected packet cost is $r/p$. There is no deterministic finite bound on the number of attempts. The relative variance satisfies
$$
\frac{1-p}{4r}\ \le\ \frac{\operatorname{Var}C}{(\mathbb EC)^2}\ \le\ \frac{1}{4r-1}.
$$
For the lower bound, differentiate the mean and apply Cauchy–Schwarz to its covariance with the score $r/p-n/(1-p)$ of variance $r/[p^2(1-p)]$. The series and its derivative converge locally uniformly. For the upper bound write $g(z)=\Gamma(z+1/2)^2/\Gamma(z)^2$. Cauchy–Schwarz in the gamma integral gives $g(z)\le z$. For integer r, $g(r)/(r-1/4)$ decreases to 1 by the gamma recurrence and Stirling asymptotics. Hence $C^2/p_0\le (r+n)/(r-1/4)$. Taking expectations proves the result. For the numerical variance sums, the relative squared-error contribution from omitted terms is bounded by the sum of the omitted masses of $P_r$ and $rP_{r+1}/(r-1/4)$. These are floating-point tail estimates. The variance inequalities hold analytically.

## Scores and counterexamples

Take the same constant transverse focusing strengths K as before. The screen map B is diagonal with $B_{ii}=\sin(\sqrt{K_i}U)/\sqrt{K_i}$, continued through zero and to imaginary arguments. Vacuum waves have $K_1+K_2=0$. The point column subtracts the flat unit impulse, preserving the sign. The wrong-power columns are angular amplitude ratios to target. The calibrated mean ratio is exactly one in every row.

|K₁,K₂|Point change|Power 0|Power 2|SD for 4096 hits|Expected packets|
|---|---:|---:|---:|---:|---:|
|0,0|0|1|1|.780%|1,048,576|
|1,1|+.1884|1.1884|.8415|.779%|742,469|
|−1,−1|−.1491|.8509|1.1752|.780%|1,448,186|
|1,−1|+.0056|1.0056|.9944|.780%|1,036,934|
|4,−4|+.1013|1.1013|.9080|.779%|864,523|
|7,−7|+.4486|1.4486|.6903|.778%|499,705|

For the .001 relative SD target, 250001 hits suffice for this protocol, costing 30.5–88.4 million packets in expectation across the table. This only covers calibration noise. Stopping at one hit but imposing a 256-packet cap and returning zero on silence gives .429 of the correct flat weight, with .367 silence probability. Even perfect count statistics leave a loss ambiguity. Efficiency .81 is indistinguishable from a factor $1/.9$ increase in D by hit bits alone.

The geometries $(7,-7)$ and $(-7,7)$ have the same area and identical hit-bit laws. Averaging the signed source $\cos(8X_1)$ on the launch square gives the response, after removing the common slice factor $da/(4\pi)$,
$$
D\,\frac{\sin(4B_{11})}{4B_{11}}.
$$
It is **+.632323 versus −.060105**. Distinguishing them requires directional information or a directional probe. Actual ray tracing carries this information if the geometry is already present. The area count alone cannot generate it.

This protocol assumes parallel or repeatable pilots, a registered aperture and slopes, and known efficiency. Backward integration is a calculation. Real calibration requires earlier exchanges on a stable path or additional preparation, with reciprocal geometry for a reversed launch. The observer reads hits and failed attempts. Neither a strict causal order nor unmarked volume samples supply these rays. Durations and lengths use background normalization and screen preparation. The probes have been treated as test fields with negligible backreaction. No source dynamics, material universality, Newton constant or cosmological term follows, and a fundamental metric producing the same records survives.

Run `python -B gravity.py > gravity.log` in the study directory.
