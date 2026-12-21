# Four readings predict the fifth for one attractive range

[Freeze](protocol.md) · [Arb inversion](five.py) · [All cases](five.log) · [Gold spheres and leakage](gold.py) · [Output](gold.log) · [Independent rotating-source design](bench.md)

## From a local interaction to a measured force

In 3+1 with signature −+++, add a canonical field with potential $m^2\phi^2/2$ to Einstein gravity. Write $M^{-2}=8\pi G$, $\hbar=c=1$, $m_i(\phi)=m_i(0)\exp(q_i d\phi/M)$ to first order in the field. The nonrelativistic source obeys $(\nabla^2-\mu^2)\phi=(d/M)\sum q_i\rho_i$ at rest with zero disturbance at infinity, $\mu=mc/\hbar$ in inverse length units. Body acceleration gains $-c^2 q_i\nabla(d\phi/M)$. The same rest-energy function supplies the emitter and receiver, and the scalar carries the missing energy and momentum. Einstein evolution, light cone, action quantum, matter slopes and the screening assumptions are inputs. Exchange in the linear weak-field limit is reciprocal.

For disjoint radial bodies centered at separation r, a point force gets one Yukawa form factor per body. For uniform spheres it is $f(x)=3(x\cosh x-\sinh x)/x^3$ at $x=\mu R$. The shell average of the potential outside a sphere of radius a multiplies the point potential by $\sinh(\mu a)/(\mu a)$. Integrating shells and applying this twice yields the result. Retain attraction as positive.

Measure a matrix of radial forces between copies of assemblies i,j. Correct the known lever and mass factors at each setting. Define $s=r^2/2$, $Y_{ij}=r^2 F_{ij}/(G M_i M_j)$, with $M_i$ reference body masses. A common normalization also works. Allow an unknown Newton coefficient and an additive force zero per pair. For positive scalar exchange write

$$
 Y(s)=A+sB+\int_{(0,\infty)}(1+\mu r)e^{-\mu r}\,d\Sigma(\mu).
$$

One linear pole gives $d\Sigma=2d^2 ww^T\delta_\mu$, $w_i=q_i f(\mu R_i)$. More generally the measure is positive semidefinite for identical reciprocal source and target couplings in a positive spectral representation. This holds for several attractive channels and for appropriate multiparticle continua. A massless term is absorbed into A. The positivity argument concerns a diagonal, trace or fixed quadratic projection. A rectangular array of unrelated sources and receivers or a lone off-diagonal term need not have that property. A signed differential assembly is permissible when the same contrast is implemented at **both** ends. Distance-dependent screening, unmatched gains, nonradial supports and vector repulsion can break the assumptions. 

## Why five distances suffice

Take five ordered center distances, indexed 0 through 4. Put $h_i=s_{i+1}-s_i$. For j=0,1,2 take the change of slope

$$
D_j=(Y_{j+2}-Y_{j+1})/h_{j+1}-(Y_{j+1}-Y_j)/h_j .
$$

Both background terms cancel exactly, without requiring equally spaced settings. Write $k_j(\mu)$ for this operation on one unit kernel. Its derivatives with respect to s are $-\mu^2 e^{-\mu r}$ and $\mu^3 e^{-\mu r}/r$. Each $k_j$ is positive. It integrates the second derivative with a triangular hat of height one over the triple. The numerical checks integrate this hat independently in r.

**Strict curvature.** Define $u=k_1/k_0$, $v=k_2/k_0$. Each decreases strictly from the finite limit obtained by replacing the kernel by $r^3/3$ at zero mass, to zero as mass tends to infinity. For the monotonicity proof the ratio of the later hat to the earlier hat increases over their overlap, with exclusive support on the corresponding side. Multiplication by the common positive density preserves the ordering of the two weighted mean radii. Logarithmic differentiation gives $3/\mu$ minus that mean. Thus $u'<0,v'<0$. The limiting values follow by Taylor expansion at zero and domination by the first point at large mass.

For three distinct positive masses suppose the three columns $(k_0,k_1,k_2)^T$ are dependent. Some nonzero linear combination of their kernels would agree with an affine function of s at all five nodes. Rolle's theorem twice would give three distinct interior zeros of its second derivative. Multiplication by r turns that derivative into a sum of three exponentials with distinct exponents. It has at most two zeros, by division by the first exponential, differentiation and induction. Contradiction. Hence no three points on the continuous curve are collinear. The sign of curvature cannot switch. For large μ, $u\sim C_1e^{-\mu(r_1-r_0)}$, $v\sim C_2e^{-\mu(r_2-r_0)}$ with positive constants. Thus $v/u\to0$ near the origin, impossible for a positive concave curve through zero. Consequently **v is a strictly convex function V of u**.

Let $d_j$ be the trace or fixed nonnegative projection of $D_j$. If $d_0>0$, the measure $k_0\,d\Sigma$ projected and divided by $d_0$ is a probability measure. The two measured ratios are its means of u and v. Therefore

$$
\boxed{d_2/d_0\ \geq\ V(d_1/d_0).}
$$

Equality requires one contributing inverse length in that projection. A trace sees all positive finite-mass weight in the measured channels. For an ideal single response also require $D_0$ to have rank one. Together these conditions force a single visible range and one material direction in this spectral class. Degenerate states with proportional couplings, invisible sectors, and the massless background remain undecidable. This result is about spectral support. [One field can produce several components](cut.md).

Solve $u(\hat\mu)=d_1/d_0$ from the **first four** readings. For a single range the last matrix prediction is

$$
\widehat Y_4=Y_3+h_3[(Y_3-Y_2)/h_2+V(d_1/d_0)D_0].
$$

For a positive mixture the trace of the actual fifth reading is at least the predicted trace. A different range can increase it, while a negative gap rules out the whole positive class under its nuisance assumptions. With a nonzero pivot also predict $D_{0,23}=D_{0,12}D_{0,13}/D_{0,11}$ (material indices start at one). At zero signal report no identification. Four scalar distances generically cannot check the range, since two background coefficients, one strength and one inverse length can fit an interior ratio.

### Stability and leakage

Use the strict decrease of both ratios with inverse length to bracket the inverse by bisection. At input intervals which touch an unresolved denominator, physical endpoint or the numerical cap 64 per mm, keep a weak or wide result. We bound all permitted d ratios by interval arithmetic. Shared points generate correlated differences, so treating intervals separately makes this conservative. Overlap is inconclusive.

At any fixed reference $u_*$, the tangent gap $g=v-V(u_*)-V'(u_*)(u-u_*)$ is nonnegative. If $g$ exceeds γ outside a chosen band, the share there is at most the mean gap divided by γ. This argument uses **response weight** in $d_0$, never bare abundance. For the nominal gaps and reference .7/mm the two edge gaps at .35 and 1.4/mm are .0340384 and .0601100. The bound follows everywhere outside by strict convexity. [Exploratory test](gold.log) gives at most 0.0442% outside the band for the pure .01 injection with independent absolute Y errors $10^{-9}$. This illustrates what a null discrepancy could establish. Uncertainty in r requires a separate propagation.

## Frozen outcomes

The first curve is exact in the model. All numbers below use the synthetic unit normalization, not an observation.

|Input at nominal gaps|Fitted μ in mm⁻¹|Actual minus predicted Y at 5.8 mm|At Y error 10⁻⁶|
|---|---:|---:|---|
|One .7 mode|.700000|0 within interval|Inconclusive|
|Equal .35 and 1.4 shares|.768247|+5.11475 × 10⁻⁵|High|
|90/10 shares|.423233|+1.84152 × 10⁻⁵|Inconclusive|
|110/−10|.280807|−2.25087 × 10⁻⁵|Inconclusive|
|.69 and .71 equal|.699960|+2.31458 × 10⁻⁸|Inconclusive|
|One pole plus 1/r⁴ force background|.703209|+5.61251 × 10⁻⁷|Inconclusive|
|No pole|Unidentified|Unidentified|Weak|

At $10^{-9}$ errors every nonzero departure shown is separated. At .01 none is. The extra inverse-fourth force is a genuine false attribution risk. In the degenerate-mass control the predicted cross entry is 0 and the true one −7 in normalized units. All synthetic cases use supplied gaps. A common rescaling by three leaves the shape ratios unchanged and divides fitted μ by three. The irregular-grid and raw interval results are retained in [five.log](five.log).

## A laboratory implementation and its limits

[Westphal et al.](https://arxiv.org/pdf/2009.09546) measured millimeter-scale gravity with 92.1 and 90.7 mg source and test masses. Their fitted coupling was $(6.04\pm.06)\times10^{-11}$ SI statistically, with the offset from conventional G covered by systematics. They used continuous modulation and a fit. That reported error does not give independent uncertainties for five force bins. [Lee et al.](https://arxiv.org/abs/2002.11761) used patterned torsional apparatus with much smaller gaps. It would require its own geometry kernel.

A prospective measurement would interleave center distances 2.6, 3.4, 4.2, 5.0 and 5.8 mm in randomized blocks, reserving the last bin from the model fit. Record encoder, independent distance metrology, force, torque calibration, temperature, electrode bias and vibration synchronously. Measure torque changes with the identical drive on a dummy, reverse the source direction, vary bias to bound electrostatic effects and repeat on matched spherical pairs. Calibrate the whole mechanical response, including counterweights and supports. A synchronous drive force can remain after an offset is removed. Repeat the scan with a changed modulation frequency and an independently measured radial profile. Estimate the joint block covariance before unblinding, and propagate common distance errors. A single fixed power law contaminant can be fit with another nuisance basis at the cost of extra points. A free function of gap defeats the test.

[Gold calculation](gold.log) uses uniform Au-197, nominal radii 1.07 mm for each sphere, and the [0374 charge convention](../LAW-0374/force.md), $q=.28898$. For $\mu=.7$ per mm, $d=10^{-6}$, the extra force falls from $7.04\times10^{-27}$ to $2.70\times10^{-28}$ N. At the first point a differential gap error about $1.11\times10^{-16}$ m in the Newton term alone equals the proposed signal. Independent normalized errors $10^{-15}$ still leave the range poorly determined. At $10^{-18}$ the exploratory tail bound falls to 2.37%. The long-range MICROSCOPE ceiling does not apply directly at millimeter range. This is a chosen coupling for comparison. No new short-range limit is inferred.

**Practical decision.** A known actuator can validate the subtraction and withheld analysis, but calibration electronics cannot discover the force. Do not build the gold or rotating-source proposal to discover this benchmark at the calculated sensitivity. For the long-range alternative, a two-composition Earth and solar test has the greater prospective power described in [power.md](power.md).
