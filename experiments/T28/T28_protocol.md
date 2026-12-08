# T28 · A clock carried by two rails of a local dependency graph

Freeze before calibration, path predictions and all held-out circuit scores. Each vertex consumes two complex incoming amplitudes (R,L), applies a unitary C(θ) with diagonal cos θ and off-diagonal −i sin θ, then passes R to the right neighboring successor and L to the left. Distinct contributions that arrive on the same rail add coherently. The Fourier convention gives the subsequent shift diag(e^(−ik),e^(ik)). Blank vertices have θ=0. The two principal materials A and B have θ=0.10 and 0.20 radians. Dedicated splitter H and mirror M controls have θ=π/4 and π/2. The graph, the two rail orientations, bare unitary form, phase convention common to the wires, and the wiring corresponding to one step in space per dependency layer are supplied.

## Local calibration and observable

Perform separate one-vertex tomography at each material including blank/splitter/mirror. Inject R or L alone. Interfere each selected output amplitude a with a known bypass reference of amplitude 1 or i in two equal interferometer arms. The output probabilities |reference±a|²/4 give Re a and Im a by taking the plus-minus contrast. This fixes each transmission and turn phase relative to an external local phase standard. Choose the branch 0≤θ≤π/2 and extract cosine from mean real diagonal and sine from minus mean imaginary off-diagonal. A localized R input just after an isolated collision and before the shift gives p_L=sin²θ and signed Q=−2 Im(L conj(R))=2 cos θ sin θ. Record all calibration outputs and reconstructed amplitudes. The finite-network forecast only receives the measured matrices and the network specification. Freeze and hash all predicted detector amplitudes, probabilities and conditional material quantities, the classical comparator and calibration before the independent local-event and layer-matrix evaluators run.

For local detector spinor ψ=(R,L), P=|R|²+|L|², raw signed y=−2 Im(L conj(R)), X=2 Re(L conj(R))/P, Q=y/P and Z=(|R|²−|L|²)/P. The relative phase arg(L conj(R)) is defined only when both component amplitudes are nonzero. Preserve raw complex amplitudes, both components' intensities and raw coherence. Treat P<10⁻²⁴ as a numerically dark detector. Leave its conditional readings empty. Omit phase when |L conj(R)|<10⁻¹⁴. A local spin record (Z,Q) measures the rotation angle in the homogeneous zero-momentum specimen with known initial state; wrapped phases do not supply an absolute tick count without a branch or a record of previous turns.

## Fixed bank

For interval networks launch localized R at x=0, L=0. The finite diamond contains vertices at d=0,…,D−1 and x=−d,−d+2,…,d; absent boundary parents supply zero messages. Read both rails at depth D. For periodic rings use five sites x=0,…,4 and uniform R=1/√5, L=0 at all launch positions; all shifts wrap periodically. Depth and position label the supplied graph and synchronous benchmark. The asynchronous executor gets vertex identifiers, local matrices, incoming messages and output links.

| Case | Shape | Rule |
|---|---|---|
| one_A | interval D=1 | Every vertex A |
| one_B | interval D=1 | Every vertex B |
| light | interval D=9 | Every vertex blank |
| mass_A | interval D=9 | Every vertex A |
| mass_B | interval D=9 | Every vertex B |
| rest_A | five-site ring D=7 | All A, homogeneous initial state |
| rest_B | five-site ring D=7 | All B, homogeneous initial state |
| placement_AB | interval D=2 | Origin A; at d=1 put A on the left, B on the right |
| placement_BA | interval D=2 | Origin A; put B on the left, A on the right |
| patterned | interval D=10 | At every vertex put B if (d+(x+d)/2) mod 3=0, otherwise A |
| dark_interferometer | interval D=3 | d=0 H, d=1 both M, d=2 center H, all other vertices blank |

## Competing rules and checks

1. Predict the complex rail amplitudes by adding the products from every directed history. Predict the classical competitor by adding products of the same measured transition probabilities; it is exact on each one-vertex specimen. A separate rule sees just the number of A and B vertices in each layer. For the placement pair predict the mean of the two possible orientations, as if orientation were ignored; any function of that count record gives the same prediction for both. Prespecify rightmost P(x=2) splitting by >0.02 between the two placements; every count-only predictor has worst error at least half that split.
2. Both homogeneous ring specimens must agree at each site with Q=sin(2Dθ) and Z=cos(2Dθ), to 10⁻¹¹, with P=1/5. Light must arrive at x=9 with P>1−10⁻¹²; each massive localized case must send >0.04 of the norm away from x=9 and follow the history forecast, including signed conditional Q on bright detectors. Require at least one bright patterned detector with P>0.02 and |Q|>0.05. Require one massive or patterned classical detector probability miss >0.01, plus the independent dark control.
3. With the two mirrors, ideal cancellation makes x=−1 dark (P<10⁻²⁴), x=+1 bright (P>1−10⁻¹²). The incoherent predictor must give the dark port probability one half to 10⁻¹¹. Preserve all frozen threshold misses.
4. Build a message-passing evaluator that fires a vertex exactly once after both parent amplitudes have arrived. No simulator time, global step or event depth may enter the firing rule. Compare FIFO, LIFO, seeded random (271828), and independently relabeled seeded random (314159 vertex-label shuffle, 161803 delivery shuffle). Use zero boundary messages even for physically zero amplitude. Every scheduler must exhaust messages, evaluate every declared vertex exactly once, and reproduce amplitudes, local probabilities and raw coherences to 10⁻¹¹, and defined conditional Q/X/Z to 10⁻⁹. Check norm to 10⁻¹¹ and require some actual firing orders to differ.
5. Independently evolve explicit synchronous position × rail vectors with block-local coins and a shift using integer event depth. Compare all final amplitudes and norm to 10⁻¹¹. Compare scattering on R and L and phase-standard calibration recovery to 10⁻¹¹. Save run-level checks, exit data, scheduling trace and independent layer evidence. Report means and signed values from simulated ensembles. A common depth exists in the input wiring; successful asynchronous execution is not a derivation of the diamond graph, its spatial scale, the unitary, ℏ, or a continuum metric.
