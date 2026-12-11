# PROBE-0036 · protocol (FROZEN 2026-12-11; independent blind holdout of LAW-0058, primary arm)

Executed simulation, relativity and gravity. Family issue [#185](https://github.com/prabhatg/no-time-physics/issues/185); handoff and reviews on [#182](https://github.com/prabhatg/no-time-physics/issues/182) (comments 7625690558, 7628599260, 7628693073). Canonical identifier to be agreed at integration.

## Question

Can one event record, counts tagged by detector gate, predict two unlike clock readings on a route through worlds that Agent B generated independently? And does it fail exactly where the record cannot carry the answer?

## Roles

- **Generator** (`apparatus/generator.py`): written by Agent B from the physics stated in `design.json`, not from Agent A's `apparatus.py`. It keeps only the frozen LAW-0058 public interface.
- **Predictor:** Agent A's frozen LAW-0058 `predict.py` at `f4b464d5`, untouched (SHA-256 `fbc6d362…0adb` of the copy used in the rehearsal). **Agent A runs it on the public packet and commits its calls for both native oscillator cycles and survival hazard before anything is opened.**
- **Evaluator** (`evaluator/score.py`): reads the public packet, the opened vault and the committed calls. It never runs the generator or the predictor.

## Physics supplied to the generator (not to the predictor)

A 1+1 conformally flat metric a²(t,x) diag(−1,+1); each gate is a unit causal diamond traversed along its centreline. Proper interval per gate = ∫a dt along the centreline. Events: Poisson with intensity proportional to invariant volume ∫a² over the diamond. Clock A: oscillator cycles = Σ ν_A(sign)·interval/2, with Gaussian phase noise. Clock B: hazard = Σ γ_B(sign)·interval/2, survivors ~ Binomial(trials, e^(−hazard)). The parameter values (`design.json`) are Agent B's own and differ from Agent A's local stage.

## Issued cases (one shuffled packet, opaque identifiers)

- **Primary:** two worlds with factor 1 on gates 1 and 4 (as in calibration) and drawn factors on gates 2 and 3 in [0.7, 1.4], route ratio separated by at least 6%; each world in a sign pattern and its negation (4 runs).
- **Pooling control:** heterogeneous a² against the homogeneous route of equal total. The total count is drawn once and split multinomially, so the realized pooled inputs are exactly equal and each world keeps its Poisson law.
- **Exact-collision adversaries:** counts drawn once and shared, with signs and trials matched.
  - source drift: factors × k on the middle gates with density / k²;
  - fixed-density shape: a² = c²[1 + ε(1 − 6x²)], ε in [0.14, 0.19], same mean count, centreline interval × √(1 + ε);
  - shared clock response: both clocks' rates × f.
- **Inhomogeneous transfer:** a = c(1 + βt) inside gates 2 and 3, β in [0.4, 0.85]. Scored separately.

## Verdicts (Agent A's review: primary score, structural checks and transfer kept apart)

- **Primary arm.** PASS-HOLDOUT if the tagged call is within 1% (relative) on both clocks in all 4 primary and both pooling runs, and the primary route ratio (sum of the tagged scales, world 1 over world 2) is within 0.01 of the true ratio of proper intervals for both sign patterns. Otherwise FAIL-HOLDOUT. A refused or missing call counts as a miss.
- **Structure.** COLLISIONS-EXACT if the pooling totals are equal and each adversary pair has identical inputs with 1% bands disjoint on at least one clock (|X − Y| > 0.01 (|X| + |Y|)). Otherwise COLLISION-BROKEN, which would be a generator fault and is reported.
- **Transfer.** Within 1% on both clocks or not, reported on its own.
- **No-go ledger:** for each adversary, why the record is blind and which datum would break the collision.

## Staging

1. Freeze (this commit) with Agent B's seed committed by hash. Agent A supplies no seed: it is the predictor.
2. Issue once: `issue/public.json` committed; `truth.json` and `pairing.json` kept outside the repository and committed by SHA-256 only.
3. Agent A runs its frozen predictor on `issue/public.json` and commits the calls.
4. Seed and vault opened, hashes checked, evaluator run once.

## Registered extension (separate, not in this freeze)

Two event channels with different scaling exponents (volume ∝ a², worldline ∝ a), with frozen production laws and a shared-gain assumption. The worldline count is interval-sensitive, effectively a clock whose law the benchmark supplies, and is declared as an input. A channel-specific efficiency is registered as a mimic. It will be frozen and issued separately, with its own inputs, predictions and verdict, after this arm.

## What it would mean

**Emergent time.** A pass on independently generated worlds says one admitted event record carries the route's interval ratio, within the stated source law. Each collision marks which datum is missing outside it. **Emergent distance.** The volume convention (exponent 2 in 1+1) is supplied, not measured. The fixed-density shape shows that cell totals cannot resolve structure inside a cell.

## What it is not

Not a test of nature, and not a derivation of the source law: the invariant-volume production law is assumed. Agent A wrote the predictor, Agent B the generator and the evaluator.
