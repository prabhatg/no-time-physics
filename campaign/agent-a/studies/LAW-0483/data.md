# Two ways the strong model fails

[Decisions recorded before extraction](https://github.com/prabhatg/no-time-physics/commit/1c19e7e3dc546f6c9a78568f5788b5dc699858d5) · [Inputs](readings.csv) · [Outcome counts](munich.csv) · [Estimator](score.py) · [Results](score.log) · [Independent channel proof](physical-audit.md)

These are retrospective tests against known experiments. The project did not measure these systems. The local dimension argument by itself predicts neither gravitational drift nor Bell loss. To risk a wrong reading, specify what the microscopic rule does to the measuring apparatus.

## Exact returns versus small curvature

**Strong identification.** After subtraction of conventional guide-star motion, torques and instrumental effects, take each orbital comparison with its reference closure to be a return of the same exact phase torus. Demand small full rotation per comparison, continuously connected to the identity, and no other secular transport. Then the [integer trace argument](model.md) predicts zero drift. Compare with the final four-gyro summary from [Everitt et al.](https://arxiv.org/abs/1105.3456). Rates and standard uncertainties in milliarcseconds per year are taken from the abstract.

|Channel|Observed|Exact small return|General relativity|Residual in quoted errors against GR|
|---|---:|---:|---:|---:|
|North–south|−6601.8 ± 18.3|0|−6606.1|+0.235|
|West–east control|−37.2 ± 7.2|0|−39.2|+0.278|

The primary discrepancy with zero is 360.75 quoted errors. This rejects that joint assignment. Do not extrapolate a Gaussian that far into the tails. With a normal summary likelihood, the GR residual gives two-sided $p=0.814$. Power for a 1% north–south departure at size .05 is .951. As a sensitivity check, compare a fixed GR rate to that rate multiplied by $a\sim N(1,w^2)$. Integrating this prior adds $w^2\mu_{\rm GR}^2$ to the variance. The north–south density ratios favor the fixed prediction by 35 and 351 at widths .1 and 1. No channel independence or joint likelihood is assumed.

**Limit of the comparison.** A gyroscope measures projected attitude drift along a worldline with external reference light, not the full trace of a microscopic return. A small projected motion need not be a small rotation. The reference closure, identification with rest-frame spin and absence of additional spacetime effects are premises. There is no model-independent bound here on discreteness of space. A smooth real tangent connection can reproduce GR by supplying its transport law. No Einstein equation, spin-two dynamics, interval scale, source coupling or backreaction follows.

## A finite frame law with a calculable classical limit

A link can transmit an internal state coherently. A distinct operation compares its direction to a local apparatus. Suppose it has only $M$ elementary spinor comparisons. Give a relative mismatch $g\in SU(2)$ invariant prior measure and weight it by the probability that all $M$ maximally entangled spinor channel checks pass. For a single ideal comparison the amplitude on the initial Bell state is $\mathrm{tr}(g)/2$. The normalized law is

$$
p_M(g)=Z_M^{-1}(\mathrm{tr}(g)/2)^{2M},\qquad Z_M=\frac{\binom{2M}{M}}{4^M(M+1)}.
$$

**New physical postulate under test.** The resulting uncertainty is compulsory at each endpoint, fresh after heralding, independent between endpoints, and acts on the actual spin relative to its controls. Minimal resource means one check. This extension is separable from the noiseless transport rule. The variable $M$ counts overlaps. It is not the spin of the measured atom. The induced direction kernel is also that of a coherent reference of spin $j=M/2$. The central sign is unobservable here. The model does not prescribe coherent superpositions of different spin parities.

Expand the character of $2M$ spin halves. Subtracting adjacent weight multiplicities gives $\binom{2M}{M+l}-\binom{2M}{M+l+1}$ copies of spin $l$. Divide by the singlet multiplicity and $2l+1$ by Schur orthogonality. A rank-$l$ tensor then has transfer coefficient

$$
\lambda_l=\frac{M!(M+1)!}{(M-l)!(M+l+1)!}\quad (0\le l\le M),\qquad \lambda_{l>M}=0 .
$$

For a direction, $x=(1+\cos\delta)/2$ has density $(M+1)x^M$ on the unit interval. Thus the mean cosine is $\eta=M/(M+2)$ and $\Pr(\delta>\delta_0)=[(1+\cos\delta_0)/2]^{M+1}$. This proves convergence in probability to the Euclidean angles of the transport Gram. Two independently read unit directions have mean dot product $\eta^2\cos\theta$. At $M=1$ only $1/9$ of the ideal vector correlation remains. Common errors instead preserve the dot product exactly.

For a true doublet with traceless analyzers, the CHSH bound is $2\sqrt2\,\eta^2$. Arbitrary binary measurements can also return constants and achieve 2. The physical experiments below use two levels inside triplets. We allow the third level. The [independent proof](physical-audit.md) shows that for an irreducible spin $J$ the channel breaks entanglement exactly when $M\le2J$. A coherent-state measurement and repreparation reproduce the channel below threshold. Above it a spin-correlation witness exceeds its separable bound. Thus either independent triplet channel at $M=1,2$ forces a local model for the admitted pairs.

## Two tests with spin-one carriers

Use the published memory-aware local-null tests, each at .025, allowing local history but preserving the setting assumptions and correct event-ready selection. Every eligible trial has binary outcomes. This is a probability conditional on the admitted herald, not a success rate per excitation attempt. Failed remote entanglement attempts cannot be reconstructed from these tables. If a different spin, optical memory or analyzer reference bypasses the channel, the bound need not apply.

|Experiment|Trials|Reported CHSH|Published local-null probability or bound|Decision|
|---|---:|---:|---:|---|
|[Delft, Hensen et al.](https://arxiv.org/pdf/1508.05949), NV spin at 1.3 km|245|2.42 ± 0.20|.039|Does not cross .025|
|[Munich, Rosenfeld et al.](https://arxiv.org/pdf/1611.04604), two $F=1$ atoms, 398 m, April 15 run, Tables S8–S9|10,000|2.221 ± 0.0332|$2.569\times10^{-9}$|Reject independent $M=1,2$|

Hensen section on readout includes the $m_s=0,\pm1$ levels. Rosenfeld identifies the $F=1$ manifold and two herald types. A logical qubit rotation would be a different test. The normal summary discrepancies from two are 2.10 and 6.66 standard errors. The published probabilities govern the decisions. They are not probabilities of an emergence hypothesis.

**Count reconstruction.** For each setting split the four outcomes into matching and mismatching. Count the expected parity in Table S8 according to the Bell game in the supplement, Eq. S15 and associated sign convention. For the plus herald only the last row needs matching outcomes, for minus only the third. The separate sums of signed correlations are 2.203917 and 2.239913. Wins are 3,876 and 3,899 out of 5,000 each. The raw game score $8W/N-4=2.220$ differs from both the equal-setting average 2.221915 and the published event estimator 2.221. Keep those distinctions. Under exactly uniform settings the binomial upper tail at .75 is $6.84\times10^{-11}$. Table S9 gives the game bound $1.739\times10^{-10}$ with its predictability treatment and the more conservative martingale bound used above. No re-estimation of random-generator bias from outcome counts.

**Exploratory bound beyond the primary test.** For two full spin-one systems define $b=(1-\lambda_2)/3$. The independent audit gives the conservative ceiling

$$
S_M=\max\{2,2[\sqrt2\eta\sqrt{\eta^2+4b^2}+b^2]\}.
$$

For independent random settings conditional on the prior history and preparation, each bit biased by at most $\tau$, total variation from the uniform pair is at most $\tau+\tau^2$ by checking the corners. Hence the conditional win probability never exceeds $1/2+S_M/8+\tau+\tau^2$. Sequential coupling to uniform random variates bounds the total wins by a binomial tail even with memory, for the fixed eligible sample sizes and stable channel bound. This uses the herald-specific game with the same bound for each state. The bound increases over the tested integer range. Inversion tests nested caps.

At illustrative $\tau=.001$, $M=10$ gives at most 2.11342 and tail .001802, $M=11$ gives at most 2.15595 and tail .04869. Even at .005 the first tail is .024784. At .001 and a true IID win rate .775, power at .025 is .637 and .185 respectively, versus .99988 for a cap of two. Thus the extended screen disfavors $M\le10$ under those explicit assumptions. It does not estimate a physical reference size. The larger cap is not necessarily attainable. As an IID sensitivity check only, uniform priors for a win probability ending at .80 versus .75, each of width .02 or .10, give marginal ratios $4.1\times10^9$ or $1.52\times10^{10}$. These compare assumed probability intervals, not microscopic mechanisms. The memory-aware primary test takes precedence.

## Independent distance check and a surviving rival

For lossless uniform radial spreading at fixed speed and pulse thickness on shells growing as $r^{Q-1}$, strain varies as $r^{-(Q-1)/2}$. The [growth gap](model.md) would require exponent 1 or at least 4. The unscreened [GWTC-3 population analysis](https://arxiv.org/abs/2112.07650) reports effective spacetime dimension $3.95^{+0.09}_{-0.07}$ at 68%, hence a spreading exponent 0.975 with interval [0.94,1.02] in that convention. The three-direction ordinary branch is compatible. Four is far outside that interval. This is a comparison of summaries, with no extrapolated significance or odds. A nilpotent lattice does not itself guarantee spherical flux, a given waveform, unscreened propagation or even a ballistic mode in the extra directions. Electromagnetic calibration, population priors and cosmological distances enter. This extends the LAW-0433 siren control to a new alternative and sample.

A fixed background can carry the same graph, controls and channels. Its likelihood ratio to the corresponding emergent account is exactly one on these records. A correlated-frame rival can also preserve singlet correlations at any reference size. See the [laboratory plan](laboratory.md) for how to separate some of the survivors.
