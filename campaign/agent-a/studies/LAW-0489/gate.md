# LAW-0489 decision record

Frozen before any derivation was checked by machine and before any data value was extracted. Follows the recommendation that closes [LAW-0488](../LAW-0488/README.md), which the owner approved with "Go for next law", and the priority order in [the continuation note](../../continue-from-LAW-0487.md). At 02:45 UTC on 27 December 2026, #1038 had no review or comment and no LAW-0489 branch existed.

**Who ran this.** The Claude session that normally serves as Agent B, in Agent A's lane at the owner's direction, as for LAW-0488. Audits will be self-review with separately written evaluators. Independent review stays open.

## 1. Question

LAW-0488 found that a clock is the record of the order of a boost and a shift, and that one coefficient K separates Galilean kinematics (K = 0) from special relativity (K = 1/c²). **Can an exchange rule fix K without placing c in both the clock and the ruler, and does the same K then predict a different instrument?**

## 2. Model class and permitted records

Probes carry counters. Carriers pass between probes. The only records are counts of emissions and receptions at each probe. No time parameter, no metric, no speed and no Lorentz boost is given. For two probes in a uniform relation, $k_{A\to B}$ is the ratio of B's count between receptions to A's count between emissions. Write $k_+=k_{A\to B}$, $k_-=k_{B\to A}$. Radar by A: an echo sent at count $t_1$ and returned at $t_2$ is assigned time $(t_1+t_2)/2$ and distance $(t_2-t_1)/2$, both in A's ticks.

## 3. The exchange rule under test, H-ex

* **X1, relay.** Carriers that leave one event toward the same partner arrive together, whoever emitted them.
* **X2, exchange symmetry.** The rule does not distinguish the two partners of an exchange. Identically built probes in a mutual uniform relation have $k_+=k_-$.
* **X3.** Uniform relations exist.

## 4. Forecasts, to be proved or refuted

1. X1 to X3 give, with $s=k$: radar speed $\beta=(s^2-1)/(s^2+1)$, $\gamma=(s^2+1)/(2s)$, a moving counter running at $1/\gamma$, composition $(\beta_1+\beta_2)/(1+\beta_1\beta_2)$, and a counter carried out to radar distance a and back losing $2a\gamma\beta/(\gamma+1)$ ticks. The boost and shift loop offset is $\gamma a\beta$ in carrier ticks. No constant appears, so κ = 1.
2. Without X2 each pair has one free number $\rho=\sqrt{k_+/k_-}$ and the moving counter runs at $\rho/\gamma$. The Ives–Stilwell observable equals $\rho^2-1$ exactly. If ρ may depend only on data that are symmetric between the two probes, then ρ = 1.
3. Without X1, carriers that keep their emitter's motion allow reciprocity with K = 0, and relay then fails by $-\beta_1\beta_2/[(1-\beta_1)(1-\beta_2)(1-\beta_1-\beta_2)]$.
4. Closure. In a kinematical Lie algebra with the usual rotation brackets and $[K_i,H]=P_i$, the Jacobi identity forces the boost–boost coefficient to equal the boost–shift coefficient. The clock constant therefore fixes how far a carried gyroscope turns, ½Kuw at leading order for perpendicular boosts u, w. Define λ as the gyroscope coefficient over the clock coefficient. Prediction λ = 1. For a spin precessing in a magnetic field, the measured anomaly is $a+(1-\lambda)(\gamma-1)/\gamma$.
5. Mass. Internal energy E adds KE to the central charge. The mass-energy observable $1-\Delta mc^2/E$ equals one minus the mass coefficient over the clock coefficient.
6. Ruler. A rod bound by a carrier of speed $c_2$ that carries a clock of carrier speed $c_1$ has longitudinal over transverse tick ratio $\sqrt{(1-v^2/c_2^2)/(1-v^2/c_1^2)}$.
7. Distance. Radar with one carrier cannot tell a longer route from a delay at the reflector. Two carriers and two reflector positions identify the delay and the ratio of speeds with no known speed or length.

## 5. Rivals with equal information

* **R-Gal.** Counters that keep absolute counts and carriers that remember their emitter. K = 0.
* **R-med.** A preferred medium, wave carriers and counters with a free rate function. ρ is free.
* **R-split.** Clocks lag with K but boosts commute. λ = 0.
* **R-metric.** A fundamental Minkowski spacetime. Forecast: identical to H-ex in every record, likelihood ratio one.

## 6. Gates and stopping rules

1. **Nothing supplied twice.** List every premise used. If any step uses c, a metric or a Lorentz boost, stop the claim that the rule fixes K.
2. **Beyond known results.** Compare Einstein 1905, Ignatowsky 1910, Robb 1914, Milne 1935, Bondi's k-calculus, Berzi and Gorini 1969, Bacry and Lévy-Leblond 1968, Robertson 1949 and Mansouri and Sexl 1977. Stop the novelty claim if they reproduce the derivation.
3. **Transfer now.** Fix K on one clock dataset, the stored ⁷Li⁺ measurement already used in LAW-0488. Predict, with no new parameter:
   * the gyroscope coefficient λ from an electron anomaly measured by free precession at a stated γ against the same anomaly from a trap at rest, with no theory input, and from the muon storage ring against the Standard Model value, conditional on that theory;
   * the clock deficit of a weak-decay clock, the muon lifetime in flight;
   * the mass coefficient from neutron-capture γ rays against mass differences, already used in LAW-0450 and LAW-0451;
   * the equality of ruler and clock carrier speeds from a rotating optical resonator;
   * relay, from the independence of light speed from source motion.

   Each held-out reading passes if it lies within two combined standard errors of the prediction. The transfer passes if every reading with a stated error passes. R-Gal must fail the clock readings and R-split the gyroscope reading, with Gaussian likelihood ratios. No pooled significance.

I know before scoring that all these measurements are reported to agree with special relativity. Nothing below is a blind test. The readings are held out only in the sense that none was used to fix K.

## 7. Independent emergence tests

* **Time.** Report causal precedence, next event, rate, duration, direction and recording separately. State which follow from counts and what still supplies them.
* **Distance.** Radar distance is defined by the same counts as time. Test it against an independently built ruler through forecast 6 and against a matched delay through forecast 7. Report connectivity, speed, angle, dimension and scale separately. Where records coincide, report likelihood ratio one.

## 8. Formal and numerical standards

Lean for the count algebra, the Jacobi argument, the anomaly formula, the two-carrier ratio and the symmetric-relation lemma. Z3 for every finite case, with pinned witnesses. Exact rational boosts for the loop and for the gyroscope turn. An event-by-event simulation in which clocks are built from the carrier, to test X2 for such clocks and its failure for others. A second evaluator written separately. No discovery or priority claim. Manuscript held.
