# A common local velocity is a measurable constraint

[Initial plan](plan.md) · [Independent challenges](challenge.md) · [Fourth probe](cubic.md) · [Local.lean](Local.lean) · [Summary](report.log)

## What an observer is given

The reader has an oriented partial order, a supplied interior flag and unlimited offline access to comparisons. There is no coordinate or external clock argument. A private evaluator implements the action of the order matrix by two sorted cumulative sums. Only comparisons enter those sums, since half of causal precedence minus reverse precedence equals one quarter of the sum of the two null signs on distinct untied events. Code checks the restriction against direct comparisons. This measures what is inferable given the entire diamond. It requires future records and global state reconstruction, so it cannot predict a real-time arrival autonomously.

Let P,F be strict past and future counts. Orient spacelike pairs using the largest Laplacian eigenvector of the incomparability graph, motivated by [Iriarte's spectral orientation result](https://doi.org/10.1137/15M1008737). Use differences of oriented counts L,R. With n events,

$$
\hat t=(P-F)/n,\qquad \hat x=(L-R)/n .
$$

The reconstructed null ranks are P+L and P+R. Each pair is checked by intersecting the two orders. This is a per-sample certificate, not a claim that arbitrary ties are harmless. Under uniform null coordinates, conditional mean past minus future probability is t. The spatial version gives x for the true orientation. Counting n rather than n−1 uses midpoint ranks. Evaluator chooses at most one reflection per comparison. The instrument does not know which global sign is correct. A variable sampling rate defeats this interpretation.

|Interior count|Time RMSE|Space RMSE|
|---|---:|---:|
|512|.02284 ± .00654|.02481 ± .00689|
|1024|.01733 ± .00405|.01762 ± .00476|

These use unit half-height and 95% Student intervals over eight independent interiors per size. The same events at three exterior sizes are repeated measurements. All 48 labelings reconstructed the causal relations. The largest discrepancy between relabeled x values in RMS was .000346, reflecting ambiguity in pairs with the same order relations to the rest. Time ranks were unchanged. These are coordinate errors under a known distribution. A time difference or a simultaneous spatial difference is available only in these dimensionless units, without an independent proper clock or rigid rod.

## Algebra and control

Use the positive part of $i\Delta$ on a finite host, restrict its real covariance and commutator together after the first cut, then project both on the retained inner commutator modes. For the alternative take a basis P of retained smearings perpendicular to the constant vector. This is a finite shift-invariant subalgebra, not a proof of convergence to the continuum derivative algebra. Project **before** whitening. If C and M denote compressed covariance and commutator, use

$$
Y=C^{-1/2}M C^{-1/2},\quad iY=U d U^*,\quad
G=C^{1/2}U\,\mathrm{diag}(-i\,\mathrm{sign}(d)\log(1+1/b))\,U^* C^{-1/2},
\qquad b=1/|d|-1/2.
$$

The central zero mode has frequency zero and no oscillator entropy. A logarithmic floor protects nearly pure modes. [Reader](reader.py) checks pairing, positivity, stationarity, commutator preservation and the central count. Response is $PGP^T f$. Centering its output alone would leave the old algebra unchanged. [Tensor quadrature](quad.md) independently uses parity blocks and Cholesky whitening. For background see the [causal diamond state](https://arxiv.org/abs/1906.07952), [double cutoff](https://arxiv.org/abs/1611.10281) and [continuum geometric target](https://arxiv.org/abs/1102.0440). The finite exterior state is not assumed to equal the infinite conformal vacuum.

## Three calibrations and a fourth prediction

Write a,b,c,d for responses to $t,tx,t^2+x^2,t^3+3tx^2$. Every local vector $A\partial_t+B\partial_x$ obeys

$$
tc-2xb-2(t^2-x^2)a=0,\qquad d=3(t^2-x^2)a+6xb.
$$

Conversely when t is nonzero these two identities suffice on the four polynomials, with $A=a$ and $B=(b-xa)/t$. At t=0 but nonzero x require $b=xa,d=3x^2a$ and set $B=c/(2x)$. At the origin require b=c=d=0. [Lean](Local.lean) proves the generic equivalence and the punctured t=0 statement. No smoothness follows. On the shift-restricted algebra add three constant offsets to a,b,c. The first identity determines them when its three design columns have full rank. An exact uniqueness witness at three unisolvent points is in Lean. Fit on even interior rows and test on odd rows. Predict d without fitting its shape and compare centered values. These are held-out rows of the **same global response**, not independent preparations. The first identity is normalized by the joint norm of three geometric terms, the second by centered geometric d. Their percentages have different denominators.

|n=1024, L=3|First identity|Fourth prediction|Direct cubic vs conformal field|
|---|---:|---:|---:|
|Full, z=1|.1139|.6153|.4932|
|Restricted, z=1|.0447 ± .0045|.3290 ± .0253|.3051 ± .0182|
|Restricted, z=1.4|.0466 ± .0055|.3245 ± .0318|.2981 ± .0180|
|Restricted with true coordinates, z=1|.0441|.3180|.3063|
|Gate|.10|.25|.25|

At z=1 the four normalized coefficients (signed t curvatures reversed, odd and quadratic rates) are .846, .847, .885 and .820 against 1. All four miss the ±.10 mean criterion at both thresholds. Centered linear, odd and quadratic errors are .221, .091 and .150. The linear error falls by .398 ± .060 versus full. At the smaller exterior L=1.5 the first identity error is .327. Error persists even with true coordinates. Yet the deterministic finite-diamond cubic **direct** error is only .038 at L=3, z=1. Sampling, retained subspaces and the opening of near-pure modes still need to be separated. No extrapolation in either count or exterior is justified.

A rank-one Hamiltonian modification $D=Mww^T$ with w normal to all three compressed inputs satisfies $DM+MD^T=0$. Choosing w along the remaining component of the fourth changes that response while preserving all three calibrations. The executable checks both identities. Its strength is arbitrary. It need not preserve the original covariance or thermal state. This rival attacks the identification of physical motion from three probes. A failed product rule on projected polynomials also cannot reject locality of an unprojected continuum theory.

## Coupled spectral probes

The same retained spectrum fixes three positive frequencies nearest one. Put $q_i=e^{-f_i}$, $b_i=q_i/(1-q_i)$. For product oscillators the annihilation and creation strengths are $F=\prod b_i$ and $B=\prod(1+b_i)$, hence $F/B=\prod q_i$. Take a neutral pair of opposite charges and, separately, three distinct orbitals each extended to a degenerate color triplet. The singlet annihilator is $\epsilon_{abc}a_{1a}a_{2b}a_{3c}/\sqrt6$. The six diagonal contractions cancel the normalization. Color is a supplied global symmetry. Invariance of a mixed state is weaker than support only on singlets.

The independent physical reviewer proposed adding a small product of traceless operators $\epsilon\bigotimes_i(\Pi_{1,i}/3-\Pi_{0,i})$, where Π projects on total orbital occupation. The [declared ε](challenge.md) guarantees positivity by bounding the perturbation in each occupied block. It shifts F and B by ε/27 while leaving every pair marginal unchanged. The stronger diagnostic multiplies the probability law by $1+\prod_i s_i(N_i)$ with $s_i$ the sign around a median and the tie chosen to give zero mean. It is positive semidefinite, stationary and retains every pair. Both strengths increase by $\prod_i E|N_i-\mathrm{median}_i|/3$ with division by three **in each factor**. [Independent negative-binomial sums](report.py) verify this over all 192 spectra.

At the primary z=1 mean neutral ratio is .01223. Mean singlet ratio changes from .00018279 to .00023386 for the small perturbation or .00035648 for the median tilt. The mean of the latter paired ratios is 1.955 ± .026. This undermines inferring a global Gaussian state from all two-orbital measurements. It is not a violation of thermal balance by a Gibbs state. A further scalar perturbation proportional to the tensor of diagonal (1,−2,1) on levels 0,1,2 preserves those weak rates too but shifts the fourth-order coefficient in the excitation law $E\sin^2(g\tau\sqrt{N_1N_2N_3})$ by $-8\epsilon/3$. Vary pulse area or measure higher factorial moments.

A physical readout needs separately prepared ground and excited detector trials, matched efficiencies, absolute gap calibration and equal weak pulses. Resonance requires the sum of the physical orbital energies. A dimensionless modular frequency does not supply that energy. Collect the fraction of transitions among all preparations in each arm, including nulls and tracking loss. A rare ratio of .00018 requires roughly 550,000 forward preparations even for 100 expected hits if reverse probability were one. Weak coupling raises the cost. Global mode access, timing, preparation work, recoil and switching energy are unsolved. There are no detector counts in this study.
