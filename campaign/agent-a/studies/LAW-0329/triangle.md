# An observational ambiguity and a way to break it

[Forecast](tensor-plan.md) · [Angular and spacetime calculations](tensor.py) · [Results](tensor.log) · [Lean](Triangle.lean) · [Detector check](probes.log)

## Which fluctuations are fixed by conservation?

Use a real free scalar with mass μ in the 3+1 Minkowski vacuum, signature −+++, ℏ and light speed one. Vary a Lagrangian containing $-\xi R\phi^2/2$. At flat metric the field frequencies are independent of ξ. In addition to the canonical tensor the variation gives

$$\delta T_{\mu\nu}=\xi(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu):\phi^2:.$$

It is conserved identically. This is established [stress improvement](https://www.sciencedirect.com/science/article/pii/0003491670903945). See also [Martín and Verdaguer](https://arxiv.org/abs/gr-qc/0001098) for Minkowski noise kernels. Our question is which instruments could identify ξ. Use leading sourced curvature, fixed gravitational response and fixed linear instruments. Curved-state changes, graviton loops, changes in gravitational susceptibility, contact counterterms and detector backreaction are outside the comparison.

For pair momenta $p=Q/2+d$, $k=Q/2-d$ put $M^2=-Q^2>4\mu^2$, $D=d^2=M^2/4-\mu^2$ and $P_{\mu\nu}=\eta_{\mu\nu}+Q_\mu Q_\nu/M^2$. After removing the common mode normalization the symmetric pair coefficient is

$$B_{\mu\nu}=d_\mu d_\nu+M^2(\xi-1/4)P_{\mu\nu}
=\left(d_\mu d_\nu-DP_{\mu\nu}/3\right)+M^2(\xi-\xi_*)P_{\mu\nu},\quad
\xi_*=\tfrac16+\mu^2/(3M^2).$$

The scalar and traceless terms are transverse. Average over the pair direction in its rest frame. The traceless term has zero mean. Its second moment is

$$D^2[(P_{\mu\rho}P_{\nu\sigma}+P_{\mu\sigma}P_{\nu\rho})/15-2P_{\mu\nu}P_{\rho\sigma}/45].$$

The remaining noise is the rank-one positive term $M^4(\xi-\xi_*)^2P\otimes P$. These expressions omit a common positive phase-space weight, identical for all ξ. Arbitrary fixed linear readouts preserve this positive ordering after projection. Pure traceless projections lose the scalar channel. Angular quadrature checks all 256 tensor products before projection at μ=0,1, M=3,6 and boosts 0,.65. The maximum allowed absolute error was 10⁻⁹. This is an analytic free-field result checked numerically, with the finite projection argument in Lean.

**Massless consequence.** In the unbounded Lorentz-invariant vacuum every such two-point reading has a common minimum at 1/6 and a reflection ambiguity ξ ↔ 1/3−ξ. Angular isotropy at each Q matters. A cavity, thermal frame or partial-wave selection can lift this degeneracy. The cavity's wall degeneracy below is a different result.

**Massive consequence.** Two distinct thresholds determine ξ from calibrated scalar powers if the scalar component is isolated and divided by the known response. [Z3](smt/gain_alias.model) found a counterexample with unknown gain. For μ=1, M=3,6 the thresholds are 11/54 and 19/108. The pair (ξ, amplitude gain)=(0,1) and (209/1107,41/3) coincide in both powers. At M=9 they differ. The first SMT attempt used the wrong ordering of the thresholds and returned UNSAT. Reversing the intervening signs gives this SAT witness. [Exact substitution](probes.py) verifies it. The Lean theorem three_gain proves that three distinct thresholds suffice for one unknown positive power gain since the two quadratics must coincide. A free gain per band or unknown background defeats the inference.

## A third moment with no overall calibration

For the massless field on shell at distinct spacelike points let $b=3(\xi-1/6)$ and $A=1/(4\pi^2)$. The stress trace is $T=b\Box:\phi^2:=2b:\partial\phi\cdot\partial\phi:$. Use the connected vacuum moments. With squared interval s and unit spacelike directed edge u, the mixed-index derivative covariance is

$$H=2A(I-4u\otimes u^\flat)/s^2.$$

Wick contraction gives $C_2=8b^2\operatorname{tr}H^2$ and $C_3=64b^3\operatorname{tr}(H_{12}H_{23}H_{31})$. For an equal-time equilateral triangle of side L these become $384b^2A^2/L^8$ and $6144b^3A^3/L^{12}$. An independent symbolic implementation applies three wave operators to $8A^3/(s_{12}s_{23}s_{31})$. Both implementations agree to the stated precision. With $R=-8\pi G T$ the prediction for nonzero b is

$$\frac{\langle R_1R_2R_3\rangle_c}
{\sqrt{\langle R_1R_2\rangle_c\langle R_2R_3\rangle_c\langle R_3R_1\rangle_c}}
=-\operatorname{sign}(b)\sqrt{2/3}.$$

This uses **cross correlations**. No divergent point variance enters. At ξ=1/6 both moments vanish and the ratio is undefined. At ξ=0 the Ricci ratio is +.816497. At ξ=1/3 it is −.816497. Unknown positive multiplicative gains at individual vertices cancel. Additive correlated noise, field content and relative orientation have to be controlled. Equally spaced collinear vertices give the opposite sign and twice the magnitude. A predicted sign reversal under this shape change is a useful extra test.

**Finite support.** Let each nonnegative sampling kernel stay within Euclidean spacetime radius .02 L in the apparatus frame. Edge displacements are at most .04 L. Squared intervals and directed edge products move by at most .0816 L². All pairs remain spacelike and directed unit edge products are at most −4/11. Writing a,b,c for their negatives, the trace of the three dimensionless factors is $-8+16(a^2+b^2+c^2)+64abc$. Its lower bound exceeds 1.424 in [Arb](tensor.log) and is positive by Lean. The exact sign survives positive averaging. Uniform boxes with independent four-coordinate half-widths .01,.04,.08 L give magnitudes .815680, .803404, .763765 in 16 scrambled Sobol blocks of 4096 triples. Block SEs are 1.1×10⁻⁸, 9.2×10⁻⁷ and 1.4×10⁻⁵. Only the first box lies within the sufficient bound.

**How to read the trace.** In a local inertial frame use the trace of geodesic deviation to estimate $K(u)=R_{ab}u^au^b$ with the corresponding acceleration sign reversed. Combine one rest and six equal-speed ±axis readouts. The sum of the three opposite-pair averages divided by γ² is $3R_{00}+v^2\sum_i R_{ii}$. Subtract $(3+v^2)R_{00}$ and divide by $v^2$. Independent equal sensor noise is amplified by 9.58 at speed .6. The [frame test](probes.py) checks arbitrary symmetric tensors. This needs calibrated and matched local instruments, many independent preparations and negligible source disturbance. No sensitivity estimate justifies a laboratory detection here.

**Rivals.** A Gaussian surrogate with the same two-point spectrum gives zero connected third moment. A shared centered Bernoulli variable with probability $(1-1/\sqrt7)/2$ matches the positive normalized equilateral value after scaling. Flipping its sign matches the other one. This mimics that triangle and fails the collinear shape test if held fixed. General classical non-Gaussian fields remain possible. For independent species replace sign(b) by $\sum b_i^3/(\sum b_i^2)^{3/2}$. Two identical species reduce the magnitude to .577350. Opposite coefficients cancel it. Even an exact measurement would not alone establish quantum gravity or a unique particle spectrum.
