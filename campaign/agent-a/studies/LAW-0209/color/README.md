# Full color flux and the cost of six independent paths

**Certified under the stated operator reduction.** At Δ=16 each unwanted corner of the periodic box gives at most 1/40000 low-frequency weight in a specified colorless mirror probe. A neutral mixed color probe gives less than 1/8000 for every twist. These are upper bounds on particular matrix elements. A nearly invisible pole defeats the inference of a mirror gap.

**Certified on the recorded orders.** Six independent path registers can reach a common sink from the original source using only causal covers on all 4+128 histories. One transmission slot per cover reaches 127 of 128 held-out histories. Uniform capacity two is necessary and sufficient for the full panel with the specified path resource. No new event or non-cover hop is used.

[Plan](plan.md) · [Extension](extension.md) · [Lean](Mirror.lean) · [Z3](bounds.log) · [Flux](flux.log) · [Flow and cut witnesses](flow.log) · [Shared path audit](remaining.log) · [Slots](slots.log)

## A physical spectral test at full flux

Keep the [LAW-0208 lattice](../../LAW-0208/color/README.md), three periodic axes of side four, continuous time, energies in aH, unit hopping, Δ=16, Spin(10) Casimir mirror and its odd counterterm control. Use the actual clock C=diag(1,ω,ω²) with ω=exp(2πi/3), cyclic shift S, identity in z and conjugates on antitriplets. The plaquette is ωI. On the fixed orbit of these links, matter vectors invariant under the center stabilizer give the physical Gauss space. A center-neutral operator in this frame extends equivariantly over the orbit. We supply this frame and omit electric dynamics. The true 6Y twist is an external control, not an additional Gauss projection.

Write the one-body visible and mirror blocks as K and −K, with mixing W. For directed hops T, K=Σσᵢ(Tᵢ−Tᵢ†)/(2i) and W=Σ[1−(Tᵢ+Tᵢ†)/2]. All additional interactions use d alone. For a normalized visible spinor f the exact identity is

    [H,c(f)]=−c(Kf)−d(Wf).

Choose a physical ground Ω in either parity. For any even physical operator O let μ(O) be the sum of squared norms from OΩ and O†Ω projected on excitation energies below ε=.01, including degeneracies. Between energy eigenstates the commutator is the energy difference times the matrix element. Therefore μ([H,O])≤ε²⟨{O,O†}⟩. This needs neither a complementary gap nor a quasiparticle approximation.

### Color singlets

At zero twist and a momentum with j>0 components equal to π and the rest zero, K vanishes and W=2j on the colorless labels. Use the exactly free Nᶜ Majorana B=a+a† at momentum zero, as in LAW-0207. It commutes with H and squares to one. Take O=B c(f). Then {O,O†}=1 and [H,O]=−2j B d(f). Thus the parity-even mirror reading obeys

    μ(B d(f)) ≤ .01²/(2j)².

This gives upper bounds .000025 at three corners, .00000625 at three and .00000278 at one. At the origin W=0 and the argument is silent. An operation changing an external global charge needs a source. These statements concern the spectral measures, without assuming such a source is available.

### Color triplets

Single colored fields cannot be used in the same way. Choose K eigenvectors f,g for the two Q labels with identical spin-color wavefunctions at the same momentum. Their 6Y and eigenvalue agree at all twists. The neutral O=c(f)†c(g) has {O,O†}≤1 since only single occupancies of these two modes contribute. Its kinetic terms cancel. The normalized mixed probe is

    D=[d(Wf)†c(g)−c(f)†d(Wg)] / √(‖Wf‖²+‖Wg‖²).

The numerator is [H,O]. The denominator normalizes the coefficients, with no renormalization by state-dependent total intensity.

For phases x,y including twist let A=(xC+C†/x+yS+S†/y)/2. [Exact Laurent algebra](flux.py) gives

    8 det(tI−A)=8t³−12t−x³−x⁻³−y³−y⁻³.

The last four terms have magnitude at most four. Thus every eigenvalue is below 1.367 by [Z3](bounds.py), and W≥2I−A>.633 I for all momenta. Consequently μ(D)<1/8000 uniformly. The sharper periodic corner limits appear in [the log](flux.log). The same hopping bound holds in the conjugate representation. The two-copy cancellation uses an actual same-charge doublet. The result controls neither the sum instead of the difference in D nor arbitrary multibody mirror probes. A total derivative can be a particularly poor probe of a slow mode.

### Why the gap still needs a test

**Adversarial control.** At a colorless corner replace the mirror interaction by an auxiliary orbital with the one-body matrix in c,d,auxiliary order

    [[0,w,0],[w,0,16],[0,16,m]],  w=2j.

At m=0 the isolated mirror has poles ±16 with equal weights as in the counterterm calibration. The coupled zero vector (16,0,−w) is invisible in d. At m=.001 the [exact characteristic intervals](flux.log) put the new poles between .000015 and .000124 with positive d weights below 4×10⁻¹⁰. The latter detuning changes the isolated calibration. This rival spends an extra field and tests the inference only. No calculation here certifies a many-body gap of the original Hamiltonian. The earlier weak-flux conditional compensation, full-flux ninefold condition, strong-coupling unwanted visible modes, 66/68 thresholds and anomaly alternatives remain. [Replayed representation checks](heritage.log) retain both mixed failures. A sharper discriminator would measure a non-derivative mirror transition and a visible transition on the same state.

## Six causal paths with finite transmission capacity

Use the exact original four-dimensional Poisson samples, masks and first sorted event 0. A cover is an ordered pair with no intermediate event. Keep one common sink and six separate path carriers. First give every cover one slot over the entire run. [Graph verifier](flow.py) confirms all prior two-hop availability counts and supplies six explicit paths on those successes. On the remaining histories it tries every reachable non-neighbor sink. A direct cover has only one path by definition. Splitting vertices into entrance and exit tests internal vertex capacity. A separate calculation bounds edge capacity. For each result an independent verifier checks the directed paths, disjointness and loss of reachability after removing an equal-sized cut.

| n=128, seed label | Best two-hop count | Maximum disjoint count, vertices and edges | Chosen sink for six |
|---|---:|---:|---:|
| 12015 | 2 | 4 | 104 after the extension |
| 12019 | 5 | 7 | 127 |
| 12021 | 4 | 6 | 117 |
| 12028 | 5 | 9 | 118 |

The 124 earlier held-out successes and all four originals remain. Arbitrary-length disjoint paths reach 127/128. **After this failure**, [enumeration](remaining.py) finds up to 19 distinct paths in 12015, despite the cut of four. For sink 104 take

    (0,20,104), (0,34,104), (0,6,18,104),
    (0,6,39,104), (0,11,50,104), (0,11,59,104).

Give covers 0→6 and 0→11 two distinguishable carrier slots each. Every other used edge needs one. The final six edges are distinct. Given any shared initial transports the terminal phases can set all six path products independently. Equivalently the incidence matrix on those edge columns is the identity modulo three. The cut forbids one-slot independent transmissions to every sink in this history. It does not bound the number of algebraic paths or forbid multicasting classical data under a different resource model.

### One finite carrier implementation

Supply six separately addressed channels with coherent memory and a preloaded route map. For each required hop use a one-excitation block with diagonal 2h and off-diagonal hU,hU† for the directed color transport U. Squaring the off-diagonal part gives h²I. A pulse of duration π/(2h) transfers the excitation exactly up to a known phase. Six bare excitations cost 12h. Use at most three synchronous hop rounds, storing early arrivals with their known idle phases compensated. Controls, path preparation, simultaneous channels, lossless buffers, pulse timing and switching work are inputs. This realizes the graph as an addressed simulation, without deriving the time available along a physical cover. The [slot ledger](slots.py) gives 124 held-out cases with 12 carrier hops, two with 14, one with 16 and one with 18.

For the six buffered registers use the LAW-0208 star pulse with K=6 or 9, hτ=.25±1%, at most 12 attempts, and budget up to 72h in freshly prepared excitations. [Arb](slots.log) bounds timeout by .009001 or .000655. Geometric availability is not guaranteed detector success. The earlier k-path contest is retained separately. Choosing exactly six paths changes the ensemble and requires a prior order map.

A registration made at the sink cannot change earlier link transports. For the conditional action, first buffer the path products using the transmitted reference phases. After choosing the winner, apply independent terminal register corrections so each losing product equals the winning product times a fresh center element, with relative weights (30,1,1). This uses known calibrated transports or their classical phase labels, a uniform initial winning product, and additional controlled phase gates. It implements the earlier conditional output law and does not measure a pre-existing vacuum flux.

The common winner rule gives pair mean 435/512 or 667/768 after doubling path 1's amplitude. The six-path to two-triplet ratio is 3712/3721 or 464/465 and returns to one at fixed winner. Shared initial links do not alter the conditional law because all terminal edges are unique. The old equal-perimeter argument requires equal path lengths and no shared edge in the measured pair. In the rescue case paths 1,2 satisfy that condition. For unequal paths a link-loss perimeter rival needs separate calibration. The symmetric many-face rival can still reproduce the hidden winner. No binding energy or confinement is established.

Lean proves scalar commutator, cancellation and cut arithmetic. Exact graph certificates, matrix identities and solver or interval bounds support the finite results. The Hilbert-space and ideal transport reductions are analytical. Time and distance are external in the field model. The routing test uses ordered records with supplied control time, capacity and orientation. A fundamental metric remains possible. Run `bash replay.sh` under the parent toolchain.
