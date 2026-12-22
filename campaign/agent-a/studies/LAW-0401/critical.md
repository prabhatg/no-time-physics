# Independent challenge · a critical trajectory is not a boundary value

This review used [Eichhorn and Held, equations 1–6](https://arxiv.org/pdf/1803.04027) and the proposed calibration, without the main numerical code or the held-out mass likelihood. [Code](critical.py) · [Output](critical.log). The couplings here are dimensionless replicas of the paper's rounded example. No pole inference is made.

## Linearization and the leading bend

Write h=1/(16π²), X=gY², T=yt², B=yb², D=T−B. Adopt the printed sharp crossover at 10¹⁹ GeV, fg=.0097, fy=.0001188 and g₂=.64779, g₃=1.1666 at 173 GeV. The UV conditions require X=fg/(h·41/6), D=X/3 and B=(fy/h−X/12)/6. Both quarks interact only for fy>fg/82 on this branch. The margin 5.07×10⁻⁷ is smaller than the change in fg/82 from **half** the last printed digit in fg, so infer no error budget from the printed precision. At equality the weak eigenvalue vanishes and linear classification alone fails.

In the chart of original unsquared couplings, critical exponents are the negatives of beta-derivative eigenvalues. Two +.0097 directions correspond to the non-Abelian couplings. Hypercharge has −.0194. The Yukawa block in T,B coordinates is J=h[[9T,3T],[3B,9B]], similar to the unsquared block at positive T,B. Its determinant 72h²TB and trace 9h(T+B) are positive. It yields exponents −.00425938213 and −6.76409334×10⁻⁷. This counts five matter coordinates with externally specified gravity. It cannot count the gravitational sector. The small exponent also makes naive finite-time approach to the IR a poor way to erase an incorrectly initialized bottom Yukawa.

For either non-Abelian direction g with coefficient c=9/4 or 8, the first motion of (T,B) along the critical surface is u g². Invariance gives (2fg I + J)u=2hc(T,B). Hence

$$
u_T-u_B=4 f_g h c D / \det(2f_g I + J)>0 .
$$

Both directions leave D stationary to first order in g at zero and move D quadratically. Squaring the asymptotically free couplings before computing exponents is singular at zero. A measured non-Abelian trajectory is necessary to transfer the prediction.

I integrated the analytic one-loop gauge paths and the logarithmic Yukawa equations from ln(k/10¹⁹ GeV) up to 1,700 **towards** the IR. Here the logarithm means k divided by 10¹⁹ GeV. Start at the exact limiting Yukawas and vary the starting logarithm. The results agree at nine significant figures from 1,450 to 1,700. This is a convergence check, without a rigorous nonlinear integration enclosure.

|Initial condition|yt at crossover|yb at crossover|3D/X at crossover|yt at 173 GeV|yb at 173 GeV|
|---|---:|---:|---:|---:|---:|
|Critical surface|.434499|.006252|2.52610|.965457|.017731|
|Impose limiting values at crossover|.273374|.003654|1|.751841|.011128|

The first row reproduces the paper's Figure 1 precision. Their transplanckian discussion explicitly includes the drift. Setting g₂=g₃=0 exactly and starting finite-scale running from that point would leave both identically zero.

## A branch challenge with identical gravity

Use a common low-scale reference solution approaching the interacting UV point. Take the same gauge and gravity trajectories and same bottom reading, but multiply the initial top by r in (0,1). For the ratios R of new to reference Yukawas the one-loop equations give

$$
\frac{d \ln R_i}{d \ln k}=\frac h2 [9 y_{i,0}^2(R_i^2-1)+3 y_{j,0}^2(R_j^2-1)] .
$$

Both ratios decrease immediately and stay positive for all finite log scales. Eventually the reference top square is bounded away from zero, so each log derivative stays bounded above by a negative constant and both ratios tend to zero. The same gauge calibration permits every smaller top along the quark-Gaussian branch. For r>1 both ratios increase. Once the reference top is bounded below, d ln R_t/d ln k ≥ C(R_t²−1) for C>0. Integrating to infinite R_t takes finite log scale, unless another divergence arrives first. Thus this gives an upper boundary in the printed one-loop system. It is conditional on fixed matching of couplings at a common scale. A mass-dependent change of thresholds could spoil the comparison. The upper-bound mechanism is prior art in [Eichhorn and Held, Figure 2](https://doi.org/10.1016/j.physletb.2017.12.040). Selecting the fully interacting branch remains a structural input.

## A stronger challenge within the same fixed-point data

Add −h δᵢ g₃² yᵢ only above crossover. Treat this as an adversarial gravity-dependent coefficient of a mixed gauge-Yukawa term. It is a changed beta function, with no assertion that gravity generates it at the indicated size. It vanishes with its first derivatives at the same UV point. Neither the UV relation nor any of the five linearized exponents changes. The gauge path is identical. The extra terms break up/down universality away from the fixed point. Two coefficients consume one more constraint upon demanding the **same** bottom also at fixed fg and fy. Vary the other and re-solve that constraint for every trajectory.

|δt|δb matching yb(173)|yt(173)|Fractional shift|
|---:|---:|---:|---:|
|−1|−.221347|.948423|−1.764%|
|0|0|.965457|0|
|+1|+.227713|.981803|+1.693%|

Values ±.01 give shifts near ±.0173%. The size is a choice of rival, without evidence that a regulator would produce it. Continuing just the printed equations to 4.2 GeV and fixing the baseline yb there instead changes the ±1 shifts by less than .00001 percentage point. That check deliberately leaves out decoupling. A physical mass forecast needs its own threshold matching. Alternative curves must pay for both added coefficients in a joint fit if the original fy is itself still free.

A separate identity in the Z3 checks takes T′=T(1+u), B′=B on an interval with 1+u positive. For s=d ln(1+u)/d ln k, the additional dressings in the two log-Yukawa beta functions are subtractions (9hTu−s)/2 and 3hTu/2. Substitution proves the exact change of trajectory. Take u of order g₃² with s also of that order in the UV. This identity is a local construction. Preserving B below a sharp switch requires a new fit, as in the table above. Arbitrary engineered functions earn no evidence. The Z3 results verify algebraic inequalities and substitutions, leaving ODE comparison, physical admissibility and numerical propagation separate.
