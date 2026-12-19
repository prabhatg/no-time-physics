# The field on a spatial cut

## What comes from order

The supplied anchors are a simultaneous antichain on a periodic 1+1 cylinder. Each integer position is displaced uniformly by up to .15. The slab consists of independent Poisson events at density 48 per area in the next 1.5 time units. A witness can see exactly two anchors below it and have at most h earlier slab events. Those two anchors are neighbours if there is any such witness. This is a two-element shadow rule inspired by [Major, Rideout and Surya](https://arxiv.org/abs/0902.0434). We do not use the full nerve construction.

[Lean](Shared.lean) proves symmetry and equivariance under order relabeling with the chosen cut and thickness predicate transported, and invariance of the predecessor cardinality. Given these marked sets, no coordinates enter adjacency. The cut, slab boundary, root, spatial handedness, staggered parity, choice of a cycle topology and edge opening for the heavy test are inputs. A general order need not contain the desired ring. We test neither a dynamical foliation nor a general procedure for mapping quantum states between successive cuts.

[Sampling and evolution](slab.py) · [Host outputs](slab.dat) · [Order witnesses](shadows.txt) · [Detailed statistics](slab.log). Every raw line records n, boost, index, hidden anchor positions and the sequence of hexadecimal anchor masks with predecessor counts. The seed replays all points. No failed host is silently completed. At h=60 all 144 hosts had a single degree-two cycle, matching the hidden circular order. At h=12 none did, with rest mean degrees .417 ± .061 for n=8 and .486 ± .046 for n=12. Without the cap every cycle passed. Thus the graph is sensitive to the thickness choice.

The generator uses a temporal slab bounded in the laboratory frame. With fixed outer boundary use **all** shadow counts for weights, even though h selects adjacency. For adjacent anchors with future counts A,B and shared count I set
$$a_i=2\left[\sqrt{(A+B)/(2\rho)}-\sqrt{I/\rho}\right].$$
The expected individual future area is $T^2$ and overlap $(T-d/2)^2$ in this nonwrapping regime. The common calibration supplies length units. For the two ring sizes, rest host RMS errors against actual edge lengths average .0906 ± .0043 and .0848 ± .0035. Equal edge costs are an additional model.

## Shared staggered Hamiltonian

On a fixed ring solve $L_i-L_{i-1}=n_i-n_{\mathrm{sea},i}$ with $n_{\mathrm{sea},i}=(1-(-1)^i)/2$. Use half filling, a common winding, and the [LAW-0316 number-basis convention](../LAW-0316/schwinger.md). A hop changes exactly one shared electric link and its two endpoint occupations. A matter hop without the flux operator is excluded. The [basis builder](staggered.py) retains the regular-chain implementation of LAW-0316.

$$H=\tfrac12\sum_i a_i(L_i+q)^2 + m_{\rm lat}\sum_i (-1)^i(n_i-n_{\rm sea,i}) -\sum_i \frac{T_i+T_i^*}{2a_i}.$$

For light tests use circumference nominally eight, $m_{\rm lat}=m-\bar a/8$, $e=1$ and $|\mathrm{mean}(L)+q|\le3$. The uniform subtraction comes from [Dempsey et al.](https://arxiv.org/abs/2206.05308). Extending it by the arithmetic mean is our hypothesis. Energies are divided by the realized total length. Condensate is the sea-subtracted mass response at m=q=0. At m=.02 take the **raw** energy difference to q=0. Compare with $\Sigma=e^\gamma/(2\pi^{3/2})$ and leading $m\Sigma(1-\cos 2\pi q)$ [mass perturbation result](https://arxiv.org/abs/hep-th/9609155). This is a finite model diagnostic, not a controlled continuum extrapolation.

| Quantity | Reference | Unit spacing n=8 | Rest slab mean ± SE | Verdict |
|---|---:|---:|---:|---|
| Condensate | .159929 | .161193 | .148258 ± .002677 | Pass |
| Quarter charge | .003199 | .003611 | .012148 ± .002459 | Fail |
| Half charge | .006397 | .006444 | .010640 ± .000552 | Fail |
| Unit charge | 0 | 0 | 0 within 1e−8 | Pass |

Unit periodicity follows from $L\mapsto L-1$ with $q\mapsto q+1$. It is not evidence of dynamical pair production. At boosts 4 and 16 the quarter shifts are .009628 ± .002659 and .010399 ± .003029. The half shifts are .011673 ± .000602 and .011164 ± .000670. The same four point decisions hold. Each size and boost uses 24 independent hosts. Slab counts span 523–635 for eight anchors and 802–935 for twelve. The pairwise order is invariant for the paired null-coordinate rescalings, including the periodic identification. Independent mean contrasts versus rest peak at 1.32 and 2.38 combined SE respectively across the recorded geometry and physical columns. The threshold was six. This checks the sampling and code, not Lorentz covariance of the Hamiltonian.

For heavy sources open the n=12 ring, use bare masses and place an external +1 and −1 at odd separation R. The same field is shifted between the endpoints. Look for the first conditional mean below half. The supplied length is replaced by a count of actual inter-anchor links for this bracket.

| m | R below and above crossing | Rest field means ± SE | Energy differences ± SE |
|---:|---|---|---|
| 1 | 3 to 5 | .95284 ± .00187 to .30284 ± .08189 | 1.44457 ± .02041 to 2.31921 ± .01122 |
| 2 | 7 to 9 | .99191 ± .00040 to .00251 ± .00040 | 3.48633 ± .02320 to 4.22158 ± .00761 |

The same point brackets occur in both moving samples. At boost 4 the m=1, R=5 field is .4051 ± .0867. The crossing is uncertain for individual hosts. These are resolution windows, not error bars on a physical break length. The energy differences are static ground-state quantities. No elapsed decay rates are inferred.

## Why the light rule failed and what the correction fixes

For $s_i=(-1)^i$, write $D_i=L_i-s_i/4$. Then $D_i-D_{i-1}=n_i-1/2$. Replace the electric term by $\sum_i a_i(D_i+q)^2/2$ and use bare m. For uniform a this equals the original prescription plus a constant. Indeed $\sum s_i L_i=\sum s_i(n_i-n_{\rm sea,i})/2$. On a nonuniform ring the original subtraction omits the term $-\sum_i(a_i-\bar a)s_i(L_i+q)/4$, up to field-independent terms. Its effect need not average to zero after minimization.

At m=0, complement every occupation and send $L_i\mapsto-L_i+(s_i-1)/2$. This is an integer transformation and $D_i\mapsto-D_i-1/2$. With $q\mapsto1/2-q$ the field energy is invariant for each edge. A hop becomes the reverse hop of equal weight, and the physical winding cutoff maps to itself. Therefore **the entire massless spectrum at q=0 equals the one at q=1/2 on every even ring with these hopping conventions**, whatever the positive lengths. The coordinate identities are Lean checked. Spectral equivalence follows analytically from the basis permutation. Quarter charge is a fixed point of the reflection and gains no equality to zero.

[Post-score forecast](disorder-plan.md) · [Independent sample](disorder.py) · [Raw data](disorder.dat) · [Statistics](disorder.log). All 48 fresh rest hosts passed, 514–641 slab events, density 48, h=60.

| Prescription | Condensate | Quarter raw | Half raw | Half massless offset |
|---|---:|---:|---:|---:|
| Original | .15008 ± .00191 | .008684 ± .001659 | .010458 ± .000361 | .004306 ± .000403 |
| Centered | .15444 ± .00129 | .007208 ± .001728 | .006174 ± .000052 | 0 |
| Centered, exact lengths | .15632 ± .00088 | .006809 ± .001419 | .006249 ± .000035 | 0 |
| Centered, equalized lengths | .16127 ± .00006 | .003628 ± .000010 | .006447 ± .000010 | 0 |

The paired reduction in absolute half-charge error is .003810 ± .000327. Increasing the cutoff to four changes no reported digits. The centered raw quarter tension still fails. Subtracting the measured massless artifact gives .002929 ± .000029, a different observable. Even exact hidden lengths fail the raw check. The remaining challenge is the interaction between hopping disorder and vacuum response. No attribution to the count estimator alone is supported.

## Where the charge information resides

[Shared.string](Shared.lean) uses the difference of two Gauss configurations. Orient every changed edge by its net change, with its absolute integer change as weight. A nonzero matrix element preserving every Gauss generator, moving one charge x to y and leaving all other charges fixed, obeys the weak divergence identity for every test function. Test the indicator of vertices reachable from x. If y were outside, the outgoing flow would vanish and the net outward sum could not be positive. Thus a directed path is present, possibly accompanied by cycles. This is a support theorem per matrix element. It does not select a unique path or apply unchanged when spectator charges move.

For a specified tag, tracing out the electric field **and all other matter** gives zero bare off-diagonal element at distinct positions. In the extended occupation and flux basis the rest labels determine the tag by Gauss. [Shared.orthogonal](Shared.lean) proves the disjoint-support sum. The tag alone is not a gauge-invariant phase detector. If the other charge distribution is fixed, the flux sectors themselves are disjoint. With mobile spectators the field alone need not identify the tag. Different routes ending at the same position can also have nonzero overlap. These distinctions correct the expectation that weak hopping alone restores bare coherence.

A controlled unitary keeps a superposition of tag positions 0 and r with the compensator at 0. Apply the two corresponding Hamiltonians for supplied time .5 on the full open eight-site fixed-number space at m=.25, electric cost multiplied by $g^2$. No output is discarded in the evolution. Trace for the bare reading, or coherently undo the intervening field shift before recombination. The latter visibility is $|\langle\psi|e^{iH_0 t}e^{-iH_Ft}|\psi\rangle|$ with a unit segment F. This return has a physical cost and assumes control of the specified links. Exact fixed-cut evolution has no schedule ambiguity. [Disjoint hops](readout.py) commute on this open cut. No global time-independent map between different spatial cuts has been constructed.

| g | 1 link | 2 links | 3 links | 4 links |
|---:|---:|---:|---:|---:|
| .5 | .99899 ± .00004 | .99803 ± .00007 | .99671 ± .00006 | .99555 ± .00007 |
| 1 | .98932 ± .00032 | .97869 ± .00050 | .96748 ± .00051 | .95621 ± .00058 |
| 2 | .97257 ± .00238 | .91761 ± .00250 | .89636 ± .00203 | .84556 ± .00199 |

Rest samples, same n=8, density and slab as above. All bare values vanish. Moving results and SE are in [slab.log](slab.log). The ordering is a measured trend at one supplied exposure, not a theorem of monotone decoherence.

**Gravity check.** A discrete divergence equation with independent orthogonal field labels and fixed other masses would likewise force zero bare coherence for distinct mass locations. An elliptic Newtonian potential solved as a constraint need not supply an independent tensor factor. No quantized gravitational register, radiative environment or metric response is derived here. We therefore make no unconditional prediction of gravitational decoherence or equivalence-principle violation.
