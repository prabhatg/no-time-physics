# Two different questions that experiments can answer

Neither diagnostic is a score for an origin of spacetime. The [primary comparison](gate.md) stopped before data scoring. These tests are exploratory controls for the two ways its premises can fail.

## 1. Which wiring generated the records?

![The two wirings and detection probabilities](wiring.svg)

[Independent proof](math422.md) · [Independent matrix code](math422.py) · [Separate path enumeration](probe.py) · [Trial probabilities](probe.log)

In both ten-vertex devices the two leads access precisely the same symmetric sector. Their complete complex transfer matrices agree at every common z. The antisymmetric sector has different lines. There is no single output of a passive two-lead estimator that equals the two internal distances 1 and 2. The worst-case absolute error is at least half a bond, including in expectation for a randomized estimate by the triangle inequality. For the gaps it is at least $.0148157\pi/\tau$ up to displayed rounding. The one hidden bit moves **both** targets. A prior mixture weight for that bit has zero information from these unmodified leads. A causal law selecting the bit in advance would be needed on either account.

### A phase reversal reveals the bit

Put a switch on the 1+–2+ bond, with transmission multiplier g in **both** directions. This grants local access beyond the passive leads. A lossless reversal has g=−1. Set g=1 in the reference setting. The independent reviewer used a unitary matrix calculation. We also enumerated walks to order seven in both directions, finding identical earlier coefficients and

$$
A_7^{\rm straight}=(17+36g-6g^2)/216,\qquad
A_7^{\rm crossed}=(11+48g-12g^2)/216 .
$$

The difference is $(g-1)^2/36$. Even the first derivative at g=1 is blind at this order. A weak probe needs two excursions into and out of the hidden sector. At reversal the amplitude difference is 1/9. At g=1 both amplitudes are 47/216. Calibrate more than a power response by measuring the complex phase, pulse overlap and attenuation in separate runs.

The device is a candidate microwave network or linear optical simulator. Instrument two replicas of each junction, with a controlled polarity reversal and edge-delay matching. Count separated launches in the B output near $7\tau$ for input at A. Reverse source and receiver, use no switch and a sham switch, insert a known extra length, and test phase stability and detector linearity. An impulse response extracted by a calibrated complex frequency scan is an alternative, with a different noise likelihood. Reconstructing one coefficient by a continuous-wave power measurement alone is invalid.

### A finite counting design

Assume independent, fully reset single-carrier preparations and randomized settings with probability 1/2. A receiver resolves transfer order seven with no backgrounds, gain changes, overlap or false assignments. Set efficiency η and common amplitude retention per traversal r. Per launch conditional on setting j,

$$
P(B,7\mid j,W)=\eta r^{14} |A_7^W(g_j)|^2.
$$

The complement includes every other exit, late packet, loss and silence. These are not successful detections. The output at B is latched irreversibly before combining with the switch label. In a physical trial the reference phase, gate, stored label, synchronization, absorber and reset are additional resources. Time reversal here exchanges the ports, without undoing a detection. If pulses overlap, two complex amplitudes can interfere and the formula need not apply. Check the [packet bound](phys422.md) and repeat with longer spacing. Trapped residual modes, dark counts and setting-dependent misses invalidate independent shots unless separately bounded.

Take the first 60 accepted clicks from at most 6,000 launches. If fewer occur, mark the run unresolved. Conditional on acceptance the switch-on probability is $p_W=b_W^2/(47^2+b_W^2)$ with $b_W=25$ or 49. This cancels the common loss. The accepted labels are independent of the waiting times under the model. For K on labels the conditional likelihood ratio crossed/straight is

$$
(p_1/p_0)^K[(1-p_1)/(1-p_0)]^{60-K}.
$$

Choose crossed for $K\ge20$ as a directional size-.05 test. At exactly 20 the log ratio is −2.275. This rejection rule controls the frequentist error and is distinct from a posterior-odds rule. It has conditional size .02955 and power .99888. The common unknown gain is one nuisance parameter in the unconditioned model, absent from the conditional likelihood. A calibrated fraction of crossed devices in an ensemble has a nonzero derivative of the switched response, giving rank one for that fraction at fixed gain. With two setting probabilities the gain and fraction jointly have rank two for positive gain. A single specimen has a discrete wiring label. Neither experiment adds information about origin.

|Efficiency, r|True wiring|Correct per run|Wrong|Unresolved|
|---|---|---:|---:|---:|
|1, 1|Straight|.97045|.02955|<10⁻²⁵|
|1, 1|Crossed|.99888|.00112|<10⁻⁶⁰|
|.8, .95|Straight|.89254|.02718|.08028|
|.8, .95|Crossed|.99888|.00112|3.5×10⁻⁹|
|.8, .90|Straight|.000019|.00000058|.99998|
|.8, .90|Crossed|.23334|.000261|.76640|

No real runs were made. If the intensity gain ratio between on and off lies in $[1/h,h]$, uniform separation disappears at $h=49/25=1.96$. With h=1.1 raise the threshold to 21 for worst conditional size .0326 and power .9923. This assumes a common multiplicative effect on the whole measured probability. Bond-specific dispersion must instead enter the path polynomial. A microwave voltage experiment would require its own amplitude error model.

## 2. Can a fixed flat laboratory accommodate the local records?

[Physical derivation](fivecheck.md) · [Independent checks](fivecheck.log) · [Further input attack](parity.py) · [Results](parity.log)

A copy claim needs real localization and capacity constraints. The [branching example](phys422.md) exceeds a flat volume budget. A much smaller test uses five independently localized stations. The sharp diameter ratio $\sqrt{12/7}$ is a special case of [Schütte's theorem](https://arxiv.org/pdf/1304.7033), not a new geometric law. A common-barycenter argument gives the bound with just two probability distributions. In four Euclidean spatial dimensions a regular four-simplex instead has all distances equal, so this is sensitive to a **specific geometry**.

For the five-site protocol, use all twenty ordered guesses and one joint indicator per trial. If the audited time and size budget is below the sharp threshold, at least one pair cannot exchange fresh bits in time in a stationary flat three-space. The bound on all correct is 1/2 even with prior entanglement. Mean directed success cannot exceed .95. A threshold of 17 perfect rounds in 24 gives size at most .03196 and power at least .91083 *if* an alternative guarantees conditional per-round success .8. No event mechanism here predicts .8 or even a single timing violation. The resource budget requires trusted surveys, clock offsets, deadlines, write-once records and input freedom. A direct two-site test is simpler if the far pair is individually known. The five-site inequality is useful when only the common lower separation and a layout class are certified. For one small laboratory with no independent survey it provides no bound at all.

### Stronger attack on preparation

In the sharp one-late-pair geometry let $x_i$ be the five bits and supply

$$
P_h(x)=2^{-5}\left[1+h(-1)^{\sum x_i}\right],\qquad |h|\le1 .
$$

Every proper marginal is uniform. A late apex can use its own bit and the three timely bits to infer the other apex's bit with probability $(1+|h|)/2$. Both apexes win together on the more likely parity. Even the full observed distribution can be **exactly uniform** if a fair hidden label selects h=±1 independently each round and is shared with the stations. Conditional success is then one. This attack violates the fresh-choice premise without any superluminal process. It defeats any test relying on the recorded input histogram alone. In the restricted family without the side label, the 17/24 nominal size exceeds .05 once $|h|>.0425442$. Use the guessing bound conditional on accessible side information, including previous trials. If that bound is .51 and an independent campaign-level audit can fail with probability at most .01, the union bound is .04963. No audit of actual equipment is assumed here.

A failure of the flat-lab inequality would require checking synchronization, geometry, hidden input correlations and readout locality before interpreting it as new physics. Curved backgrounds, more dimensions, and different causal dynamics are distinct alternatives. This test presupposes clocks and rulers, so a successful separation from this restricted metric alone would still leave both origin questions open.
