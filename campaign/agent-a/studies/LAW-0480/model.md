# When an open but empty path makes a difference

A pair fringe is usually treated as a property of the two beams and their fixed apparatus. If an extra path is available but sends arbitrarily little light, does the same pair keep its fringe? The proposed answer was **no**. The large version fails the data test. The distinction between availability and population remains experimentally useful.

## A local comparison rule

Let an idealized junction receive a physical record from each open arm. The records must arrive within its past light cone before mixing. The relevant count n is the number of separately gated input ports connected to this device, including a live port with negligible amplitude. Relabelling an unresolved beam as two mathematical paths does not change n. A new hardware comparator would. The definition of that physical decomposition is an input and a weakness of any universal interpretation.

The first two ports establish a phase comparison. Each additional live record requires a new comparison round. In each round every active path i couples to its own independent two-state reference with unbiased sign $Z_i=\pm1$. For number operators $N_i$ take
$$
 U=\exp\left(i\theta\sum_i N_i Z_i\right),\qquad
 \theta=\frac{e^2 Z_0}{2\hbar}=2\pi\alpha .
$$
The new postulate is the magnitude of a phase action acquired even by a neutral optical excitation. One motivation for the units is a comparison pulse carrying integrated charge e through a bidirectional impedance $Z_0/2$. With $\int Vdt=eZ_0/2$, a second charge e would acquire the indicated action. **The universal transfer of this action to a photon number is conjectural.** Neither electrodynamics nor the counted histories require it. No charge is assigned to the photon. There is no derivation of the fine-structure constant. Using the vacuum impedance for the device is itself a falsifiable choice.

Start from an unsubtracted input coherence matrix J, filter with the mask projector, keep the lost intensity in the blocked channels, and apply $m=\max(n-2,0)$ fresh rounds before the fixed linear combiner. Average over signs or trace out the reference qubits. On the single-excitation block,
$$
 \Phi_n(J)=r^m J+(1-r^m)\operatorname{diag} J,\qquad
 r=|\langle e^{i\theta Z}\rangle|^2=\cos^2\theta .
$$
The same rule holds for the normally ordered first coherence matrix of a many-photon beam since a phase shift just rotates each annihilation operator. This transfer to laser power is part of the locked hypothesis. The law is completely positive, linear and population preserving for each mask. It commutes with the free mode energy. Degenerate references need no energy splitting. Photon recoil, gate drive, losses and preparation or resetting of the sign registers still belong to the apparatus. The spin, gravitational and vacuum sectors have no new source equation.

There is a physical obstruction to a setting-blind vacuum reading. A channel acting as the identity on every pair of modes already fixes every matrix unit by linearity. Inferring n instead from exact amplitude support makes the rule discontinuous as a third amplitude tends to zero and ill-defined across preparation ensembles. A flag restricted to the past of the junction avoids that prescription. An ordinary programmed controller can do the same thing. **We vary the fixed optical transfer, while retaining the Born readout.** A nonzero result could not by itself establish a modified probability axiom.

## From three paths to arbitrarily many

Let $B_{ij}=I_{ij}-I_i-I_j+I_\emptyset$ be a pair fringe with a common incident normalization. Write $p_i=I_i-I_\emptyset$. With no instrument drift the reading for a subset S is
$$
 I_S=I_\emptyset+\sum_{i\in S}p_i+r^{(|S|-2)_+}\sum_{i<j\in S} B_{ij}.
$$
For a set T of size $n\ge3$ take the alternating sum over its subsets and divide by the sum of absolute pair fringes, requiring a resolved denominator. The background and singleton terms vanish. Each surviving pair occurs with j other arms in $\binom{n-2}{j}$ terms. Hence
$$
 \kappa_T=\frac{\sum_{S\subseteq T}(-1)^{n-|S|}I_S}{\sum_{i<j\in T}|B_{ij}|}
 =b_T(r-1)^{n-2},\qquad
 b_T=\frac{\sum_{i<j\in T} B_{ij}}{\sum_{i<j\in T}|B_{ij}|}.
$$
Any number of unequal constructive pair visibilities gives $b_T=1$. At other phases the sign can reverse. The detector is always read at the same output. Summing a complete lossless set of outputs cancels interference and erases this test. Common phase kicks on every arm give no loss. Independent kicks yield $1-r=0.00210080643$. [Formal binomial identity](Work.lean) · [Direct mask checks](checks.py).

### If the comparison fluctuates

An exploratory alternative allows a latent survival r drawn once per block, independent of mask, beam and baseline calibration. Conditional on r the rounds are independent. This is an extendible statistical model, considerably more restrictive than arbitrary shutter noise. Under identical source and phase weighting the normalized constructive hierarchy becomes a Hausdorff moment sequence
$$
 M_k=(-1)^k\kappa_{k+2}=E[\eta^k],\quad \eta=1-r\in[0,1],\qquad M_0=1 .
$$
Any mixed finite difference satisfies $(-1)^j\Delta^j M_k=E[\eta^k(1-\eta)^j]\ge0$. If $a=-\kappa_3$, $b=\kappa_4$, $c=-\kappa_5$, the first nontrivial joint region is
$$
 0\le a\le1,\quad a^2\le b\le a,\quad
 b^2/a\le c\le b-(a-b)^2/(1-a).
$$
Take continuous endpoint laws at 0 and 1. The last bounds follow by Cauchy–Schwarz with weights η and $1-\eta$. Both are sharp. Put mass $a^2/b$ at $b/a$ and the rest at zero for the lower bound. For the upper bound apply that construction to $1-\eta$. Mixing the two laws fills the interval while holding the lower moments fixed. A constant kick sits at $b=a^2,c=a^3$. A rare complete loss of contrast has $a=b=c$. In particular a genuine zero of the third contrast forces **all** higher contrasts to vanish in this class. The converse fails for unrestricted quantum instruments. This is an application of classical moment theory, not a claim to have invented it. The fourth- and fifth-order summaries have insufficient precision and unknown mutual covariance for a joint noise-law conclusion.

## Which rivals can be distinguished?

An ordinary per-arm Gaussian fluctuation of variance $-(n-2)\log r$ reproduces every first-order interference record. An ordinary binary controller reproduces the entire unitary. At equal prior on η the matched likelihood ratio and Bayes factor are exactly one. Even a controller lacking a global count can mimic the calibrated hierarchy under a specific visibility cost. The [independent Gram construction](attack.md) proves that for N input arms and separately verified pair attenuation by each spectator, independent population-preserving channel factors require
$$
 \left(\prod_{i<j}p_{ij}^{\rm vis}\right)^{1/\binom{N}{2}}\le
 \frac{1+(N-2)r}{N-1}.
$$
Here $p_{ij}^{\rm vis}$ refers to absolute pair coherence retention, not the path intensities above. A constructive equality example reproduces every normalized contrast. With five ports the minimum absolute deficit is 0.15756%. Pair normalization hides it. This result concerns individually tagged pairs and cannot be inferred from the published average alone.

## Proposed laboratory experiment

Use three independently gated inputs and a reference monitor before and after a recombiner. Inject a phase tag on each bright arm. Keep the third arm dark using source attenuation while independently randomizing its local availability flag. Compare with an actual blocked arm and with equal thermal and electrical sham loads. Randomize the flag delay across the light-travel boundary using an independently surveyed line. Measure the response **before** a causal flag could arrive as a veto. Never condition on successful detection in the full interferometer. Include dark counts, failed gates and all output ports.

Verify each complex pair fringe by phase cycling within the triple. Change source flux, temperatures, delay, detector technology and mask ordering independently. Keep a second, fully isolated combiner with identical light and different controller wiring as a control. Use balanced optical powers and an independent brightness monitor to test absolute coherence. Isolate phase noise by simultaneous pilot tones. Varying the shutter alone does not achieve that isolation.

For a phase harmonic q carried by a path-entangled q-photon packet sharing each kick, the binary prediction is $\cos^{2(n-2)}(q\theta)$ versus $r^{q^2(n-2)}$ for Gaussian noise. With three arms and q=8 the frozen values are .87138 and .87407. These are **diagnostic injections** for two noise laws. The optical data already disfavor the proposed universal kick. A genuine common-packet interpretation must demonstrate that the photons share a kick, and a classical binary controller is still a rival. A new test should instead measure harmonics conditional on a separately resolved first-order loss. No time, length or action unit emerges by this procedure.
