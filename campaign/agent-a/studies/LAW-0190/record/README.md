# Can a passive receiver see the moving pair?

**Conditional success in an ideal instrument.** A fixed resonator separates the [LAW-0189 gapped rivals](../../LAW-0189/identification.md) in at most 5,994 attempts for the matched emitter. It also separates the large-N neutral dispersion from a stipulated 1% speed increase on all twelve axial settings. Coupling the resonator to a loss lead defeats **both** tests at the stated budgets. This is an energy measurement. No internal clock rate, absolute unit of distance or sharp propagation front follows.

[Earlier design](protocol.md) · [Common-model extension](extension.md) · [Later calibration challenge](challenge.md) · [Receiver](receiver.py) · [Numerical outputs](receiver.log)

## A stationary instrument

Use two identical semi-infinite tight-binding leads with site energy 2J, hopping −J, J=4. Attach their endpoints to one resonator. The third identical lead represents loss. All particles traveling on the leads are neutral. For incident energy E in $(0,4J)$ write $v=\sqrt{E(4J-E)}$. At a chosen energy Ω let $a=W/[v(\Omega)+W]$, $b=L/v(\Omega)$. Use squared endpoint hoppings $aJ^2,aJ^2,2bJ^2$ and resonator site energy $\Omega-(a+b)(\Omega-2J)$. The outgoing surface Green function solves $J^2G^2-(E-2J)G+1=0$, with imaginary part $-v/(2J^2)$. Eliminating the leads leaves denominator $D+i(u+l)$ with $D=(1-a-b)(E-\Omega),u=av,l=bv$. The unit-flux incoming state has reflection amplitude $1-iu/[D+i(u+l)]$, through amplitude $-iu/[D+i(u+l)]$ and lost amplitude $-i\sqrt{2ul}/[D+i(u+l)]$. Thus

$$
 (T,R,A)=\frac{(u^2,D^2+l^2,2ul)}{D^2+(u+l)^2}.
$$

These sum to one. W is the elastic halfwidth in the local constant-v approximation. Use $L=0$ or $1/32$ for an absorptive challenge, compensating the real shift even with loss. The comparison uses only through counts **per attempt**. A single port is ambiguous. Two energies $E_1,E_2$ give identical T when $\Omega=(E_1v_2+E_2v_1)/(v_1+v_2)$. The calibration and absolute gain matter. The ideal stationary limit requires narrow incident packets and a long, externally allowed collection interval, of order at least $1/W$ in the elastic case. Finite-band preparation, switching, transport and the reset of the whole apparatus are additional resources.

## The earlier positive rivals

At fixed momentum realize each discrete spectrum by a ground level and 18 excited levels $E_i$ in a β=16 Gibbs state with partition Z. Take a Hermitian transition operator coupling level i only to ground with amplitude $\sqrt{Zw_i}$. Its Euclidean two-point function is exactly the earlier periodic kernel. On an occupied level dump a quantum with probability $w_i$ into an empty guide, leaving a level flag. Equivalently use the transition strength divided by Z in probability and retain the complementary branch. Distinct energies give independent rotations within total-energy shells. A flag can distinguish levels even at degeneracy. This assumes energy-preserving extraction into narrow packets. It grants no direct access to the level label in the decision. For equal Z=2 add one unobserved level with Boltzmann factor $2-Z_{\rm old}$ to each emitter. Their dump probabilities now coincide because the sixteenth moments coincide. This additional control removes a partition-function side channel.

At axial $p=\pi/2$ choose Ω equal to the slow model's predicted edge .2231679655 and $W=10^{-5}$. The fast edge is .2231923804. With Z=2, each has dump probability .00843048. The through probabilities are .00703413 and .00101023. At rest they agree. For independent launches with alternatives p and q, use midpoint $y=(p+q)/2$. The one-sided binomial Chernoff bounds are $\exp[-n D_{\rm KL}(y\Vert p)]$ and its counterpart with q. Both are below .01 by 5,994 launches. With the loss lead, through probabilities fall to $8.14372\times10^{-10}$ and $8.14314\times10^{-10}$. In 10,000 attempts even the chance of one through count is below .000009. The distinction comes from a new energy-dependent interaction. It cannot be recovered by reprocessing the identical Euclidean records.

## The common face model

For the leading symmetric saddle, let $E_\pm$ be charged energies at $P/2\pm k$ and $r_\pm=2/(B_\pm\sinh E_\pm)$ with $B=\prod_i(2+\cos k_i)/3$. The frequency sum of the two time lines gives

$$
 \Pi(X)=\int_{BZ}\frac{r_+r_- \sinh(E_++E_-)}{\cosh(E_++E_-)-X}\frac{d^3 k}{(2\pi)^3},\qquad
 \chi(X)=\frac{\Pi(X)}{1-g\Pi(X)}.
$$

This is the exchange response, with no instantaneous auxiliary contact included. At positive quadrature weights write $\Pi=v^\dagger(D-X)^{-1}v$ with diagonal D and squared vector components given by weighted numerators. The rank-one resolvent gives χ with $D-gvv^\dagger$. Thus at most one level lies below the free threshold. The launch state is the normalized local flavor exchange applied to vacuum, Fourier projected at total P. Its probability on the bound state of energy E is

$$
 Z_b=\left[g^2\Pi'(\cosh E)\sinh E\,
 \int_0^\pi\chi(\cos t)\,dt/\pi\right]^{-1}.
$$

The source is local in **relative** position but needs a spatially extended momentum selector. The calculation assumes a normalized source and unit energy-preserving outcoupling of the entire spectrum into equivalent guides. Each attempt supplies one excitation from a pump. Its energy passes through, returns to the source or enters the third reservoir. Counts include the continuum and losses. No microscopic extraction efficiency is predicted.

For axial $0<P\le4m$, threshold $E_c=2E_{P/2}$ follows from transverse monotonicity and axial convexity on [0,P]. A partition outside [0,P] has one absolute wrapped component at least P. With $c=\cos k,V=2+c,C=\cosh E_k$, the second derivative has sign of $(C^2-1)cV+(C^2-2C-2)(1-c^2)$. Since $C\ge2-c+2m^2$, this is at least $4m^2 c V-(1-c)^2(3-c^2)>0$ using $c\ge.92$ and $1-c\le8m^2$. All energies here lie in the guide band. Above Ω, T decreases since $(E-\Omega)/v(E)$ increases. Thus the full through probability is in

$$
 [Z_b T(E),\ Z_b T(E)+(1-Z_b)T(E_c)] .
$$

The first calibration uses $M=1.5 E_0,P=3m$. The [extension](extension.md) uses the central running condition $1/g=\Pi_{\rm rest}(1)+1/(2\pi^2)$, $P/E_0=.5,1,2$. The response applies to the proposed bounded auxiliary realization given the leading saddle. It cannot restore a preempted saddle in a different stabilizer. Set $\Omega^2=M^2+E_\gamma(P)^2$, $E_\gamma=4\,{\rm asinh}(\sin(P/4))$, $W=.002\Omega$. The rival replaces $E_\gamma$ by $1.01 E_\gamma$ in this energy prediction while preserving $Z_b$ and the threshold floor. This tests an imposed change in the pole using a bare photon calibration. It does not measure the dressed photon or compare all possible dispersion laws.

| m at P/E₀=1 | $Z_b$ | Elastic through floor | Leakage ceiling | Rival through ceiling | Sufficient attempts |
|---:|---:|---:|---:|---:|---:|
| .1 | .39384 | .38905 | .000054 | .11831 | 113 |
| .05 | .30189 | .30160 | .000060 | .08941 | 159 |
| .025 | .22439 | .22437 | .000066 | .06624 | 233 |
| .0125 | .16138 | .16138 | .000071 | .04762 | 345 |

Across twelve axial settings the elastic Chernoff requirement reaches 3,990 attempts. In the exploratory detuning test the through floor includes 10% additional loss and the worse endpoint of ±W/8 at fixed hopping. The rival ceiling grants perfect gain and the best detuning for the upward shift. The worst requirement grows to 1,426,350. Both pass the 10⁷ budget under these assumptions. With L=1/32 the continuum bounds overlap. Even **identical** continuum contributions can make the two hypotheses indistinguishable within budget. Let t and s denote pole contributions and h the common leakage upper bound. By Pinsker's inequality and the Bernoulli chi-square bound, the total variation for n through-count trials is bounded by $\sqrt{n(t-s)^2/[2s(1-s-h)]}$. The largest lossy bound is .336. Two .01 decision errors would require .98.

## Reading, erasing and paying

Split the transmitted wave into two equal arms with a relative spatial phase Pn, write a degenerate arm tag and recombine. Analyzer and complementary tag signs j,k have incident probabilities $T[1+jk\cos(Pn+\theta)]/4$ per energy. Forgetting the tag gives no fringe. Sorting jk restores the fringe unless a second inaccessible copy remains. At zero phase the coarse record costs $H_2(T)+T\ln2$ nats per launch with one merged failure flag. For the lossless common calibration the resulting entropy lies between .458 and .974 across the settings. For matched Gibbs rivals with separate silent, reflected and absorbed flags, entropies at zero phase are .05732 and .05245 nats. Mean emitted energy is .00192923 per attempt for each, and through energies are .00157023 and .00022548. Degenerate reset without side information dumps at least bath temperature times the entropy in heat for an ideal reversible reset, in units with Boltzmann constant one. Level flags, source reset and routing have additional costs. No thermal state is dynamically selected here.

**Distance.** Use the translated source phase at n=0 through 64 coarse cells. At each of two quadratures take $5\times10^6$ independent attempts. Let μ be the lower expected transmitted count per setting. Each count exceeds μ/2 except with probability bounded by $\exp(-\mu/8)$. Conditional on these counts, means of the two jk signs estimate the unit phasor within radius $2\sqrt{\log(800)/(\mu/2)}$ except with probability ≤.005 by two Hoeffding bounds. Demand $\mu>8\log400$ and radius below the minimum half chord $\min_{1\le d\le64}|\sin(Pd/2)|$. Ten of twelve elastic settings certify identification. The .5 ray fails the sufficient test for m=.1 and .0125. No lossy setting passes. The prior on n, spatial translations, momentum and phase origin are supplied. An unknown relative arm phase can simulate any displacement.

**Time.** The stationary port replaces an externally triggered delay by a supplied resonance. Simultaneous rescaling of all energies, bandwidths and hoppings with inverse rescaling of β leaves the readings unchanged. Repetitions and collection intervals remain external. Neither a clock period nor an arrow follows from these records. A fundamental metric with identical readings remains viable.

## Checks

Run bash replay.sh. [Lean](Port.lean) checks nine polynomial or integer reductions. [Z3](guard.py) checks nine exclusions and three positive countermodels. The spectral derivation, probability bounds and physical interpretation are separate analytical arguments. The integration uses $k=m\sinh u$ in each positive half-axis about the symmetric partition, exact temporal summation and a second quadrature for the launch norm. The 36 and 48 node rules agree at the [logged comparison tolerance](compare.py). Refinement is a numerical check without interval certification.

As an exploratory algebra check, [direct diagonalization](check_rank.py) of 512-node quadrature matrices agrees with the root, pole weight and equal-time normalization on the **same** nodes. All eight [channel ledgers](check_rank.log) satisfy the leakage and energy bounds. The coarser quadrature itself misses the most detuning-sensitive through probability by about .0155 at m=.1 and P=2E₀. These estimates serve only as checks on the spectral decomposition. The higher-order integration controls the scores.
