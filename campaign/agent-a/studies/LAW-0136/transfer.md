# Transfer to stress, waves and local records

## One calibrated action

Use the one-D7 unfluxed model, fixed DD separation and a weak calibrated canonical $B_z$, with wave vector along x. Set $X=B^2$. Retain the disk plus first annulus at leading derivatives. Use the matched $A=C=1/(2T)+\Delta$ and $\beta_{\rm ND}=1/T$. Measuring the quartic is a test. Fitting it and claiming an independent prediction for the same amplitude would double count it.

| Observable | Prediction to leading nontrivial order | Extra physical input |
|---|---|---|
| ND squared speed | $1-X/T$ | calibrated spacing, tilt normalization |
| Both photon squared speeds | $1-X/T-2\Delta X$ | uniform bias, negligible dispersion |
| Pressure product | $\rho p_\perp+T^2=-2T\Delta S^2+O(S^3)$ | absolute bending stress including vacuum volume |
| Delay of each photon relative to ND through an opposing null pulse | $2\Delta I$ | fluence $I=\int f^2du$ in unit area convention |
| Static force along DD | $\partial_\chi L=Z' S+A_{\rm raw}' S^2+\cdots$ at fixed raw field | external supports and source work |

Indeed $U=-T+S+A S^2+C P^2+\cdots$ gives $\rho=-U,\ p_\perp=U-2S U_S$ at $P=0$. The ND speed follows from $-p_\perp/\rho$, one photon from $dp_\perp/d\rho$ and the other from $(1+XU_{PP}/U_S)^{-1}$. Speeds omit terms of order $X^2$ and higher loops. Equality of y and z here does not persist automatically at sextic order. For a right-moving null pump $E_y=B_z=f(t-x)$, write $u=t-x,\ v=t+x$. The weak opposing probe action contains $2a_u a_v+4A f^2 a_v^2$ for either photon. The ND action has $4A$ replaced by $2\beta_{\rm ND}$. Integrate along the pump to obtain the table. Derivative corrections and pump recoil are excluded in this limit. Energy and longitudinal momentum reside in the fields and the supports. Treating source, pin and cavity as free resources would invalidate a closed energy budget.

## Second endpoint

For a commuting magnetic field on the D7 in the same tangent plane, use dimensionless boundary fields $x=2\pi\alpha' q B_3$ and $y=2\pi\alpha' q_7 B_7$. Relative monodromy gives angle $\arctan x-\arctan y$. Multiplication of its sine by the two boundary factors gives $x-y$. The leading $m^{-4}$ term depends only on the relative field, so equal fields null the threshold response and opposite fields quadruple the leading bias effect at fixed probe field. The whole biased Hessian need not vanish at equal fields.

### Exploratory extension to the finite string correction

Take only tangent D7 background flux, a rigid D7 and the flat relative-rotation prescription. In four Euclidean tangent dimensions define $X=|F|^2,\ Y=|G|^2,\ M=F\cdot G,\ L=|F-G|^2,\ P=\mathrm{Pf}(F),\ R=\mathrm{Pf}(F-G)$ for **dimensionless** field matrices, with norms over independent components. Here G is the simple D7 two-form, not an effective metric. The two chiral traces of the product of spin rotations give

$$\cos(a\pm b)=\frac{1+M\mp R}{\sqrt{(1+X+P^2)(1+Y)}}.$$

To obtain these, multiply the two normalized Clifford numerators $1+\sum_{i<j}F_{ij}\Gamma^{ij}+P\Gamma_{0123}$ and $1-\sum_{i<j}G_{ij}\Gamma^{ij}$, retaining the identity and volume terms. Exchanging the names of the chiralities changes the sign convention for R. Thus $\sin a\sin b=R/\sqrt{(1+X+P^2)(1+Y)}$ up to orientation. In the untwisted tangent frame replace the single-end determinant by the product of both boundary factors and use the relative angles. Twice the kernel through degree four becomes

$$L+XY-M^2+P^2+R^2-(X+Y)L/2+(1/2-J)(L^2-4R^2).$$

For a single plane this is $(x-y)^2[1-(x^2+xy+y^2)/3]-(J-1/3)(x-y)^4$. Varying the D3 photon alone gives the spatial minus Euclidean temporal quadratic coefficient $-x^2+(1-4J)(x-y)^2$ for **both** polarizations. Normalizing the Maxwell term removes the $-x^2$ piece from the loop correction.

For the ND tilt the additional assumption to check is how the D7 flux rotates out of the tangent plane. At quadratic field order a pure tangent-ND component multiplies a reflection in that two-plane by a rotation, leaving eigenvalues $+1,-1$ and the vacuum cancellation unchanged. A normal-normal flux induced from an originally tangent one is second order in the slope. Its square enters at fourth order in slope. There is no invariant bilinear between one tangent and one normal two-form under the unfluxed product rotations. This gives the relative Maxwell pullback for the tilt Hessian at this order. Its contribution is $-(x-y)^2$ per $dZ=q^2dw/(8\pi^2)$. The difference is

$$v_\gamma^2-v_{\rm ND}^2=-4(x-y)^2\int(J-1/2)dZ
=-2T\Delta(x-y)^2.$$

[Algebra and Hessians](mixed.py). This extension tests a relative-rotation construction. A direct amplitude with scalar insertions and rotated boundaries is still needed. A fluctuating D7 or independently oriented normal flux is outside the reduction.

## Why a single finite-frequency speed can mislead

One separation mode with positive kinetic term, squared gap $M^2$, spatial mixing proportional to $B Z'$ and temporal mixing from the odd coupling illustrates the problem. With $x=\omega^2,\ Q=k^2$, and $b,d\ge0$ squared mixing strengths in a reduced two-field channel,

$$(x-uQ)(x-vQ-M^2)-bQ-dx=0.$$

The two roots sum to $(u+v)Q+M^2+d$. Their product is $uv Q^2+(uM^2-b)Q$. Measurements of both modes at three distinct Q determine the unordered squared principal speeds by slope and curvature if the coefficients are constant. A residue measurement labels them. At $u=v=M^2=Q=1,\ b=5/16,\ d=0$ there is a root $3/4$ even with equal principal speeds. At $b=3$ the product is negative and one mode is unstable. General mixing may require more channels. A pin itself can alter coefficients. Compare projected scattering first or subtract measured mixing and check stability before interpreting clocks.

## What a local observer could predict

Use the leading light-matter term alone here. Prepare a uniform fixed-length cavity with three standing waves in the same harmonic, matched reflection phases and a common phase latch. Gate on $N=2^{20}$ positive ND turns and read two signed unwrapped photon phases in **cycles**, with 1/128-cycle digitization. The observer stores the calibration, orientation and a prediction register before releasing the gate. For $m_0$ the reference mass, $f=q B_3/m_0^2,\ g=q_7 B_7/m_0^2,\ \mu=m/m_0,\ \alpha=1/100$,

$$D_y=D_z=N(v_\gamma/v_{\rm ND}-1)
=-N\frac{\alpha(f-g)^2}{12\pi\mu^4}.$$

| Preparation | $(f,g,\mu)$ | Each signed drift, cycles |
|---|---|---:|
| Null | (0,0,1) | 0 |
| Reference | (.05,0,1) | −0.695359 |
| Double D3 field | (.10,0,1) | −2.781434 |
| Double separation | (.05,0,2) | −0.043460 |
| Matched endpoints | (.05,.05,1) | 0 |
| Reversed second field | (.05,−.05,1) | −2.781434 |

At finite string scale multiply the leading excess by $R(2\pi\alpha'm^2)$. For example the pure mass-law ratio at $r=1$ becomes $R(4)/(16R(1))\simeq0.00402$. The absolute cycle budget of 0.02 need not resolve this small signal. An unknown constant scalar stress coupling adjusted to agree at one mass misses at the second. An arbitrary function of the mass can reproduce both. Independent mixed scattering then tests the metric premise. A common error in field or gate calibration moves both photon channels together. To leading differential order the lag changes fractionally by $\delta\alpha/\alpha+2\delta(f-g)/(f-g)-4\delta\mu/\mu$ at fixed N. Correlations must be retained. Resolving the largest lag within 0.02 cycle after quantization allows about 0.58% combined fractional error if other systematics vanish. The budget is a design requirement. Neither truncation nor instrumentation has been proved adequate.

[Record generator](records.py) · [all 288 preparations](records.csv) · [totals](records.log). The analytical evaluator uses the independent heat-kernel coefficient. Two directions, two idle spacings and two read orders give eight variants per setting. Spacing is a nuisance label only. Neither the forecast nor the stationary evaluator uses it. The six fault classes and readout variants are exploratory deterministic challenges, with no empirical probability assigned. On the uniform design over clean preparations, the conditional probability that **both** local records arrive and lie within 0.02 cycle of the locked forecast is 48/48. Over all equally enumerated challenges the counts per 288 preparations are 48 successes, 48 errors from an unseen quarter-cycle shift, 48 missing a channel, 48 revoked on late arming and 96 unresolved from inseparable overlap or modulo-only readout. No removal of silent preparations. Summed phases admit distinct decompositions. A shifted initial phase preserves the permitted calibration and defeats an unconditional claim.

A 21-bit turn counter, two signed phase registers, latch and stop logic are supplied. The gate and arming sequence are a design, with no modeled physical writing, erasure, Q factor, finite battery, feedback or pin dynamics. The travel length is assumed equal, with no independent distance determination. The local ratio removes a coordinate clock from the readout. The preparation, Lorentzian causal order, quantum phases and equations still use temporal structure. Coordinate reparametrization changes no counts. Fundamental time, dynamical spacetime and a relational implementation remain indistinguishable on these records.
