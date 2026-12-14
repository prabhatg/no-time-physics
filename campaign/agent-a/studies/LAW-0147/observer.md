# Can the observer predict from local records?

**Yes, conditionally.** In the specified scattering instrument the observer can commit a probability for the first retained mark after arming. The forecast survives a variable number of unobserved returns. Calibration alone cannot guarantee the instrument, the preparation or independence. No elapsed interval is forecast. This exploratory proposal is a consistency test of a unified model and an apparatus, with no measured data.

## How one spectrum gives three responses

Work in an unbroken, weakly coupled, four-dimensional supersymmetric trinification window with only the stated charged spectrum. Put $p=(l,q,c)$ for extra L, Q, Qc pairs. The three net families cancel the vector contribution in the one-loop coefficient. Each bifundamental chiral copy gives Dynkin index $3/2$ at each node it touches. With $16\pi^2\, dg_i/d\log\mu=b_i g_i^3$ this yields
$$b=(3(q+c),3(l+q),3(l+c)),\qquad w_i=b_i+9.$$
The index rule is standard [one-loop SUSY running](https://arxiv.org/pdf/1101.4358#page=3). Each inverse formula is a signed sum, for example $6l=b_L+b_R-b_C$. The [enumeration](observer.log) checks all 175 ordered spectra. Relative running loses a common shift.

Define an ideal probe with equal incoherent exposure to one equally normalized generator per node. Count inclusive free chiral matter cuts only. A current creates a particle and antiparticle with amplitude proportional to the generator matrix. Summing squared amplitudes gives $\mathrm{tr}\,T^\dagger T$ times a common kinematic factor for the same massless scalar and Weyl content. Normalize external couplings, energy, phase space and efficiencies independently. Then the accepted mark has
$$r=P(C\mid\text{retained})=\frac{w_C}{W},\qquad W=\sum_i w_i=27+6(l+q+c).$$
This is an ideal external-current limit. It assumes a physical source and analyzer for the node label, with dressed source, recoil and compensating charge included. A bare colored current is not a gauge-invariant detector. A lab design realizing these cuts, including subtraction of gauge radiation, remains open. No relative gain is fitted to the target.

The visible radiation bath of the same content has $9+2(l+q+c)$ chiral copies of size nine and 24 vectors. A massless supermultiplet per component contributes $2+(7/8)2=15/4$ by [relativistic thermal counting](https://pdg.lbl.gov/1998/bigbangrppbook.pdf). Thus
$$4g_*^{\rm vis}=15(24+3W),\qquad 4r(g_*^{\rm vis}-90)=45(b_C+9).$$
Here $g_*^{\rm vis}$ excludes singlets, gravitational and hidden sectors. A common temperature and negligible chemical potentials and interactions are required. With GR supplied, $\rho_{\rm vis}=\pi^2 g_*^{\rm vis}T^4/30$ contributes to $H^2=8\pi G\rho_{\rm total}/3$ in flat FLRW. Neither expansion nor a gravitational scale is derived. All probes need an overlapping window well above light masses, soft breaking and confinement, below lifted thresholds and compactification. A very small deformation may leave no such window.

|Case|Pairs|Absolute b in C,L,R|r|Visible $g_*$|
|---|---|---|---:|---:|
|Undeformed|6,4,4|24,30,30|11/37|5355/4|
|Full-rank diagonal family|4,4,4|24,24,24|1/3|4815/4|
|0111 pure 16|6,3,3|18,27,27|3/11|4815/4|
|0111 joint|4,3,3|18,21,21|9/29|4275/4|
|Three net families alone|0,0,0|0,0,0|1/3|1575/4|

Pure and diagonal have equal heat content. Pure and joint have equal absolute color running. Neither comparison alone determines the full spectrum.

## A one-use local forecast

Supply two labelled calibration records, l from independently resolved thresholds and $b_L$ from a dimensionless coupling difference at two energy ratios. Idealize these discrete values as exactly classified. Preparation of those records, the energy standards and the field theory are supplied. Under $q=c$ infer $b_R=b_L$ and $b_C=2b_L-6l$. A finite lookup on (6,27) or (4,21) sets a blank two-bit register by XOR to code 1 or 2. Other inputs flag abstention. A separate arming carrier is released downstream only after the write. An orthogonal latch holds the forecast apart from the target. The register stores a code for a rational number. It does not contain a real-valued clock. The apparatus requires blank memory, energy deposition and prepared carriers. The target apparatus must have no advance influence on this write.

Use a two-state internal system. A returning carrier with no new record applies the unnormalized operator
$$N=\begin{pmatrix}0&1/2\\3/4&0\end{pmatrix},\quad D=I-N^\dagger N.$$
Three mutually exclusive outgoing flags C, other and loss have effects $3rD/4,3(1-r)D/4,D/4$. Together with $N^\dagger N$ they sum to I. Taking positive square roots and orthogonal output ports gives an isometry, extendible to a unitary. This instrument represents independent equal-efficiency marking of a successful cut drawn from the weights above. It assumes the ratio is unchanged on each return. It does not derive that detector property from the compactification.

For any effect A the eventual first-event effect is
$$F(A)=\sum_{j\ge0}(N^\dagger)^j A N^j=(A+N^\dagger A N)/(1-9/64),$$
since $N^2=3I/8$. Thus $F(D)=I$. For every initial state the conditional forecast is r. More generally, with transient no-record map $\Phi(A)=N^\dagger A N$, a ratio r on all reachable states with nonzero hit probability holds iff $F(A_C-rA_{\rm hit})$ annihilates their linear span under the trace pairing. For a spanning family $F=(I-\Phi)^{-1}$ is invertible, so immediate proportionality is necessary too. For arbitrary histories immediate proportionality on every occupied branch suffices by summation. These statements concern first arrival and survive random delays that preserve the mark rule. They need no synchronized stop or equal number of returns.

|Per valid armed preparation|Pure|Joint|
|---|---:|---:|
|Retained|3/4|3/4|
|Correct if forced to guess other|6/11|15/29|
|Error if forced to guess other|9/44|27/116|
|Unrecorded loss|1/4|1/4|
|Revoked in the one-use model|0|0|
|Pending after 2k internal returns|$(9/64)^k$|$(9/64)^k$|

Rows for correctness, error and loss are eventual, with limiting pending probability zero. Score probabilities by squared error on retained events, expected $r(1-r)$ and excess $(r'-r)^2$ for a rival prediction $r'$. A guessed majority is a different score. Silence is never a loss signal for the observer. A separate monitored dump is needed to audit loss. Counting internal returns here bounds unresolved histories in the theory. It is not an observer input.

Energy-degenerate internal labels and equal total energy outgoing channels allow energy conservation in the isometry. Physical scattering must balance energy, momentum and charge including the source, analyzer and dump. Reversal with all outgoing modes restored can erase a record. No perpetual irreversible write in a closed finite reversible system is assumed. Reset, temperature, a fresh supply and finite latch lifetime cost resources. Spacing changes are harmless only if they preserve the instrument. Overlap, unresolved coincidence, a gate at a chosen time or a last-snapshot rule can change the denominator. No long-time memory stability or autonomous production of calibrators is established.

## What defeats the forecast

* A persistent hidden mark with identical single-trial marginals gives conditional probabilities 1 and 0. Even all two-trial checks can pass. Draw independent uniform residues X,Y modulo 11, mark values below 3, and use X,Y,X+Y modulo 11 for three launches. Every pair is independent by bijectivity. After two C marks the third has probability 6/9. The analogous 9 of 29 law gives 5/9. The marks may use degenerate labels and independent loss flags. Triple data distinguish this rival. Longer parity constraints defeat any fixed finite independence test.
* Match the same mixed-state calibration and the same return operator. For conditional eventual effect E set $A=E-N^\dagger E N$ and use immediate effects $3A/4,3(D-A)/4,D/4$. The proposed diagonal E starting at 1/10 fails positivity. The diagonal (5/22,7/22) works for pure 16. More sharply, the calibration fixes only $\mathrm{tr}\,E=2r$. Positivity bounds any conditional probability to $[0,2r]$. Let $v=(\sqrt3,\sqrt2)/\sqrt5$. Since $N^\dagger v=\sqrt{3/8}\,v$, $E=2rvv^\dagger$ attains **both endpoints**. [Exact positivity checks](observer.py) give positive determinants for D−A in both cases. The pure range is [0,6/11] and the joint range is [0,18/29]. Tomography on four spanning preparations can reject a fixed detector rival. It cannot exclude hidden history.
* With relative C gain g, odds become $g\,r/(1-r)$. Doubling g changes pure to 3/7. With independently uncertain gains in $[1-e,1+e]$, the two predicted intervals are disjoint iff $5(1+e)<6(1-e)$, or **e below 1/11**. At equality both allow odds 9/22. This worst-case threshold assumes exact theory and no sampling error. A common known gain cancels in an odds ratio. A common misclassification of both calibration records need not cancel.

This is a model of prediction without an external time reading. Causal order, scattering, quantum probabilities, temperature and boundary conditions remain supplied. The strongest test would infer the spectrum independently, randomize the preparation and gain, and compare first retained marks **conditioned on prior records** with the same energy and audited loss. There is no physical trial here.
