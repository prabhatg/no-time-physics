# A stationary loop can look like an ordered path

[Decision record](circuit-gate.md) · [Calculation with inputs](circuit.py) · [Numerical record](circuit.log)

**Independent challenge.** The lead supplied the three-mode flux hypothesis and requested a real-data control. The equations and digitization below were done separately. I knew that reversing a pump phase had reversed circulation before recording the comparison. The measurement is a test of an oriented response. A time-independent matrix in a rotating frame accounts for the large directional signal without assigning an order to intermediate hops.

## Three-port model

Use ports a, b, c in that order. Columns are inputs. $P_{ij}=|S_{ij}|^2$ is output-i photon flux per incident j photon flux, with rejected and lost probes included in the denominator. Let $k_i$ be the total linewidth in frequency units, $d_i$ the corresponding detuning, $\eta_i$ the externally coupled fraction and $E=\operatorname{diag}(\sqrt{\eta_i})$. In a phase convention with two couplings fixed, set

$$
L=\begin{pmatrix}
D_a&-xe^{i\theta}&z\\
xe^{-i\theta}&D_b&-y\\
-z&y&D_c
\end{pmatrix},\quad D_i=1-2i d_i/k_i,\qquad
S=I-2 E L^{-1}E .
$$

This follows from linear input-output theory with mode equation containing the amplitude decay $\kappa_i/2$, $\kappa_i=2\pi k_i$. The Hermitian coupling on edge ij has magnitude $x_{ij}\sqrt{\kappa_i\kappa_j}/2$, with $x_{ab},x_{bc},x_{ca}=x,y,z$. Its phase times i sets the normalized off-diagonal entry. The signal Hamiltonian has only conversion terms. For $\eta_i=1$ this gives a unitary S, since $L+L^\dagger=2I$. In the laboratory the carrier frequencies differ. Photon-number conversion can conserve flux while the pumps supply or absorb the energy difference.

The ab cofactor numerator for $L^{-1}$ is $x e^{i\theta} D_c+yz$. The reverse numerator is $-x e^{-i\theta}D_c+yz$. Therefore

$$
P_{ab}-P_{ba}=\frac{16\eta_a\eta_b xyz\cos\theta}{|\det L|^2},
$$

and similarly around the triangle. Each numerator contains a direct term and an indirect term. Neither a first arrival nor an ordered list of occupied sites is required. A two-port lossless device cannot show such a difference in transfer probabilities. A third outgoing port matters. Unit local rephasings leave the powers invariant. Conjugating all hopping phases transposes S up to port phases. In this convention $\theta\mapsto\pi-\theta$ needs an extra rephasing $\operatorname{diag}(-1,-1,1)$ to transpose the complex matrix exactly. A naive comparison without that rephasing failed. The probability transpose is exact. Relabeling the whole device, source and detector preserves the corresponding experimental reading. Swapping the receiver labels alone changes the experiment.

For a single active edge at resonance and ideal loading,

$$C=4x^2/(1+x^2)^2,\qquad x=\sqrt C/(1+\sqrt{1-C})\quad\text{or its reciprocal}.$$

Thus the pair powers leave eight possible coupling triples and do not identify the loop phase. The reciprocal rival $\theta=\pi/2$ has a Hermitian hopping graph that can be made real by rephasing. It predicts equal transfers and approximately .424, .427, .433 on the three pairs on the lower branches. Taking $\theta=0$ or π instead reverses circulation with unchanged single-pair magnitudes.

## Laboratory comparison

Use [Sliwa et al., Phys. Rev. X 5, 041020 (2015), Secs. II and III A, Fig. 3](https://doi.org/10.1103/PhysRevX.5.041020), [published PDF](https://rsl.yale.edu/sites/default/files/2024-09/2015_K%20Sliwa_Reconfigurable%20Josephson_PhysRevX.5.041020.15.pdf#page=4). The three mode frequencies in MHz are 9167, 5241, 7174, with linewidths 44, 19, 50. In ab, bc, ca order the pump frequencies in MHz are 3928, 1929.1, 1998.9, and the single-pair conversion coefficients are .97, .98, .99. Frequency closure permits a common rotating frame. The experimental section reports that the authors also fine-tuned the pumps with the full response, and inferred the total phase offset via a reflection minimum. The generator phases were locked to a common 10 MHz rubidium standard. This is **partly calibrated on the target**, not an independent prediction of the absolute phase or direction.

The labels ab, bc, ca below refer to matrix entries favored by the red trace at the center of the published Fig. 3b. The text assigns the positive bias to the a-to-b-to-c convention, whereas the red peak in the ab plot would mean b-to-a under output-first notation. I score the reversal and magnitudes, and leave the absolute phase-to-direction sign unverified. A reversed assignment fits equally well if the phase offset or indexing convention is free. No empirical rejection of that unanchored conjugate rival is claimed.

| On-resonance fraction | All lower coupling roots | All upper roots | Experimental summary |
|---|---:|---:|---:|
| Worst favored transmission | .98349 | .98444 | above .89125 |
| Largest reverse leakage | .01161 | .01162 | below .01413 |
| Largest reflection | .01217 | .01121 | below .10 |
| Pair difference magnitude | .98236 | .98332 | above .87712 |

The summary converts the authors' limits of .5 dB insertion loss and 18.5 dB reverse isolation to nominal photon fractions. Insertion is referenced to single-conversion measurements. Allowing .1 dB additional reference error lowers the forward floor to .87096. The model neglects device-internal losses and hybrid mismatch. The apparatus is operated near saturation in this mode. No claim of a lossless absolute calibration follows.

**Primary test.** The reversal and the .5/.1 contrast thresholds pass. The reciprocal model cannot generate that contrast. Both uniform root choices are compatible with the nominal isolation bound. The six mixed inversions give worst reverse leakage .04157–.04218. They fail that tighter nominal limit under ideal loading and zero detuning even though every branch passes the looser contrast requirement. The separate ±.10 absolute-error check is **unresolved** for favored transmissions. A lower bound of .89125 alone does not guarantee .90, and the plotted absolute scale is insufficiently precise. Reverse powers unambiguously meet the .10 tolerance. Counting the six directions as independent significance tests would ignore shared calibration, unitarity and common pump settings.

### Figure audit and exploratory gain cancellation

For reproduction the script includes my approximate coordinates at the local rejection notches. The published fourth page was rendered at 1224 × 1584 pixels with top-left origin. The 0 to −20 dB scale spans about 53 vertical pixels. In each panel use the median qualifying row in the interval from −6 to +85 pixels relative to the zero line. For red require R>128, G<120, R−G>50 and R−B>50. For blue require R,G<120, B−R>35 and B−G>20. Anti-aliasing, dashed predictions and compression limit precision.

| Entry | Column, zero row | Red depth in pixels | Blue depth in pixels |
|---|---|---:|---:|
| ab | 730, 549 | −.5 | 62.5 |
| bc | 951, 658 | −.5 | 62.5 |
| ca | 520, 766 | −1 | 51 |
| ba | 514, 658 | 67.5 | −.5 |
| cb | 732, 766 | 55.5 | 0 |
| ac | 951, 549 | 48 | −1 |

The slightly negative forward depths would imply apparent fractions above one, so I do not clip them or claim gain. Use ±3 pixels on the favored lines and ±6 on suppressed lines as sensitivity ranges at the chosen columns, not confidence intervals or uncertainty in where the notch lies. The contrast thresholds survive. The columns are selected near separate local optima rather than at one exactly known common detuning.

A ratio that cancels separable, stable input and output gains at the same detuning is

$$
R_{\rm cyc}=\frac{10}{3}\log_{10}\frac{P_{ab}P_{bc}P_{ca}}{P_{ba}P_{cb}P_{ac}}.
$$

Each input and each output appears once in each product. The figure estimates are +21.76 and −22.33 dB with about ±3.40 dB vertical sensitivity, compared with ±24.10 dB for either uniform branch and zero for reciprocity. These are approximate checks, since the gains need not be identical across notch frequencies or different mixer chains. A fixed phase-offset relabeling still reverses this sign.

**Bandwidth stress.** At common detuning 5.5 MHz the all-lower model gives minimum forward .88649, maximum leakage .10134 and maximum reflection .09404. The contiguous full width satisfying 1 dB insertion, 10.5 dB isolation and 10 dB reflection limits jointly is 10.14 MHz, short of the approximately 11 MHz quoted across Fig. 3 and the text. Matching the probe to bare a and applying the pump differences literally gives detunings (0,−2,−5.9) MHz. Then the largest calculated reverse power is .02446, which also misses the nominal bound. Effective pumped centers were not independently supplied in this calculation. The simple model explains the directionality much better than these details.

## What survives

An independently phased conventional frequency-converting router can reproduce the on-resonance direction and magnitude without this internal graph. More strongly, ordinary timed evolution of the actual three coupled modes gives this very scattering matrix over the whole scan. It has identical likelihood for identical records. To challenge the simple reciprocal null in a new run, choose a signed reversed-pair difference using an externally calibrated phase, normalize each observation by incident flux including failed delivery, and measure both biases with interleaved zero-coupling controls. A .877 separation needs combined SE below .201 for 90% normal design power at two-sided .025/12. The existing publication does not supply the full covariance needed for such a likelihood. Sweep detuning and record the complex matrix to challenge the simpler router, accounting for pump work, thermal occupation, generator drift and receiver asymmetry. A record of output direction is already a physical trace. No result here establishes a recoverable chronology after all records disappear.

