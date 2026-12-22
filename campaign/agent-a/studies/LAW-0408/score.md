# Lifetime, evidence and detector budget

## What reaches the detector

For the gauge-only control let $u=.974$, $s=\sqrt{1-u^2}$. Rotate the up family basis by the identity and both down and charged leptons by the real Cabibbo matrix. Right conjugate rotations are the same. Assume three accessible light neutrinos with a unitary mixing matrix. Both superheavy gauge boson classes have mass $M_U$. For each chiral vector contraction use $g_U^2/(2M_U^2)$ before Fierzing. The chiral current identity supplies a factor two in the scalar diquark basis. With $w=1/\alpha_U$, amplitude running R, $H=|W_0(\pi^+)|$, the positron partial width in GeV is
$$
\Gamma_e=\frac{m_p}{32\pi}(1-m_{\pi^0}^2/m_p^2)^2
\left(\frac{4\pi R}{w M_U^2}\right)^2
\frac{H^2}{2}\,[2(1+u^2)^2].
$$
Multiply its inverse by $6.582119569\times10^{-25}/31557600$ for years. The factor 1/2 is isospin, the 2 counts opposite helicities. See [Yoo et al.](https://arxiv.org/pdf/2111.01608#page=21), Table VIII and their width convention on p. 2, and the [gauge flavor contractions](https://arxiv.org/pdf/hep-ph/0403286#page=3), Eqs. 9–11. Our amplitude factor 2.726 is a benchmark from [Meloni et al., Eq. 7](https://arxiv.org/pdf/1911.11411#page=5) with the frozen log uncertainty. This is not a two-loop anomalous-dimension evolution of the decay operator. Using half the scalar coefficient would quadruple every lifetime without changing either decision.

The inclusive pion-neutrino amplitude is proportional to $u D_1^\dagger N+U_1^\dagger N$, with $D_1^\dagger U_1=u$. Its squared norm is $1+3u^2$. The muon amplitude for each helicity has magnitude us. Thus at the frozen massless-lepton order, with meson phase space, the **relative partial widths e⁺π⁰ : antineutrino π⁺ : μ⁺π⁰ are 1 : 1.00986 : .01282**. Among just these three these are 49.44%, 49.93%, .63%. No total branching fractions are inferred. The muon mass and form factors at nonzero momentum are omitted at this order.

**Exploratory K transfer.** For the kaon the two terms are orthogonal rows of a unitary matrix. Replace the numerator of the inclusive pion-neutrino width by $u^2(.0398)^2+s^2(.109)^2$ in place of $(1+3u^2)H^2$, and use kaon phase space. Central Table VIII values, no kaon covariance, give $\Gamma_{\bar\nu K^+}/\Gamma_e=.0120$. This transfers a central scale for design only. The true signal can include triplet exchange and other operators.

**Flavor attack.** Keep CKM and PMNS, rotate charged leptons further by O and rotate neutrinos to maintain the measured lepton mixing. The two charged coefficients in the real symmetric limit transform as the row $(1+u^2,us)O$ up to signs. First column (.112516, −.993650) eliminates e and transfers the signal to μ. The [Super-K muon limit](https://arxiv.org/abs/2010.16098) also matters in this example. A three-family charged rotation into τ could hide the two-body charged modes kinematically. A cancellation to below .00172 of the original e amplitude could rescue the median 421 **e channel alone**. No such rotation is fitted. The exclusion is explicitly conditional on the frozen alignment. Inclusive light-neutrino modes are a useful complement. [Flavor and detector controls](controls.log)

## Predictive comparison

At each draw solve for the three parameters $M_I,M_U,w$ using all three coupling inputs. There is no gauge goodness of fit left over. The held observable is the historically known null in electron events. The probability law is conditional on the coupling calibration. Use [frozen widths](freeze.md), independent Sobol coordinates with scramble seed 408, 16,384 draws per chain and prior, and the preregistered physical cuts. The priors include $H=.159\pm.035355$ GeV² and $\ln(R/2.726)=0\pm.20$, both truncated at three SD. Each of the four samples had 16,384 admissible points. The [half-run comparison](decay.log) preserves both gate outcomes.

|Chain and threshold prior|MI in GeV, 2.5%, 50%, 97.5%|MU in GeV, same order|αU, same order|
|---|---|---|---|
|3221 shared|(1.150,1.393,1.694) ×10⁸|(5.002,5.924,6.996) ×10¹⁶|.02090, .02145, .02204|
|3221 independent|1.946×10⁷, 1.390×10⁸, 1.005×10⁹|(2.787,5.925,12.745) ×10¹⁶|.02106, .02145, .02185|
|421 shared|(1.119,1.220,1.333) ×10¹¹|(1.897,2.042,2.198) ×10¹⁴|.02222, .02285, .02351|
|421 independent|3.217×10¹⁰, 1.220×10¹¹, 4.714×10¹¹|(1.750,2.043,2.385) ×10¹⁴|.02241, .02285, .02330|

[Super-K](https://arxiv.org/pdf/2010.16098#page=13) reports zero electron candidates and a Bayesian lower limit $T=2.4\times10^{34}$ years. A limit alone does not specify an experiment's full likelihood. For a zero count, fixed background cancels in the likelihood ratio. An effective exposure $C=T\ln10$ reproduces the quoted 90% quantile under a flat rate prior. Weight each draw by $L=\exp(-C/\tau)$ and use $Z=\int L\,d\pi$ under each normalized prior. The extra threshold freedom is penalized by prior integration, without counting invisible directions as fitted. This is a recast. The detector's efficiency nuisance integral is not reconstructed.

|Chain|Prior|Central 95% interval in years|Median|Prior mass below T|Posterior mass above T|log₁₀ Z|
|---|---|---|---:|---:|---:|---:|
|3221|Shared|1.58×10³⁸ – 2.44×10³⁹|5.68×10³⁸|0 observed|≈1|−.000052|
|3221|Independent|2.24×10³⁷ – 1.60×10⁴⁰|5.83×10³⁸|0 observed|≈1 sampled|−.000162|
|421|Shared|2.28×10²⁸ – 2.72×10²⁹|7.05×10²⁸|1 observed|≈0|≈−557|
|421|Independent|2.02×10²⁸ – 2.99×10²⁹|7.08×10²⁸|1 observed|≈0|≈−373|

For 3221, **BF shared/independent = 1.00025**, reverse .99975. Equal prior odds become shared probability .50006. For 421, log₁₀ ratios are approximately −185 and +185, respectively. With equal chain odds the shared model favors 3221 to numerical certainty in this recast. Marginalizing over the two chains gives shared/independent ≈1.00025. Neither the data nor our degrees of freedom counting favor the proposed common ratio appreciably. Hard censoring gives unit evidence in both 3221 samples, zero in both 421 samples and an unresolved 0/0 ratio there. Only the prior mass below T sets the frozen failure gate.

**Do not use the enormous 421 odds as calibrated evidence.** The ordinary weighted sample had effective size one. [Importance integration](rare.py) retains exactly the same priors but changes the proposal. Use the one-loop lifetime-maximizing log-ratio corner, a Gaussian near the numerical mode in coupling coordinates, and inward truncated exponentials on the active edges. Inactive singlets are uniform. Reweight by the normalized prior over proposal. Two 16,384-point proposals give consistent [log integrals](rare.log) with effective sizes above 7,600. The dominant strong-coupling input lies **39 or 30 quoted errors** from the mean. The 421 odds are thus properties of extrapolated Gaussian tails and the fixed-exposure model. The gate conclusion already holds over the physical input region. No discovery significance follows from the formal odds.

### Envelopes independent of the Sobol sample

[Directed interval arithmetic](box.py) bounds every **admissible** root including potential extra solutions. It does not prove existence or uniqueness in the continuum. At fixed input boxes start with both log intervals in [0,7], the inverse unified coupling at least five and all running reciprocals in [0,.2]. Insert the latter into the integral form of the coupled equations. Bound the normalized trajectory using the start plus fractional length times its derivative range, intersect with the coupling cut, refine four times and bound integrals by 32 interval rectangles. Map through the exact one-loop inverse including a separate row for x+y. Iterate twelve intersections. Keep shared log κ as a single affine coefficient through projection. Rational table entries are reconstructed before directed interval operations. This uses the differential equations directly, with no Simpson error assumption.

With all three gauge inputs anywhere inside five quoted SD, full scalar ranges and full hadronic and running support, [log₁₀ lifetime enclosures](box.log) are [36.359,41.518] for shared 3221 and [27.313,30.844] for shared 421. Independent 421 remains below the limit. The independent 3221 enclosure crosses it, so the zero sampled fraction there is not a proof. Shared 421 stays below T even for 53 SD and independent 421 for 45 SD. Gaussian union bounds on the omitted prior tails are $10^{-611.3}$ and $10^{-441.0}$. Dividing by estimated Z gives illustrative upper scales $10^{-53}$ and $10^{-68}$ for posterior survival. These combine rigorous box implications with numerical integration and extreme Gaussian extrapolation. They are not experimental confidence levels.

## Prospective measurements

Use one-sided size Φ(−3), an integer threshold and known Poisson background. Require the upper count tail to reach .90 under signal plus background. These are discovery projections. A 90% exclusion sensitivity answers a different question.

|Experiment and mode|Design input and critical count|90% discovery power for partial lifetime up to|3221 central target|
|---|---|---:|---:|
|[Hyper-K e⁺π⁰](https://www-sk.icrr.u-tokyo.ac.jp/hk/doc/HyperK_non-accelerator.pdf#page=27)|187 kt × 10 yr, pooled .187+.194 efficiency, .06+.62 background/Mt yr, ≥7|2.57×10³⁴ yr|5.68×10³⁸ yr|
|[DUNE antineutrino K⁺](https://lss.fnal.gov/archive/2021/conf/fermilab-conf-21-877-v.pdf#page=5)|400 kt yr, .30 goal efficiency, .4 background, ≥4|5.18×10³³ yr|4.73×10⁴⁰ yr|
|[JUNO antineutrino K⁺](https://arxiv.org/pdf/2212.08502#page=12)|20 kt × 10 yr, .369 efficiency, .2 background, ≥3|4.86×10³³ yr|4.73×10⁴⁰ yr|

Use $3.345\times10^{35}$ protons per Mt water, $2.71\times10^{32}$ per kt argon and $6.75\times10^{33}$ for JUNO. Ignore systematics, and pool Hyper-K selections conservatively. [187 kt baseline](https://inspirehep.net/files/9227cc96d0e9edd8d40ebcae6c7deee8#page=1). The 190 kt sensitivity variant gives 2.62×10³⁴ years. Hyper-K's 3221 shared expected signal at the median is .000420 events and prior-averaged power .000355 versus false-alarm .000354. Independent power .000357. Posterior averages are unchanged at that precision. Both rejected 421 ensembles have power essentially one. Even with no background a 90% chance of one signal at the surviving median needs about 5,486 design exposures. Naive fixed-background-rate extrapolations in [decay.log](decay.log) are mathematical scalings only. The kaon reaches assume the optimistic designs. No detector can distinguish scalar priors here at useful power.
