# What does an actual link remember?

An excitation can write a gauge-neutral path bit as it crosses a cover. Even after erasing the bit, the shared electric field and a finite battery can distinguish the alternatives. A modular clock built from the resulting path state runs at a probe-dependent rate. The compact link entropy at fixed count can be estimated without a time coordinate. It contains no prescription for the probabilities of individual outcomes.

[Original design](design.md) · [Thermodynamic integration](extension.md) · [Finite battery](battery.md) · [Arrival and modular challenge](clocks.md). This independent physical audit uses the common order generator and supplied action. It does not reuse other teams' phase samples. The last three tests are exploratory.

## Link entropy conditional on the order

Use product normalized Haar measure μ on cover phases and

$$
C=\sum_f w_f\cos(L_f\cdot φ),\qquad
ρ_β=e^{β C}/Z_β,\qquad
D=\int ρ_1\logρ_1\,dμ=\langle C\rangle_1-\int_0^1\langle C\rangle_β\,dβ .
$$

Each row L is +1,+1,−1,−1 along the two alternative chains. The action constant cancels. Minimal uses only intervals with two interior events. Smeared uses $w_f=(3/4)^{n_f-2}$ at interior count $n_f$. Each link marginal is exactly uniform by site gauge invariance. The entropy relative to Haar is **−D nats**. D measures correlations and also survives fixing a spanning forest since gauge angles are uniform. With M fine bins per link, the joint classical entropy approaches E log M − D for E links at fixed order. This is neither a von Neumann entropy nor the entropy of the random order. β here is a dimensionless coupling.

### Bounds before simulation

Write $r_q(t)=I_q(t)/I_0(t)$ for the modified Bessel ratios. A face containing a link used nowhere else can be peeled by replacing that Haar phase by its curl. This contributes exactly $w r_1(w)-\log I_0(w)$ to D, independently of the residual core. Iterate. On the core:

* Expand each factor in integer characters. The coefficients are nonnegative. Integrating retains only zero total current. Thus $Z_1\ge\prod I_0(w)$. For each face, its first cosine harmonic is at least $r_1(w)$. Indeed its expectation averages the ratios $I'_j(w)/I_j(w)$ with nonnegative weights. The zero term is $r_1(w)$ and for j≥1 the ratio is $j/w+I_{j+1}/I_j≥1$. By symmetry negative j give the same result.
* The second cosine is at least $r_2(w)$. For a nonzero Fourier index j the shifted numerator $(I_{j-2}+I_{j+2})/2$ is at least $I_j/2$ by the Bessel recurrence and reflection. The power series gives $I_2/I_0≤w^2/8$ for w≤1. Conditional on other links, one edge has a von Mises law with concentration at most the sum of weights incident there. Hence each cosine mean is at most $r_q(t)$ with t the smallest such sum over the four edges. Monotonicity follows for q=1 by variance and q=2 by the series ratio in $w^2/4$ whose coefficient ratios are j/(j+1).
* Combine these upper means with the partition bound for an upper D. For a lower D choose independent rows by distinct last nonzero columns under a common column ordering. Under Haar their phases are independent uniforms by the character test. Applying the variational bound $D≥\langle f\rangle-\log\int e^f dμ$ to the selected face sum f gives at least their independent entropy costs. We take the best of four orderings. The formula for independent faces alone is not generally an identity.

[All fixed-order bounds](score.log) cover 12 shared seeds each for N=81,256,625 and dimensions 2 and 4, plus matched open products of chains. Relative width is twice the difference divided by the sum. Only **9 of 144** sprinkled action cases pass 10%, all minimal. These are analytic inequalities evaluated numerically, without outward rounding. For 4D N=625 seed zero, 100,963 of 101,056 smeared faces remain in the core. By contrast on the 2D grid all faces peel.

### Direct integration on representative fixed orders

[Simulation](heat.cpp) sweeps each link by rejection from a uniform increment h. Its conditional exponent is β times a cos h + c sin h with coefficients obtained from the incident curls. Subtract the maximum before exponentiating. The update rotates only those curls. Ascend from random phases and descend independently from flat phases at 16 positive β values. Each stage uses 64 warm sweeps then 128 scored. At zero the mean is exactly zero. [Integrate](integrate.log) by Simpson's rule and repeat with every second node.

| Fixed order, seed 0 | D minimal | D smeared | If independent, smeared | Minimal-loop V₁,V₂ in smeared state |
|---|---:|---:|---:|---:|
| 2D 81 | 15.16 | 34.08 | 22.13 | .5430, .1566 |
| 2D 256 | 74.91 | 207.32 | 121.41 | .5682, .1850 |
| 2D 625 | 262.36 | 787.75 | 444.41 | .5829, .2043 |
| 4D 81 | 5.80 | 10.44 | 9.00 | .4494, .1142 |
| 4D 256 | 54.37 | 387.66 | 164.19 | .6140, .2402 |
| 4D 625 | 315.29 | 4036.58 | 1190.22 | .7240, .3755 |

At N=256 the two grid controls give D=47.05 and 222.23 in dimensions 2 and 4. Both actions coincide there. The exact 2D value is 47.36. All 14 start differences divided by mean D are below 5.1%. The largest change in either pass on coarsening divided by mean D is below 3.2%. These checks pass the numerical 10% criterion. They cannot bound shared metastability or order-to-order variation. The logs give endpoint and intermediate means and nominal errors from eight blocks of 16. Tags d-N-g-s use g=1 for product, s=1 for smeared. Seed zero alone underlies the numerical table. No matter determinant is included.

## A coherent preparation with recoil

One explicit quantum completion is the real wavefunction $Ψ=\sqrt{ρ_1}$ in link-rotor space. This is an additional preparation. The density does not fix the phase of Ψ. With $H_E=ε\sum_e n_e^2$, $n_e=-i∂_{φ_e}$, integration by parts gives

$$
\langle H_E\rangle/ε=\tfrac14\langle |\nabla C|^2\rangle
=-\tfrac14\langle\nabla^2 C\rangle=\langle C\rangle.
$$

The last equality uses four unit entries per face. The bounds on this quantity in score.log are labeled 2E for ε=1/2. At N=256 in 4D the smeared estimate is 676.54 ε. An extra gauge-invariant phase of Ψ can increase the energy while preserving the same phase data. The Hamiltonian here prices link kicks, with no assertion that it dynamically prepares this state.

At x create opposite charges. Hold −q fixed and send q through either x→a→y or x→b→y. A forward hop moves the particle and multiplies the field wavefunction by $e^{iqφ_e}$. With Gauss convention incoming minus outgoing flux equals charge, the rotor increment q cancels the change of matter at both endpoints. Form a unitary by swapping the labeled input and output configurations and leaving unused ones unchanged. A splitter supplies real amplitudes $\sqrt p,\sqrt{1-p}$. At y two degenerate input ports retain the alternatives. Their field overlap is the Wilson mean $V_q=\langle\cos(q L\cdot φ)\rangle$ by inversion symmetry. A balanced recombiner with relative phase δ gives visibility $2\sqrt{p(1-p)} V_q$.

On the first cover of one arm let occupancy flip a neutral local memory bit initially zero. This controlled permutation commutes with gauge rotations and is its own inverse. Orthogonal pointer states remove the cross term at the receiver. A prearranged read in the complementary bit basis plus port relabeling recovers the original modulation after comparing records. Alternatively route the unmeasured tag coherently to y and reverse the flip while the arm label exists. A durable uncontrolled copy precludes this recovery. Resetting a classical bit without side information in an isothermal cycle costs at least $k_B T[−p\ln p−(1−p)\ln(1−p)]$, or .500402 $k_BT$ at p=.8. A blank register or a reversible uncopy has a different ledger. The tag energy levels are degenerate. Preparation, confinement of the compensator, guides and readout are supplied.

### Energy-conserving test on a specific sprinkled path

At N=256, 4D seed 0, the minimal action has seven isolated squares. [Battery calculation](battery.log) uses the first, **6→50→166** versus **6→144→166**, labels zero based. The four phase variables factor from the other faces. In the integer electric basis its amplitudes at kL are proportional to $I_k(1/2)$. Truncate at |k|≤12 and normalize. Both ideal overlaps agree with the untruncated Bessel ratios within $10^{-11}$. These are properties of a selected path, not a mean over the seven.

Include battery levels j with energy εj. For a hop on a bond carrying n units the supply shifts by $−(2nq+q^2)$ levels. The inverse swap reverses this shift. The initial supply is a uniform amplitude on levels 104 through 103+B, with capacity 207+B. This covers each intermediate and final shift for both charges at this cutoff. The mean work is $2q^2 ε$ per traversal, since the initial flux mean vanishes. A finite battery can remain entangled with the paths even at equal work.

Path A at index k and B at k+q yield the same final flux. Their carried-battery displacement difference has magnitude $4|2qk+q^2|$. The coherent overlap for that pair is reduced by $[1-4|2qk+q^2|/B]_+$, or $[1-|2qk+q^2|/B]_+^4$ for four independently prepared link supplies. Different required coherent resources are explicit. For q=1 and B=4 the overlap is zero with the carried supply and .13714 with independent supplies. At B=1 even perfect tag reversal leaves zero q=1 overlap, while q=2 retains .05253 from k=−1. At B=4096 the q=1 carried overlap is .44593, approaching the broad-reference value .44639. At p=.8 this ideal value gives visibility .35711 before copying and after coherent uncopy. All trials in this circuit reach y. The finite reference test uses the minimal action only.

## Unequal arrivals with a record on the first link

As an exploratory response to [#405](https://github.com/prabhatg/no-time-physics/pull/405), use the same two-branch apparatus on the smeared sprinkling and the Euclidean product control. Select a minimal square uniformly. Use the broad-reference limit, equal input amplitudes, and [LAW-0184's packet convention](../../LAW-0184/symmetry/race.md). The Euclidean control uses the open grid's elementary squares as a field sampler. This is a controlled readout of its phases with externally sequenced operations. No real-time Wilson trajectories are extracted from imaginary time. On either route put the unequal waits after writing the record. Both order paths have two hops. The delays are programmed, not predicted.

With packet $f(t)=e^{-t/4}/\sqrt2$ for t≥0, survival $a=e^{-T_A/16}$ and $b=e^{-T_B/16}$, put $S=(a+b)/2$ and $D_q=V_q\sqrt{ab}\,e^{-|T_A-T_B|/4}$. The tag is measured even if the packet is lost. Under the Born rule port e and eraser label j, each ±1, have probabilities

$$
P(e,j)=(S+ejD_q\cos δ)/4,\qquad P(\mathrm{loss},j)=(1-S)/2.
$$

Summing over j erases the modulation. Relabeling by ej yields conditional visibility $D_q/S$ and incident modulation $D_q$. The equiprobable eraser labels themselves take ln 2 nats per launch if recorded, before exploiting side information. No selection of successful trials is necessary. Attenuators must absorb the lost packets and retain any distinguishing information. The flux kicks occur before the waits, so their mean work is paid even on a lost launch. This envelope model assumes compensated relative phases and no further entanglement in surviving packets.

[Comparison](clocks.log) at N=256 in four dimensions, charge 1. With waits 4 and 12, loss is .37442, and post-erasure incident modulation is .05040 on the sprinkled sample and .04130 on the product. With storage through 12 in both arms, loss rises to .52763 but modulation rises to .29006 and .23765. The extra wait changes coherence and acceptance simultaneously.

## Modular versus thermal time

The classical phase distribution alone defines a commutative algebra whose modular action is trivial. A different reading is available on the endpoint two-port matrix algebra before tag and loss. With equal amplitudes and zero relative phase the reduced state, after forgetting the selected loop, is $σ_q=(I+V_q X)/2$ where X exchanges the two ports. Its modular automorphism $σ_q^{is} O σ_q^{-is}$ rotates off-diagonal operators in the X eigenbasis by a phase of magnitude $s\log[(1+V_q)/(1-V_q)]$. This state is faithful for |V|<1. For an actual Gibbs state $σ\propto e^{-β_E H}$ this parameter corresponds to Heisenberg time $-β_E s$ in units with ℏ=1. A period-8 Euclidean trace of a comparator $H=-X/2$ would give $V=\tanh4$ and modular gap 8.

Here the sprinkled gaps are 1.43079 and .49007 for q=1 and 2. The product gaps are 1.10692 and .27888. A common prescribed unit splitting and thermal period cannot identify both clocks. The result does not challenge the thermal formula itself. These reduced states have not been prepared as Gibbs states of the comparator. The phase-density coupling one, an imaginary trace period and the modular parameter have distinct meanings.

## Born challenge and emergence

The field and register evolve coherently and show how distinguishable records can form. They do not select one observed branch or determine its frequency. A rival assigning weights proportional to squared Born probabilities agrees at p=1/2 yet predicts 16/17 for p=.8. Refine the first arm into four equally weighted alternatives. Symmetry of the resulting five equal channels and additivity under forgetting the sublabel give 4/5. Thus the rival fails if probabilities are noncontextual under this physical refinement. Repeating for rational partitions and assuming continuity extends this argument to arbitrary p. Those are additional assumptions. No stochastic outcome dynamics was derived.

**Duration** uses supplied packet timing, a chosen memory algebra or an imposed Euclidean period. Successive links order the operations. **Length** uses no metric for the rotor algebra, but emitter, path choice and the sampled order are inputs. Neither test excludes a fundamental metric with the same statistics.

Run `bash replay.sh` with parent requirements, GNU C++17 and Lean 4.19. [Lean](Tape.lean) checks eight reduced statements. [Z3](guards.log) verifies eleven exclusions and one rival. These concern algebra and accounting, not the Gibbs integral, choice of state, or emergence of probabilities. [Stream hashes](thermal.sha256) correspond to deterministic synthetic heat-bath records regenerated in temporary storage. The integration log retains all per-coupling summaries. The compiler, math library and random generator affect exact binary replay.
