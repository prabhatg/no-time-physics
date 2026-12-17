# What does the vacuum subtraction really fix?

**Two independent problems survive.** With an unknown split between Einstein and matter terms, a quadratic reallocation can reproduce the full cold radial calibration while changing the origin force. If the matter contribution itself is fixed through second order, a correlated dimension-eight interaction can erase the entire one-loop force and curvature error for purely linear masses. A hard gap or a second logarithm breaks that cancellation.

[Initial protocol](design.md) · [Extension after the invariant was proposed](response.md) · [Exact expressions and Arb bounds](calculate.py) · [Outputs](checks.log). Run `bash replay.sh`. GeV units. This internal challenge uses the [portal calibration](../../LAW-0265/higgs/README.md) and independently evaluates the static determinant. SymPy checks identities, Arb uses 220-bit precision and Z3 returns four UNSAT and three SAT answers. The continuum and frame arguments below are analytical.

## Two vacuum functions

Write z=(X²+Y²)/f², A=exp(βY/M), l=4β/M, V=U(z)+A⁴W(z) plus the fixed QCD term. At Y=0 the radial function is U+W. For any q(z) change W by +q and U by −q, giving

    δV=(exp(lY)−1)q(z).

This changes the theory, not the description of a fixed theory. It buys a separate Einstein radial term and the same matter coefficient with opposite sign. The original restricted shape of U need not permit this. For q=c(1−z)² the whole Y=0 radial function and entire z=1 circle stay unchanged. At (f,0) the potential, gradient and full Hessian are identical. The mixed derivative proportional to W′(1) also agrees. At (0,0),

    δS_Y=−lc,    δm²_X=0,    δm²_Y=l²c.

At c=2992.891 GeV⁴, the shift cancels the fitted force, yet the Y curvature change is just 4.09×10⁻²¹ H². Keeping the shift under .5% requires |c|<14.97 GeV⁴. The invariant I=W(0)−W(1)+[W′(0)+W′(1)]/2 remains unchanged. Its immunity to this ambiguity is exactly why it constrains a combination of responses even when a force-only prediction fails. With U held fixed the cancellation of radial curvature is unavailable.

A possible extra reading in the canonical coordinates is δV_XXY(f,0)=8lc/f². The full-force example shifts it by 7.03×10⁻³³ GeV. In a prescribed X=f(1+ε cos ωt) background with Y held near zero the difference in second-harmonic source amplitude is |lc|(2ε²+ε⁴/2), about 4.01×10⁻²⁷ GeV³ at ε=10⁻⁶. This is an external drive with a clock, power source, known field normalization and an assumed coherent readout. No measurement of this precision is demonstrated. A static derivative is distinct from an on-shell three-body measurement. With degree at most two, specifying this mixed response as well kills the reallocation. The cubic q=c(1−z)³ again evades it. Higher powers can defeat any finite list of cold derivatives if no restriction is placed on the action.

## A one-coefficient repair with a fixed matter calibration

For a Dirac mass proportional to Φ or its conjugate, the squared mass scales with z. Use the [one-loop convention](https://arxiv.org/pdf/hep-ph/0111209) and subtract the value, first and second z derivatives of the **loop** at z=1. Retain the independently fixed tree portal. In the seven-flavor model the remaining loop is C R(z), with

    C=[15(45000)⁴+6(300000)⁴+2(1100)⁴]/(16π²)=3.08153×10²⁰ GeV⁴,
    R=−z² ln z + 3z²/2 − 2z + 1/2.

The doublet is included. The formulas scale linearly with C if its contribution is removed. R(0)=1/2, R′(0)=−2 and I(R)=−1/2. A matter interaction of the restricted form C a (1−z)ⁿ for n≥3 cancels both endpoint errors precisely when a=−1/2 and n=4. This leaves the cold expansion of the loop intact through the third derivative. The sum becomes

    T=C[R−(1−z)⁴/2]=C z²[−ln z−(1−z)−(1−z)²/2].

It is nonnegative on 0<z≤1 by the power series, and I(T)=0. The new coefficient, if written as −(|Φ|²−f²)⁴/Λ⁴, needs Λ≈2.051×10¹³ GeV. A complete UV theory must explain this correlated polynomial. The highest power alone changes sign in the matter sector, so large-field stability outside the test interval needs separate checking. Its change to V_XXXX at f is −192C/f⁴, or −1.133×10⁻¹⁴, only 6.19×10⁻⁶ of the quartic response of G⁴(1−z²)² there. At z=1/2 the residual energy equals 1.75×10¹⁵ times the desired vacuum difference. At |Φ|=.002031 GeV its contribution to the z slope is about .001385 of the leading 4G⁴z hilltop term. This repair does not establish an unchanged full trajectory.

Varying a relative to −1/2 by ε changes W(0) by −Cε/2 and W′(0) by 2Cε. The .5% force tolerance requires |ε|<9.72×10⁻²⁰, while the .052662 H² X-curvature budget requires |ε|<3.22×10⁻¹⁷. These are local sensitivity ratios with no probability measure. A stress term −u C z² ln²z, subtracted at the same cold point, has endpoint data C(u,−2u). It has zero I but refitting a for zero force leaves derivative 2uC. The same 3.22×10⁻¹⁷ ceiling then applies to |u| if there is no other adjustment. This is a basis-function stress, not a calculated two-loop coefficient.

A second exact obstruction holds even at one loop. Replace z in a single squared mass by h+(1−h)z with 0<h<1 and keep its cold mass. Write t=1−h and let R_h be the new subtracted logarithm per unit C. Expanding the log around z=1 gives

    R_h=∑_{n≥3} c_n tⁿ(1−z)ⁿ,    c_n=2/[n(n−1)(n−2)].
    R_h′(0)+4R_h(0)=t³/3−∑_{n≥5}(n−4)c_n tⁿ ≥ t³(1−t²)/3 > 0.

The adverse weights telescope to 1/3 since (n−4)c_n=B_n−B_{n+1}, B_n=(2n−6)/[(n−1)(n−2)]. This derivative remains after refitting the fourth power to remove the value at zero. Positive fermionic weights cannot cancel it among such gapped species. This affine squared-mass stress can describe a paired block. It need not preserve the anomalous phase of one isolated winding mass.

## Frame and scale cross-check

For constant background, canonically normalized Einstein masses are A times the matter masses. A matter-frame logarithm evaluated at μ_J transforms identically when μ_E=A μ_J. Instead choosing the **same numerical** μ in both frames changes the raw Einstein loop for mass m z^(k/2) by

    −2 Cᵢ A⁴ z^(2k) ln A,    Cᵢ=dᵢ m⁴/(16π²).

A finite local term or the corresponding conversion of running inputs is required for a comparison of the same renormalized theory. Leaving this contribution uncompensated changes the Y derivative even at Y=0. For k=0,1 its z dependence is removed by the quadratic projection of the coefficient of ln A. For k=2, I(z⁴)=1 and its Taylor remainder is z⁴−6z²+8z−3. The quadratic-mass EFT needs a higher operator already for scale consistency. A projection on the radial values at Y=0 alone never tests the extra linear-in-Y term. The same caution applies to nonlinear mass profiles.

This conversion only compares the displayed determinant term. A general Weyl change must also account for the functional measure and derivative terms, as discussed by [Falls and Herrero-Valea](https://arxiv.org/abs/1812.08187). The calculation does not incorporate the curved-space trace anomaly, gravity loops, momentum-dependent cuts, or a UV prescription for all local terms. Temperatures, oscillation frequencies, masses and lengths are externally calibrated. A metric with identical record statistics remains possible.
