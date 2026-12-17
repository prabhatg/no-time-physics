# LAW-0198 · What must the detector spend?

**Certified on the eight inherited orders.** At the inherited passive calibration the accepted charge transfer leaves at least 80.1145% of the norm squared in other channels for *every* normalized input in all 24 cases. Converting all such rejections to separated charged triples requires an energy source at low incident energy. Reading a neutral beat poses a different problem. A conserving collision meter fails joint duration and distance on all eight histories. A rival matched through first order around rest passes three. With classical clicks alone even a billion preparations in this meter give little power to resolve the previously computed crossing correction.

[Plan](plan.md) · [Weighted follow-up](weighted.md) · [Information follow-up](information.md) · [Lean](Detector.lean) · [Z3](guards.py) · [Replay](replay.sh)

## Positive charge balance and the price of extra channels

Use the [previous transfer](../../LAW-0197/order/README.md) on each fixed sample at d=2,4 and n=128,256,512,1024, layer laws BD,U,C. The strict causal hopping matrix K has entries ε times the binomial smoothing of the layer vector at ε=.03. Write B=−I+K. The accepted amplitude is −(B⁻¹)ᵀ/√(MN) with the same integer M,N as [before](verify.log). The full physical law on an order remains unknown. M and N are resources calculated from the whole history.

**Certified.** Dominate |K| entrywise by V, rounding each absolute value up to a millionth. The inverse uses a finite path sum. Any unit-modulus gauge phase or convex average of such phases on each hopping entry preserves this majorant. In either orientation let S=(I−V)⁻¹, transposing V as needed. The accepted norm squared is at most ‖S‖²/(MN). Using the all-ones vector on SᵀS or SSᵀ gives a minimum discard lower bound .663557. The [exploratory improvement](battery.py) iterates three times to select positive weights x. The [separate verifier](verify.py) checks

    x > 0,   y ≥ x + V y,   z ≥ y + Vᵀ z,   z ≤ .198855 MN x.

Thus SᵀS x ≤ .198855 MN x by positivity. Diagonal similarity with diag(x) bounds every absolute row sum by the same constant. This proves the bound by the maximum-component argument. The checker builds the layers by an independent exact recurrence, counts intervals by integer-valued dense dots, then verifies arbitrary-precision integer inequalities. It shares the fixed sampler and previous M,N. [Table](battery.log) lists lower bounds in parts per million. The least weighted bound occurs at 4D 128 U.

**Certified consequence.** For accepted A, every isometric completion obeys D†D=I−A†A ≥ .801145 I. Rank n is necessary on the full space, or rank 20 after restriction to any 20-dimensional band in the inherited input norm. These are dimensions of orthogonal output states. In a loss sector consisting solely of two identical positive bosons and one negative boson, k positive modes and l negative modes can hold k(k+1)l/2 states. [Z3](guards.log) gives minimum totals 6,12,15,19,24 for ranks 20,128,256,512,1024 respectively. Saturation here means dimension only. Localization, energy constraints, or separate taps may cost more. Additional neutral markers or other charge sectors change this bound.

Take separated charged constituents with energy at least m>0, any accepted survivor at least m, and no remaining negative binding energy. Let p be the entire discard probability converted to these triples. Mean outgoing energy is at least (1+2p)m ≥ 2.60229m. At incident energy m an auxiliary source therefore supplies at least 1.60229m in expectation per preparation. Even a relativistic input with |momentum|≤2m has insufficient energy. This is conditional on asymptotic energies and conversion of every loss. Single-particle passive bypasses can instead carry the discarded charge at equal energy. A square root of I−A†A gives an algebraic completion. Causal routing and an actual source are separate questions. No inference here about a retuned gain, a bound triple, new noise law or a Maxwell transfer on the order. The old antiparticle-only, SJ and stationarity failures stand.

## Separate moving clock and disjoint echo

The inherited [integer ruler](ruler.py) and [interval echo](echo.py) repeat 6/8 duration, 6/8 radar and 5/8 joint. The new geometry replaces their overlapping echo support. In the same diamond, take A at rest and B at velocity ±β with β=1/√2, both centered at (1,0) and spanning laboratory duration 4L with L=.24. An ideal signal reflected by a comoving mirror at laboratory separation L takes L/(1−β)+L/(1+β)=4L. Take C spanning 2L on a stationary round trip centered at (1,.74) with the mirror towards the origin. C uses x≥.50 while A and B stay at |x|≤.48. [Integer and Arb membership](meter.py) verify disjointness on the rounded sample. This is a separate mirror, excitation and set of records, with possible correlations through the shared fixed-size sample. Both signal paths and endpoints are supplied. There is no derived mirror dynamics.

Write X,Y,W for the d-th roots of the three counts. The speed gates compare X/Y and Y/W separately with √2 at relative tolerance .10. Empty divisors fail. Now give each arm a prepared excited source with gap Ω and a sequence of resonant blank memories, one per delivered record. Use a fourth independent copy on A driven at the moving gap. A hit transfers the excitation from the source to that memory. On the two degenerate one-excitation states the collision is

    (1+t²)^(−1/2) [[1,−t],[t,1]],    t = r / √(n−1).

Other excitation sectors are unchanged. This conserves the free source-plus-memory energy exactly at each collision. The system stays in the ground state after a hit because all later memories are blank. Thus the first hit is retained, with no revocation. Given j delivered records, a single preparation has probability q^(i−1)(1−q) for hit i≤j and q^j for silence, q=1/(1+t²). Finalized silence requires an externally known stop. Missing preparations and record losses are assumed absent. The expected energy removed is Ω(1−q^j). One excitation shared without recharge cannot make two hits. With four independent sources the positive-direction four-hit probability for the linear beat is below .00018 on every history, including zero for empty C. [Log](meter.log) reports lower bounds in ppm, so a printed zero can also reflect rounding.

Use r=1 for X,Y,W. Feed the fourth source the projected LAW-0197 face ratio (T₂−E₂)/(T₀−E₀) at 768, coupling 1, crossing on. The [inherited enclosures](cert.csv) give .800434 < r < .800437. This comparison uses prescribed resonant levels and fixed register size n. A continuum edge need not be a preparable two-level system. For silence probability s use the population reading [log(s)/log(1−1/n)]^(1/d). At rest this recovers the count root. Let U be this reading for the moving drive on A. Test X/U and U/W against √2 and U/Y against one. The [certified gate totals](meter.log) are population calculations conditional on the records, with no finite-run claim.

|Positive direction|Duration|Radar|Agreement with B|Joint / 8|
|---|---:|---:|---:|---:|
|Count only, U=Y|6|3|7 populated|3|
|Linear beat|0|2|2|0|
|Rival beat|4|4|4|3|
|Programmed beat|0|2|2|0|
|Linear kinematic|4|4|4|3|
|Programmed kinematic|8|3|6|3|
|Zero|0|0|0|0|

Reversing B gives 6,4,7,4 on counts. Linear and programmed beat agreement drops to zero and all other driven totals persist. The programmed meter sets q=(1−1/n)^(r^d), forcing U=rX. The linear collision instead approaches U/X=r^(2/d) at large n. Even a kinematic ratio 1/√2 requires a response model. The rival replaces r in t by r[1−3(r−1)²], with the same rest response and derivative. It spends one extra curvature coefficient. It matches the kinematic linear gate totals with the actual projected gap. Exact moving click probabilities separate it from the linear collision.

**Physical audit.** A common read station consumes record packets after they arrive. Count statistics are invariant to the delivery order for the hit/no-hit outcome. The hit identity can depend on that order. The unitary models drain of the excitation with no further disturbance to the original record generators. Communication, blank memories, resonant preparation, a total n, pulse area and the stop are inputs. These are population collisions, not a free oscillation measurement. For a stationary apparatus with an energy-compatible pointer and conserving dynamics, each common final energy label for an initial apparatus eigenstate has zero amplitude from at least one of two distinct source energies. Thus source phase interference is invisible. [Lean](Detector.lean) proves the finite cleared-coefficient sum, balance and energy implications. A phase reference or a degenerate encoding would alter the question.

## What can the records actually resolve?

**Certified exploratory bounds.** [Exact rational checks](cost.py) bound the linear-minus-rival click probability above .0033 on every order. For a known history, a threshold halfway between the conservative probability endpoints gives error below 5% per hypothesis with two million independent preparations by Var(mean)≤1/(4N). This is a sufficient budget, using fresh sources and recording silence.

Now retain the linear transducer and compare the **forward versus crossed** prior face kernels. Their moving/rest gap ratios differ by less than .000005856. Even granting an independent yes/no attempt after every hit, the classical record has little resolving power. For a single Bernoulli attempt at ratios u,v, the affinity F (sum of square roots of probability products) obeys

    1−F² = (n−1)(u−v)² / [(n−1+u²)(n−1+v²)] ≤ (u−v)²/(n−1).

Affinities multiply on independent attempts. Total variation squared is bounded by one minus squared affinity by applying Cauchy to differences and sums of square roots. Hence for N preparations with A opportunities each, TV²≤NA(u−v)²/(n−1). The bound for a fixed mixture of these histories follows by summing the corresponding factors. Stopping at first detection only discards information. [Checks](cost.log) give TV²<.008120 even for one billion preparations. Equal-prior success is below 54.6%. This scope excludes resolving the energy in a memory, coherent access to amplitudes, other transducers, and changing the field or momentum. It limits this recording strategy.

Durations use counted records or externally calibrated collision probabilities. Lengths use an independent echo count with background speed, pitch convention and endpoint geometry. Neither produces a unique metric. A fundamental metric with the same record statistics is still admissible.

## Scope of the independent review

The challenge reused the earlier sampler, station calibrations and energy enclosures. This replay checks the implications of those inputs. The original energy interval construction is in [LAW-0197](../../LAW-0197/pair/README.md). The prior transfer code supplied the three layer laws and the integer attenuations. No new fit uses the main LAW-0198 moving energies. The first reporting attempt sought a unique integer ppm for the beat, wider than one ppm under the inherited uncertainties. The report retains both endpoints and propagates the whole interval. Weighted rejection and the classical information limit were added after the original tests. Run `bash replay.sh` here for the two geometry evaluators, collision probabilities, energy and information checks, Lean and Z3, then the independent integer transfer verification.
