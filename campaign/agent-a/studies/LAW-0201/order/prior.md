# A graph readout that is blind to the matter spectrum

**Proved phase cancellation, certified conditional bounds, numerical click draws.** Even a detector panel that recovers the complete order with probability above .99955 cannot tell a moving band from a flat band in this construction. The phase that encodes elapsed time disappears from the number records. A separate phase reference can restore sensitivity. Giving the network all the bulk frequencies leaves a large covariance mismatch for a resolved mode.

[Plan](bridge.md) · [Phase follow-up](beats.md) · [Rank challenge](obstruction.md) · [Retained LAW-0199 experiment](bank.md) · [Lean](Bridge.lean) · [Z3 and Arb](bound.py) · [All eight histories](read.log)

## One charged oscillator bank per momentum

Use the [earlier Hadamard ports](bank.md), independently for each sign and each of the 64³ charged modes at W=16, L=64, rounded η=0, flat bulk background. This copies the **spectrum** of the [bulk action](../../LAW-0200/bulk/README.md). It requires a very large local bank, with all momentum labels present even on a 2D history. The added magnetic interaction vanishes at flat connection. No interacting gauge integral or spatial Fourier propagation on the order is assumed.

Each event computes h=1+max(parent heights), with zero maximum on an empty list. A receiver j applies the phase exp(−i τ x(p) D) with D=hⱼ−hᵢ to each parent packet i, replacing the earlier q. Take τ=π/8. Opposite gauge phases U and U* still multiply the two signs. Require complete delivery lists and controlled propagation or compensated phases during storage. The graph is wired, phase gates cost control, initial blanks are supplied and the beat is a parameter. Within each momentum label the old cut balance holds for both charges. Thus multiplying each number balance by its fixed x(p) and summing conserves the excitation energy on every live cut with storage. Switching and preparation work are outside this balance. Moving positive weight into a different energy without compensation fails the [two-band check](bound.log). Raw successive bright readings still overcount because every child receives a positive direct probability. The original asynchronous conservation and leakage tests replay separately.

**Proved.** [Lean](Bridge.lean) telescopes D, factors an additive phase action out of the path sum and removes unitary phase factors from number records. A single packet in label p reaches j with amplitude equal to the zero-delay amplitude times the endpoint phase for any link background. For the single-source, frequency-preserving number protocol this proves identical record laws for *arbitrary* spectra, including x=1 throughout. Inputs are one prepared excitation, unmeasured preparation work and no controlled bypass. Treating the cost of each preparation as a measured energy would change the calibration. Uniform one-tick covers offer a different rule. Every history contains two saturated chains with the same endpoints of lengths two and three. The five indices in [each row](read.log) give the short chain i,a,j and the long chain i,b,e,j. Lean and Z3 rule out any common positive additive tick on these chains. Its phases can depend on the path.

**Certified within the vacuum reduction.** For the equal-site local field form the sum of normalized mode fields with amplitudes proportional to 1/√(2x). Orthogonal labels give the normalized history factor at flat link

    Gⱼᵢ = Aⱼᵢ F(D),    F(D) = Σₚ exp(−i τ x(p) D)/x(p) divided by Σₚ 1/x(p).

Here A is the positive sum of path weights, each edge contributing 1/1024 or 3/5120. Incomparables have zero response by transitive support and independent live blanks. The three alternative phase probes of [the previous study](bank.md) still annihilate the unwanted SJ cross product for both linear and Wick pair histories by Σz²=Σz⁴=0. The neutral pair has factor G² by independent opposite charges. Positive definite history factors and Σz⁶≠0 continue to exclude cubic closure. [Arb](bound.py) sums every cubic orbit with sign and permutation multiplicities. For D from 1 to 60, covering all related pairs, |Im F| exceeds .000077 and |Im(F²)| exceeds .00000017. Zero-setting commutators of the rest-only rival vanish on 19,231 and 43,278 relations respectively, at multiples of 16 and 8. These commutators require phase-sensitive interventions. The passive counts remain identical.

## What can be read

**Certified family error.** At each source launch one excitation before tapping, repeating 300 million times. Read one final memory number per vertex. Neither the routing table nor the parent lists are given to the analyst. The record may also say that no tap clicked. Ideal independent reset and the end of each trial are supplied. For each distinct target report a cover at 16 or more clicks. Recover the relation by transitive closure. The panel costs 1.152 trillion preparations, with no timing choices or coordinates used in the decoder.

Write b=3/5120. A cover has amplitude b in modulus before the target tap, with click probability p=9/40960000. On a noncover the recursion has at most 138 inputs of magnitude at most b by induction. The source is absent among those inputs. Thus its amplitude is at most 138 b² < .09 b for arbitrary phases. With N trials and X clicks, Markov on 2^(−X) bounds missed covers by 2¹⁵(1−p/2)^N. Markov on 8^X bounds false positives by (1+7·.09²p)^N/8¹⁶. Summing both over all 2,781,440 ordered hypotheses gives error below .000443 by [Arb](bound.log) and a [separate rational ceiling calculation](certify.py). Correlated targets within a trial are allowed. This indirect reconstruction circumvents the earlier 10¹⁹-trial direct click obstruction with a structural assumption about wiring.

**Numerical.** One [multinomial panel](read.py) at flat links recovers all 422,159 relations. The logs retain source clicks, cover minima, noncover maxima, empty totals and errors. Ideal tapped clicks persist without revocation. Erasing all received clicks at a target defeats the threshold, as does an unreported failed launch ensemble. Without trial closure, silence remains unresolved. Direct access to the wiring would trivialize inference.

**Certified phase challenge.** At a one-layer cover inject equally on a signal and a bypass with matched gauge phase and relative amplitude i, recombining equally at the target memory. The selected probability is |i+(3/6400)exp(−i τ x)|²/4. For p=(1,0,0) and the flat rival the contrast exceeds .000033889. A midpoint classifier has at most .05 error per hypothesis with 17,413,812,238 trials by variance ≤1/(4N). The bypass requires a degenerate charged reference with a known relative phase. If it acquires the same unknown delay, sensitivity disappears again.

**Certified exploratory alternative.** [Select just the two unequal paths](loop.md) on any one order after mapping its covers. Divert the other outputs into storage, maintaining blank inputs, and require flat links. Now the two arms themselves provide a relative phase. The probability for a final tap is

    (16/25)b⁴(1+b²+2b cos θ).

Height delays give θ=0 for either spectrum. A fixed tick per cover gives θ=π/8 for the constant band and θ≈.5554 for the rounded momentum-one mode. All three probabilities differ, though only at around 10⁻¹⁸. At 1.405×10²³ independent trials on a chosen interval the nearest-probability rule has error below .05 by Chebyshev using the largest probability as the variance bound per trial. [Intervals](bound.log) enclose the three rates. This version needs no external phase reference, but requires coherent shutters, identical replays and known loop flux. The nonzero relative phase that permits spectral discrimination also rules out a common endpoint delay in this model.

## Why the same spectrum falls short

**Exploratory analytic bound with [certified inequalities](rank.py).** A fixed normalized Fourier oscillator sampled at any events in the free bulk has a rank-one vacuum Gram, entries of modulus one. Even a single off-diagonal reading disagrees by more than .99. More generally let L be the strict directed cover amplitude matrix. Its 2-norm is bounded by r=138b using absolute row and column sums, with b=1/1024 in the untapped case. The strict response T=L(I+T) has norm ≤r/(1−r). Hence G=I+T+T† for this resolved channel has eigenvalues ≥1−2r/(1−r), at least 305/443 without the tap and 1939/2353 with it. This includes the null L=0. Even 64 independent oscillator directions with arbitrary weights give rank ≤64. On their nullspace the difference has Frobenius norm ≥√(n−64) times that lower eigenvalue bound, exceeding n/100 for each size. Entrywise 1% agreement is impossible. Exact matching needs at least n directions and n suffice algebraically by a Gram factorization. Physical realization of those extra directions is an additional assumption. This comparison requires resolved modes. The unrestricted local field superposes many modes and the argument does not exclude it.

## Duration and distance

**Certified population and numerical recovery.** Use longest chain in each externally selected disjoint mask with the original √2 ratio and 10% gates. [Independent layer removal](verify.py) agrees. Counts below are passed histories out of eight. Both chain orientations miss the frozen joint target.

| Record | Duration | Echo distance | Joint |
|---|---:|---:|---:|
| Chain | 3 | 1 | 1 |
| Chain reversed | 1 | 1 | 0 |
| Event count | 6 | 3 | 3 |
| Event count reversed | 6 | 4 | 4 |

The prior overlapping gates remain 6, 6 and 5. Chain size is a relative duration proxy from the inferred order. Separate echo records require external masks, boost and signal calibration. The supplied beat and spatial pitch persist in the spectral equations. A fundamental metric producing the same record laws remains admissible. The first solver draft accidentally asked for an energy change under unequal-frequency transfer and found one. The corrected exclusion asks for conservation under that transfer. Replay with bash replay.sh.
