# Three independent scale checks

## Which species pay for the edge?

**VERIFIED within the inherited heat prescription.** Set ℏ and signal speed one. Same one-mode-per-real-component matching as [LAW-0173](../LAW-0173/induction.md), minimal scalars, no bare gravity. The common cutoff gives
$$
W=N_{\rm real}+N_{\rm Weyl}-4N_{\rm vector},\quad
M_{\rm ind}^2\ell^2=W/(24\pi),\qquad
\eta_{\rm ind}\ell^2=W/12.
$$
This is the heat-kernel coefficient including the gauge contact prescription. Negative vector contributions cannot be a sum of positive entropies of independent bits. A microscopic molecule with c nats predicts $M^2\ell^2=ac/(2\pi)$ for $a=\sqrt3/10$. Equality requires $c=W/(12a)$. For W=1 that is .481125 nats. One nat predicts W=2.07846, one bit 1.44068, a passive whole-wire vacuum gives zero. The assigned LAW-0172 value 36.275987 already uses the desired Planck scale. Identifying η with the induced replica coefficient reproduces the same M for every W by construction. It does not calibrate the links independently.

**REFUTED no-fit integer match.** The LAW-0174 mean target is $M^2\ell^2=1$ in its supplied convention. Thus $W=24\pi=75.39822369\ldots$ cannot come from any integer massless tally. The minimal Standard Model gives $4+45-48=1$, missing 74.398. Add 74 real neutral scalars for −.5282% error or 25 complete chiral multiplets for +.7981%. The latter supply 75 units, yielding W=76. There is no postulated inflationary negative Higgs curvature coupling. Its [tachyonic failure](../LAW-0174/cut/higgs/README.md) is retained.

**CONDITIONAL compactification comparison.** With minimal supersymmetric components $W=3(C-V)$ including representation dimensions. The [prior ledger](../LAW-0173/ledger.py) has visible (52,13), hidden (112,133) or Higgsed (7,28), totaling W=54 in either case. The dilaton and two Kähler multiplets give 63. All 21 further neutral multiplets give 126. Exactly seven net neutral chiral multiplets above 54 give 75, e.g. the three plus four more. The spectrum does not pick those four. Adding 25 to the nonsupersymmetric SM and counting a full supersymmetric compactification are distinct trials. Neither is a demonstrated vacuum at the regulator scale. Thresholds, interactions, supersymmetry breaking and regulator changes can move the coefficient. [Enclosures](ledger.log).

## An unavoidable noise test under a specified vacuum

**CONDITIONAL setup.** Use the centered [two-arm count probe](../LAW-0174/distance.md) at $a=d/(2R)=.4$ (a here is the arm ratio), with fixed comoving geodesic marks in TT coordinates across samples. Keep the same preparation, no resets to equal proper length. Let $F=(1-a)^4(1+2a)/8$, $n=2\pi(R/\ell)^4/3$ the mean count, and $q=(C_x-C_y)/(naF')$. For a shared Poisson process in a fixed flat spacetime the variance is
$$
{2(F-F_{xy})\over n(aF')^2}.
$$
The [independent detector calculation](detector/README.md) gives $F_{xy}\simeq .022498382$. Difference two samples separated by 20R in time or take a second difference at that spacing to remove a constant and uniform drift. The disjoint shot variances multiply by 2 or 6. Even dropping overlap bounds them by 13.263 or 39.789 times $(\ell/R)^4$.

**VERIFIED gain bound for the linear probe.** For TT polarizations of operator norm one and squared tensor norm two, the constant-strain gain is $D:e$ with $D=(xx-yy)/2$. Its summed angular mean square is 2/5 by the rotational average of twice a rank-two projector in the five-dimensional traceless space. For a plane wave the departure from its central value inside the unperturbed diamond is at most kR since $|t|+|\mathbf x|\le R$. The volume measure has no linear change in TT gauge. For a real component the null speed changes by at most kR/2 times strain amplitude relative to the constant wave. Compare all the null boundaries with the two constant speed cones. The common volume scales as $s^3 F(a/s)$ at speed s, so the differential gain error per polarization is at most
$$
{3F-aF'\over -aF'} kR =2.35 kR.
$$
For a complex mode apply the bound to every phase rotation of the real part. On $.05\le kR\le.1$ the angular norm therefore exceeds $.63-\sqrt2(.235)$. The temporal difference gain is at least $2\sin(.5)>.95$ and the second difference exceeds .91.

**CONDITIONAL exclusion.** Use the vacuum one-particle matrix element of the classical readout with $h_{ij}=(\sqrt2/M)\sum_s e^s_{ij}\phi_s$ for canonical massless modes. The response variance in this band alone exceeds
$$
d^2(.63-\sqrt2\, .235)^2\int_{.05/R}^{.1/R}{k\,dk\over2\pi^2M^2},\quad d=.95,\ .91.
$$
[Arb](ledger.py) gives floors $1.51910\,10^{-5}$ and $1.39387\,10^{-5}$ in units $(MR)^{-2}$. At $M\ell=1$ the all-shot-noise hypothesis is inconsistent by $R/\ell=935$ or 1690 even ignoring overlap, approximately 447 or 808 with it. This compares total observed variances. Conditional Poisson noise added to a fluctuating metric is allowed. Squeezing, modified matrix elements, correlations altering the total gain and different preparations require a new test. A classical correlated metric can reproduce the symmetric term. A noise measurement alone does not establish quantization.

## One Λ per history

**VERIFIED conditional score.** A common phase proportional to fixed N cancels. In the trace-free equation conservation leaves a constant. Neither that cancellation nor conjugacy chooses a state, mean, width or sign. As an extra hypothesis use the [Sorkin-inspired LAW-0167 model](../LAW-0167/mechanism.md) with unit Gaussian action marks and the old reference cone $x=H_*^4 V\simeq .12911$. A single global draw $D=\rho_\Lambda/(3M^2 H_*^2)$ then has rms $1/(3\sqrt{x})=.92768$ and fair sign. This uses a background containing observed dark energy. It assumes a fluctuating total volume ensemble to set a width, distinct from an exactly fixed local count.

**VERIFIED comparison.** Replayed the [six anisotropic bins](desi.txt) from [DESI DR2 Table IV](https://arxiv.org/abs/2503.14738) with the [same covariance, rejected histories and cuts](../LAW-0167/data.md). On 32768 deterministic equal-probability Gaussian midpoints at resolution 32, 20540 have positive expansion throughout, 2118 fall in [.6,.8], 2970 score at most 12, 41 match or beat the flat score 6.216547. The latter becomes 83/65536 at twice the quantile resolution. A constant never produces a density peak. Calibrating it to .69991 gives exactly the reference history. [Scoring](cosmo.log) also reproduces the previous temporally accumulating unit-drive fixed-cone and feedback cases. Respectively 4983 and 4 of 32768 expand, zero in either score at most 12. The first has 907 surviving peaks. A changing vacuum requires a compensating stress. This replay of the failed phenomenological generators does not supply one. These are model frequencies and a retrospective screen, not confidence levels or a general exclusion of fluctuations.
