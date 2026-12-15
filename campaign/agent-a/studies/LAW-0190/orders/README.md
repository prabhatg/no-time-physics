# One causal layer rule fails for propagation and gravity at these resolutions

**A single smeared layer matrix imposes a measurable constraint on every analytic response built from it.** At retention 1/8, the best possible worst relative error in the 3+1 flat mass derivative on three simple interval types is **35/221 ≈ 15.84%**. No scalar recalibration or analytic contact filter of this matrix reaches 5% on each type. A second order-derived matrix evades the obstruction and fixes this derivative exactly, but the charged field and curvature still fail. This is an independent Lorentzian countertest of the unification proposal. No map to the face-center transfer ensemble is assumed.

[Protocol](protocol.md) · [Primary scores](scores.log) · [Motif challenge](extension.md) · [Alternative](rival.md) · [Rank challenge](compression.md)

## One scale, one layered generator

Use the 72 fixed counts of LAW-0188, twelve each at N=128, 256 and 512 in d=2,4, plus four 3+1 samples at N=2048. Time tips 0 and 2, spatial radius 1 and the density $\rho=N/V$ come from the supplied embedding. An interval with h interior events gets the binomial average

$$
 H_{ij}=e\sum_k c_k\binom hk e^k(1-e)^{h-k}
$$

for related distinct i before j, zero otherwise. Set $A=-B=a(I-H)$, with metric signature $(-,+,\ldots,+)$. The physical kernel is $K_m=\rho(A+m^2I)^{-1}$, including its contact. The continuum comparison uses the interior massive response of $-\Box+m^2$.

| d | Coefficients starting at k=0 | a |
|---:|---|---|
| 2 | 2, −4, 2 | $2e\rho$ |
| 4 | 1, −9, 16, −8 | $4\sqrt{e\rho/6}$ |

Conventions follow [Benincasa and Dowker, eqs. 8–9](https://arxiv.org/abs/1001.2725), and [Belenchia et al., eqs. 7–8](https://arxiv.org/abs/1712.04227). Binomial averaging conditions on the two endpoints. The experiments condition on N. No conclusion about the continuum validity of those operators follows from failure of **pointwise inverse** tests. A limit against smooth detectors is a different question.

Use $e=N^{-1/3}$, then .25, .0625 and .015625 as controls (design 0 through 3). The nonlocality length is $(e\rho)^{-1/d}$. Charged entries multiply H by the mean product of LAW-0188 link phases along all saturated paths. Their qF=1.3 is imposed. Every path transforms by its endpoint phases. Matrix powers, hence the inverse, transform the same way. Acyclicity gives a finite power expansion and a constant determinant $ (a+m^2)^N $ for the inverse operator before the density factor. It supplies no induced gauge action. Causal support shared by construction is insufficient evidence for shared limiting speeds.

## Three intervals suffice to exclude a class of repairs

Consider zero field in 3+1. For a cover, an interval with one interior point and one with two incomparable interior points, $H^3$ and all higher powers vanish between the endpoints. Write $Y_0,Y_1,Y_2$ for the off-diagonal readings of any analytic function of H on these types. Only the first two coefficients matter. Absorb e into their definitions to get

$$
 Y_0=c,\quad Y_1=(1-10e)c+ek,\quad
 Y_2=(1-20e+35e^2)c+2ek.
$$

Consequently $Y_2-2Y_1+(1-35e^2)Y_0=0$. At the target mass derivative $-1/(8\pi)$, rescale the desired values to +1. At e=1/8 the relation becomes $64Y_2-128Y_1+29Y_0=0$. Constant unit data miss by 35. A maximum error t can correct by at most 221t. The values $(256,186,256)/221$ attain the bound, since the first two uniquely determine c and k. This exact result assumes scalar coefficients common across the three types, including coefficients chosen using the entire history. Independently changing edge factors by interval or using additional matrices exceeds this class. The bound weakens as e goes to zero.

For **all** intervals with antichain interiors of size h the design extends to $Y_h=cH_{ij}/e+khe$. [Fit](motif.py) these two parameters separately for each history and rapidity band to the evaluation records themselves. Grant perfect responses on every other interval. The resulting optimistic [relative RMS floors](motif.log) in the low and high rapidity bands are .413 and .270 at N=512, .225 and .266 at 2048. The corresponding free finite-mass target $2J_1(\sqrt s)/\sqrt s$ gives .404 and .267, .222 and .264. Here s denotes squared proper time. Restricting proper time to .2–.4 still gives finite-mass floors .154 and .115 at 512. The .015625 control no longer has a decisive motif bound at 2048. Its direct inverse still fails the fixed-tip test.

## Propagation and curvature

[Field calculation](field.py) uses [the previous sampler](shared.py), [counts](common.py), [phase extension and analytic comparator](kernel.py). Use both bands $\eta<.5$ and $\eta>1$ with $\eta=\operatorname{atanh}(r/t)$ for each timelike displacement. Strip the straight phase and subtract the flat massless kernel in d=4, generously canceling its finite non-null leakage. Compare with the regular continuum interior terms at m=1, using scales .5 and $1/(8\pi)$ respectively. The straight phase is available to the evaluator. The [pair records](bands.csv) include the restricted proper-time test, which matches window limits without equalizing the distributions. Pool squared errors by number of pairs. Pairs within a history are correlated. The largest normalized gauge discrepancy is below $3×10^{-15}$, and all spacelike entries are zero before truncation.

| d, N | Relative RMS free low / high | Charged low / high |
|---|---|---|
| 2, 512 | 1.234 / .703 | 1.234 / .703 |
| 4, 512 | 15.345 / 13.779 | 16.182 / 13.778 |
| 4, 2048 | 14.427 / 13.103 | 16.128 / 13.132 |

These are ratios, so 1 denotes 100% RMS. On a cover the fixed-field zero-mass derivative for the neutral 4D kernel is $-2\rho e/a^2=-3/4$, independent of e. The same direct term multiplied by the unit phase occurs in the charged case. Fixed **external tips** are a different experiment. Insert both tips around the original N points, then use the tip entry of $-\rho A^{-2}$, including both endpoint contacts. [Joint records](joint.csv) compare slopes normalized to the continuum derivative. The earlier raw and subset-averaged values are respectively the isolate count and its conditional thinned mean divided by $3\pi$.

| N | Earlier raw RMS | Earlier thinned RMS | Layer inverse RMS | Link-calibrated RMS | Both endpoint contributions deleted |
|---:|---:|---:|---:|---:|---:|
| 128 | .460 | .295 | 85.31 | 42.50 | 40.13 |
| 256 | .402 | .241 | 80.13 | 36.06 | 33.69 |
| 512 | .392 | .196 | 64.59 | 33.64 | 31.99 |
| 2048 | .170 | .059 | 38.33 | 25.99 | 25.32 |

The link calibration replaces the identity mass insertion by $I-\tau A/a$ with $\tau=2-1/(3\pi)$, sacrificing a positive diagonal. No design meets the 5% tip gate. The four 2048 histories do not support a new raw asymptotic error estimate. Agent B's larger series remains the relevant control.

For curvature use $2A1$ and its inner sum divided by $\rho$ as an action before gravitational normalization. [Transport](shape.py) preserves the inner population and changes the relation at each v. In the inner diamond the conformal factor is $\Omega=[(1+2vr^2)/z]^{1/4}$, $z=1+.8v(.7)^2$. Therefore $-6\Omega^{-3}\Box\Omega=-18v\sqrt z(1+vr^2)/(1+2vr^2)^{5/2}$. At N=512 the centered external detector gives flat 1.995, v=−.18 gives −.337 against +3.124, and +.18 gives −2.376 against −3.352. The paired slope is −5.67 ± 9.11 against −17.99. The summed inner slope is −.289 ± .628 against −9.245 ± .220. At 2048 the inner slope is −.104 ± .236 against −9.395 ± .148. Errors are one standard error across histories. No signed 10% determination. The outer boundary, shell deformation and nonlocality scale can affect constant-field estimates. The inner sum is neither an isolated boundary action nor a derivation of G.

## A constructive alternative and its price

Introduce the strict reachability matrix T, multiplied in the charged case by the same path average. [Replace](rival.py) the mass insertion by $W=ATA/(8\pi\rho)$. Then

$$
 \partial_{m^2}K|_0=-T/(8\pi),\qquad
 K_m-K_0=-\frac{m^2}{8\pi}(I+m^2TA/(8\pi\rho))^{-1}T.
$$

The first flat derivative is exact at all timelike separations by input normalization. This extra T need not commute with A. W is strictly triangular. Its Hermitian part has a negative two-site determinant wherever an entry survives. It cannot serve as a positive local mass form. At N=512 the [free RMS](rival.log) drops to .0596 / .0136. For charge the fixed-field increment alone gives .0795 / .0207 while the full charged test gives **5.617 / .675**. The massless charged remainder already gives 5.612 / .666. Matching the scalar derivative leaves the field response wrong.

[Compression](compression.py) follows #413's larger budget on the original 12 charged N=512 histories. Keep the largest absolute eigenvalues of $i(K^\dagger-K)$. With 106 modes the mean spacelike Frobenius norm relative to full uncut norm is .2552 and mean cover RMS relative error .2962. With 318 these fall to .05167 and .02679. Full reconstruction has both below $3×10^{-15}$ on average. The larger cut still fails. This tests one basis and does not exclude a better 318-mode construction. No physical detector state is inferred from discarding modes.

**Time** uses retarded order for orientation with mass and density scales supplied. **Distance** uses the embedding for rapidity, interval targets and metric probes. No absolute unit emerges and a fundamental metric giving the same readings remains viable. The connection and geometry are external. A transverse photon, backreaction and coupling of the neutral bound pair to this causal substrate remain open.

Run `bash replay.sh` with the parent dependencies. The seeded data and comparator were copied from LAW-0188. All generated CSV columns are compared with exact integer labels and relative 10⁻⁷ plus absolute 10⁻⁹ numerical tolerance. The motif, mass-insertion and rank tests are exploratory follow-ups. [Lean](Layers.lean) checks eight cleared integer identities or implications. [Z3](checks.py) checks the real reductions and a triangular inverse example (9 unsatisfiable, 2 satisfiable). Those checks do not certify matrix numerics or continuum assumptions.
