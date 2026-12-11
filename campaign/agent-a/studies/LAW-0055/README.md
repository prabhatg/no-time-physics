# T618 · Can two independent phase clocks agree from energy alone?

**The local clocks failed to agree on 88 of 120 possible pairings.** Their mechanisms and supports returned to their initial labels, and each clock spent the same energy on every run. Holding A fixed while exchanging the order of two operations in B changed B by one third of a turn. This is an exact probability calculation for a designed device, not laboratory timing data.

![Agreement cells and two private histories](comparison.svg)

## What each station does

Each clock splits one excitation between its hand and a private reference. At A the hand can shift a two-state mechanism or acquire a sign from its state. B has three states, each giving a different phase. Each station can use its two kinds of contacts in any order. It records its local comparison before seeing any report from the other station. Separate initial number states, local preparation and private batteries suffice. Repeating the preparation on two local readout axes estimates a phase. A single port click never supplies a phase.

Hold A at XXZZ. Write X for a shift and Z for reading the state coherently into the hand's phase. The following B histories both fall outside the calibration pairs.

| B word | States seen by the three Z contacts | B phase | Reported X, Y means per issue |
|---|---|---:|---:|
| XXZZZX | 2, 2, 2 | 0 | +0.800, 0 |
| XXZZXZ | 2, 2, 0 | 1/3 turn | −0.400, +0.693 |

The last two contacts trade places. Each Z supplies the state divided by three in turns. The six operations, released heat, terminal mechanism and cyclic support are unchanged. The phase is the path information that survives. An additional recording of the order could distinguish the histories. We deliberately withheld it from the energy-only rival. Jointly rotating each splitter and its own analyzer by different local angles preserved every prediction. No common oscillating drive or phase beam is used. A change of the analyzer alone would change the result.

## Registered predictions

The [forecast](forecast.csv) counts ordered contact pairs. The [apparatus](apparatus.py) propagates the amplitudes of hand, reference, mechanism, compensating cyclic support and local marker, then computes all nine reporting outcomes. The [score](summary.txt) agrees on all 32,400 probabilities at absolute tolerance 10⁻¹¹. This checks the consequence of a supplied exchange law. The energy-only rival has to predict equal final phases at tolerance 0.01 turn.

| Visibility at B | Match | Differ | Unresolved | Outside four calibration pairs |
|---|---:|---:|---:|---|
| 1 | 32 | 88 | 0 | 31 match, 85 differ |
| 3/5 | 32 | 88 | 0 | 31 match, 85 differ |
| 0 | 0 | 0 | 120 | All 116 unresolved |

These counts enumerate histories. They are not frequencies expected in nature. At zero visibility the marker retains perfect information about occupation. There are still port clicks, but the mean phase signal vanishes. Requiring both phases to be zero in advance selected exactly 32 matching pairs at full visibility. That selection has no predictive power.

### The shared-source control

Put only one excitation between the two hands, and distribute N more in a coherent superposition of every division between the references. At zero phase offset, intact coherence and positive signs, the two reports agree whenever both are valid. Each outer boundary is silent locally. The joint valid weight before electronic losses is N/(N+1), since precisely one of the N+1 equally weighted alternatives per hand branch reaches an edge. Electronic losses leave the following joint masses.

| N | Same sign per issue | Opposite | At least one missing |
|---:|---:|---:|---:|
| 1 | 0.36 | 0 | 0.64 |
| 3 | 0.54 | 0 | 0.46 |
| 7 | 0.63 | 0 | 0.37 |

At N=3 a minus source moves all 0.54 to opposite signs. A reversed reference does exactly the same. Reversing both restores 0.54. Dephasing either gives 0.27 each. Independent, uniformly mixed number references give 0.2025 each. Local phases in these shared-source controls are unresolved even when joint contrast is perfect. The ideal reference rival missed the joint valid weight in 540/540 configurations. The zero-contrast rival failed in 120/540. These are comparisons of four pairs of axes per configuration.

### How much can changing the reunion rule repair?

**Post-score analysis.** In sixths of a turn, the allowed local phases are {0,3} at A and {0,2,4} at B. Each of the six cells has a distinct difference modulo six. The 0.01 tolerance is below half the separation of neighbouring differences. Any fixed initial offset can therefore select at most one cell. Their full-product counts are 32, 24, 24 in the first row and 16, 12, 12 in the second. A change of zero cannot improve on 32.

Allow an arbitrary pairing law, preserving the marginal weights from sampling each site's legal words uniformly. In units of 1/120 the row sums are 80,40 and the column sums 48,36,36. No cell can carry more than 48. The array with rows (48,32,0) and (0,4,36) attains 48 at zero offset. The bound applies even to fractional masses because it uses only a column sum. A coupling at this level can be realized by spreading each cell's weight uniformly over its word pairs. Changing the marginal weights, accepting only some histories or changing the local dynamics lies outside this bound. The figure uses the original product weights.

The exact argument for arbitrary readouts is simpler. If every pair (a,b) can meet and f(a)=g(b) for all such pairs, holding one b fixed makes every f(a) equal. This rules out a varying exact common reading across a full product. It says nothing against two separately driven clocks evolving along the same physical trajectory. The present model permits independent local completions. It never derives that those completions correspond to the same spacetime endpoints. It also supplies two different cyclic resolutions and tests phase modulo a turn, with no autonomous oscillator, period transfer or winding record. **The missing physics is a reason why two local histories belong to one comparison.**

## Reproduction and scope

[Protocol](protocol.md) · [readings](observations.csv) · [comparison](scores.csv) · [audit](audit.txt) · [formal scope](FORMAL.md) · [history](HISTORY.md) · [discussion](https://github.com/prabhatg/no-time-physics/issues/163). Run **sh replay.sh** from a fresh extraction. The [environment](environment.txt) specifies the tools. No sampling or numerical time step is used. Shared calibration inputs are exact. Numerical checks vary gauge and efficiencies, not port-selective loss. The two support labels are cyclic charges, not a solution of spatial recoil dynamics. Operations and readout dissipate 12 model units by prescription. The retained references and external records are not restored. No minimum dissipation or quantum of action is inferred.
