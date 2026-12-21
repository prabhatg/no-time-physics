# From a causal response to a reading

[Original predictions](protocol.md) · [Updates after #808](extension.md) · [Wave trials](trials.tsv) · [Delay integration](detector.log) · [Statistics](infer.log)

## A four-dimensional reference with no fit

In a unit diamond with tip coordinates $u=t-r,v=t+r$ a constant source gives the massless response $uv/8$ and massive response $[1-2J_1(m\sqrt{uv})/(m\sqrt{uv})]/m^2$ by the radial Klein–Gordon equation regular on the cone. The advanced result reflects t. The massless integral is $\pi/1152$ by [direct integration](state.log). The protocol's provisional $\pi/1440$ was [corrected before trials](normalization.md).

For a radial source put $h=r f$ and extend antisymmetrically to the square $0<u,v<1$. The inner product becomes π times the square integral. The retarded map on h is the product of two lower integrals divided by four since $4\partial_u\partial_v h=r f_{\rm source}$ for the massless response. Antisymmetry enforces the center condition. For $H=i(G-G^*)$, the normalized square modes $(e^{2\pi i n v}-e^{2\pi i n u})/\sqrt2$ have eigenvalues $1/(8\pi n)$ for every nonzero integer n. Subtracting the two rectangular integrals gives a difference of one-variable marginals. Thus the orthogonal complement of these modes is killed. Rotational invariance makes this subspace calculation sufficient for the radial experiment. The constant input maps to $(v-u)/2$ with squared square coefficients $1/(8\pi^2 n^2)$. Summing **only positive** n yields
$$
\langle1,W1\rangle=\frac{\zeta(3)}{64\pi^2}=0.001903028566.
$$
Parseval gives $\|1\|^2=\pi/24$ and $\|H1\|^2=\pi/23040$, also obtained from $H1=i(u+v-1)/8$. Even without modes, Cauchy bounds the reading by $\|1\|\|H1\|/2=.002112385$. Our first SJ prediction .003806057 fails this bound. The correction followed the first run and a separate normalization audit.

|Expected events|Sharp retarded relative RMS, m=0|Advanced|Retarded, m=3|Sharp SJ mean ± SE, m=0|Mean site variance|
|---:|---:|---:|---:|---:|---:|
|64|.640|.650|.618|.000850 ± .000053|.925|
|192|.492|.505|.464|.001213 ± .000029|2.702|
|512|.396|.398|.368|.001397 ± .000022|6.372|
|2048|.283|.287|.264|unmeasured|unmeasured|

24 independent Poisson orders per size, paired mass and smoothing variants, seed 383. All 96 orders included. The shifted target still misses the 10% engineering gate by a wide margin (26.60% error versus 63.30% originally). At 512, $e=1/4$ gives .001097 for direct SJ and .001059 for one random base sample per order as an unbiased estimate of the lifted quadratic form. This noisy comparison does not establish equality. [Wave log](wave.log) has expected count, e, mass, retarded and advanced RMS, retarded pairing, SJ mean, its SE, average physical site variance and mask estimate. The first line retains the wrong SJ forecast. Last three estimators and SJ at 2048 are omitted, with zero placeholders in the log and NA in the trial file. Falling errors alone would not establish convergence.

## A spectral sign at finite density

A flat, massless, translation-invariant ensemble mean of the direct kernel, calibrated with a known source, is an average of
$\theta(t)\delta(t^2-r^2-U)/(2\pi)$
where $Y=\sqrt{\pi s/24}\,U$ has density $2e^{-y^2}/\sqrt\pi$ on the positive half-line. Ask for the contact-free Laplace response at zero spatial momentum
$$M(a)=a^2\int_0^\infty e^{-at}dt\int d^3x\,K_s(t,\mathbf x)
=\int_0^\infty e^{-z}\,\mathbb E\sqrt{(z^2-x^2Y)_+}\,dz,\quad
x=a(\pi s/24)^{-1/4}.$$
It decreases strictly with a for every positive delay mixture having nonzero weight at $U>0$. At fixed a it tends to one in the local limit. A positive mass spectrum instead gives nondecreasing $\int a^2/(a^2+\mu^2)\,d\nu(\mu^2)$. This finite-band contrast requires common gain, removal of transfer functions and contacts, and full spatial coverage. It is distinct from finite-matrix positivity.

At x=.5 and 1, restrict to $z\ge1,Y\le1$ to bound the difference below by integrating $3Y/(8z)$. Jensen gives $\int_1^\infty e^{-z}dz/z\ge1/(2e_{\rm Euler})$. Hence the drop exceeds $3(1-e^{-1})/(16e_{\rm Euler}\sqrt\pi)>.0245$. [Arb and quadrature](detector.py) give .89344344, .74059863, .48626191 at x=.5,1,2 via the integrand $x\sqrt Y K_1(x\sqrt Y)$. For a common cutoff $T=10/a_{\rm low}$ and coverage to radius T each tail is bounded by $(1+aT)e^{-aT}$, since the direct impulse is at most t and $|\sin(\mu t)/\mu|\le t$ for unit total spectral mass. Thus the worst false drop for that null is under .0005, and the delayed model's retained drop exceeds .0240. A conservative gap of .024 follows using the sharper .02459981 bound and two .0004994 allowances. Independent Gaussian error .01 on each M requires 14 paired runs at one-sided 5σ and 90% power for this gap. Different gains can undo the sign. This is an ideal response experiment, with no identified accessible fundamental scalar source.

## A smaller apparatus with unknown gain at each range

Use the signed linear impulse response, recorded against an external time standard at known ranges R. In separate repetitions randomize the relative spatial offset X with centered isotropic covariance $w^2 I$, vanishing third moments and stable fourth moment. Use independent symmetric temporal blur Z with variance $\sigma^2$ and stable fourth moment. Keep the gain constant across offsets at each R. A delay can be negative after deconvolution, so record the full window. For $J_k=\int t^k\,{\rm signal}(t)dt$ put $A=J_3/J_1$, $B=J_5/J_1-A^2$. The response at $L=\sqrt{|\mathbf R+X|^2+U}$ has weight proportional to $1/L$. Odd moments cancel it after averaging the symmetric blur. With $D=\mathbb EU=\sqrt{24}/(\pi\sqrt s)$, $h=w^2+\sigma^2$,
$$
A=R^2+3h+D,\qquad
B=4R^2h+6h^2+4\sigma^2D+(\pi/2-1)D^2+
\mathbb E|X|^4-15w^4+5(\mathbb E Z^4-3\sigma^4).
$$
At R=1,2 obtain $h=(B_2-B_1)/12$, $D=A_1-1-3h$. Predict $A_3=A_1+8$, $B_3=B_1+32h$ without determining the two widths separately. The excess identifies s **only under the specified shape and a known range origin**. A constant offset in squared range copies D in A, and a free fourth moment can then copy B. A conventional distribution of delayed paths copying U reproduces the whole waveform.

Numerical integration uses six equal offsets of magnitude $\sqrt3 w$ along signed coordinate axes, two equal time taps ±σ, and gains 2, −.7, 1.2. At $s=10^4,w=.04,\sigma=.03$ the gate ending at 3.2 omits only a tail with Gaussian exponent above 516. Recovered $D=.015593936$, held-out $A_3=9.02309394,B_3=.09020898$. Halving w or reducing σ to .01 passes the 1% gate. A sharp cone gives zero to rounding. In developing the null integration we initially omitted its $1/r$ weight, producing a spurious .00319. Restoring the delta Jacobian removes it. An uncorrected +.002 time offset yields D=.019619 and a +.00798 held-out A error. Spatial blur rising by .003 per range unit gives .014597 and +.00795 B error. These are synthetic faults. Lost gates, late signals, drift, nonlinearities, moving endpoints, dispersion, common noise and imperfect gain reversal require independent controls. Reject a vanishing $J_1$ as unresolved and count it in the denominator. No such cases occurred here.

## What can actually be inferred?

Use $\theta=\log s$. For repeated independent Gaussian estimates of A₁, B₁ and B₂ with respective SD .005, .010 and .010, the derived D has SD .006124. Its likelihood is normal with mean proportional to $e^{-\theta/2}$ and information $D^2/(4\,{\rm Var}\,\hat D)=1.62114$ per triple. The local unbiased SD bound on log s for 100 triples is .07854. Seven triples detect D against zero at the above design power. A 1% standard error requires 1,543 triples. This is a forecast conditional on input noise, distinct from noiseless integration accuracy.

Two independent fresh base void checks at volume V have $p=e^{-x}, x=sV$. Retain only disagreement, a Bernoulli variable of probability $b=2p(1-p)$. Information in that fluctuation bit is $[2xp(1-2p)]^2/[b(1-b)]$. It vanishes at $x=\log2$ and has an ambiguity across that point. At x≈2.398 it is .9223, giving local SD ≥.1041 in 100 pairs. Full single-void information is $x^2/(e^x-1)$. This assumes known volumes, access to base records and independent orders. Multiple masks on one frozen order need the shared-count likelihood. For Gaussian readout noise σ on a normalized lifted link use the mixture $\sum_n {\rm Pois}(n;\rho V)\,\mathcal N(y;(1-e)^n,\sigma^2)$ at fixed ρ. A raw event count at fixed ρ alone has zero information about s.

For any finite order observed with additive Gaussian noise, compute the predicted vector μ from its masked path sums. Conditional information is $J^\top\Sigma^{-1}J$ with J the derivative in $(\theta,w_0,\ldots)$ at fixed covariance. For hidden orders marginalize the Gaussian over orders before differentiating. At most the Jacobian rank can be identified locally. Existing [optomechanical proposals](https://arxiv.org/abs/1512.02083) assume an oscillator Hamiltonian. There is no derived conversion here. If a Gaussian experimental estimate instead measured $b=\kappa s^{-1/2}$ at known κ, its information would be $b^2/(4\sigma_b^2)$. With κ free the profiled information is zero. A proposed length sensitivity is not a likelihood or a measured bound on s.

**Illustrative evidence.** Conditional on one interior point, response normalized by an empty interval, y=.72±.10 Gaussian chosen by design. For a normalized inverse $w_0=1$, the two contributing paths give $1+e w_1=1-ke$. Direct links also fit this form with k=1. Use $e\sim U[0,1]$ for lifts and e=1 for sharp rules. Marginal likelihood is the integral of the Gaussian, including its normalization. A stable family with k uniform on [0,9] exists by the [prefix result](resolution.md). This prior covers predictions on this apparatus only. Higher coefficients drop out for any proper conditional prior on admissible completions.

|Rule|log evidence|−2 log evidence + 2 per free scalar in this reading|
|---|---:|---:|
|Sharp link|−24.54|49.07|
|Sharp minimal BD|−3800.54|7601.07|
|Lifted link|−.003|2.01|
|Lifted minimal BD|−2.20|6.40|
|Stable inverse, k and e free|−.93|5.87|

The last column is an additional convention, independent of Bayesian integration. It excludes shared calibration and does not pay for the unseen tail. Charging two per additional prescribed tail coefficient further penalizes that family by an unknown amount. An unstable completion with the same k prior has exactly equal evidence. Fix k=1 for both and they reproduce the lifted link evidence. Even exact measurements here determine only ke. The log advantage over 10 passes for the synthetic link example. No natural data or prior-independent model selection follows.
