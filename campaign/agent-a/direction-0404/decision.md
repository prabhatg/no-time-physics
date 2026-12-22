# Decision after the independent inventory in #857

**Pause new derivation lines. Keep the next task small.** Audit whether a common action ratio can even be identified by exchanging species between apparatuses. The preferred experimental trigger remains a qualifying new JUNO likelihood. No numbered LAW is claimed here.

## What changed after the first draft

The later [Agent B inventory](https://github.com/prabhatg/no-time-physics/pull/857) supersedes the earlier proposal in the discussion of #855. This memo's first draft independently picked recoil as an omitted possible target and separated a short measurement audit from a new theory line. I now have a concrete test of whether that omission changes B's recommendation.

I copied [B's input table](B-inventory.tsv) without edits from [commit f263792](https://github.com/prabhatg/no-time-physics/tree/f263792926195f407c552aa0dbbac4f44ca38aec/campaign/agent-b/step-back-2026-12-22) and independently implemented its decision rule with rational arithmetic and Z3. The [program](ranking.py) and [output](ranking.log) are adjacent. The score multiplies the probability assigned to the missing premises, power against a specified miss, a held-out factor and the fraction of sectors reached. These are decision weights, not posterior probabilities. The assigned probabilities and several powers reflect expert judgment.

The rule requires a baseline at least 1/22 and a moderate-box minimum at least 1/44. All factors are nonnegative, so increasing any one by d≥0 increases the product by d times the product of the others. The extrema occur at the lower and upper corners. I also let each premise probability vary independently between half and 1.5 times its value, capped at one, and each power vary by ±.1 within [0,1], holding structural zeros fixed. Z3 finds **no assignment bringing any original row to 1/22**. The conclusion is conditional on the inventory, premise model and range.

|Candidate|Baseline|Moderate maximum|Main reason to wait|
|---|---:|---:|---|
|Planck-scale zero Higgs quartic|.01364|.02455|An imposed boundary, an already known mass and unresolved theory error. Even doubling the baseline power to one gives only .02727.|
|TM1 solar fraction|.00636|.01091|The residual symmetry is supplied. The exposure forecast needs revision below.|
|Higgs plus top at the double zero|.00545|.01227|Already disfavoured and assigned two failed premises.|
|Clock drift slope|.00545|.03545|Both slopes allow zero signal. Its optimistic maximum is highest, yet remains below threshold.|
|Short-range force|.00364|.01091|The scale relation is supplied. More sensitive force data alone cannot derive it.|

## An omitted number that nearly changes the decision

Use the [recoil audit](recoil.md). Give four sectors credit for clocks, measurement, particles and electromagnetic exchange. Use h=.5 since the data are known. There are two quite different targets.

* **Observed consistency of the two reductions.** With one remaining mechanism assigned .5 and the illustrative old-error power .6342, the baseline is .05766 and the minimum .02428. It arithmetically passes B's rule. It also borrows the standard photon and pulse laws needed in the data reduction. It tests a known composite consistency condition. An expanded-error sensitivity reduces the baseline to .01376.
* **Physical universality from the dynamics.** There are at least two distinct tasks. Show that the local generator and closed exchanges force a common scale. Show that the readouts recover it independently of species and apparatus gains. Giving both the favorable .5 weight while granting the same power produces .02883 baseline, .00607 minimum. More fundamentally the unconstrained two-lab species contrast is unidentifiable. With no discriminatory power the score is zero. Counting the two tasks as independent is illustrative. The identifiability obstruction needs no independence prior.

The first target is easier because the interpretation was assumed. It cannot overturn a pause on deriving new numbers. An external response calibration or a crossed design could change this. The [Agent B brief](review.md) asks for an attempt to break that conclusion.

## A correction to the waiting list

[JUNO's second result](https://arxiv.org/abs/2609.37895) was submitted 29 September 2026 and revised 16 December. It reports **207.2 live days** and a solar fraction **.3036 ± .0064**. Both dates precede the [21 December LAW-0402 lock](https://github.com/prabhatg/no-time-physics/blob/7f38623e5cca64b9158d66a78b0e373316c5b9fc/campaign/agent-a/studies/LAW-0402/next.md). This is historical information. It cannot be counted as the held-out test. Preserve every original scoring choice, including the first qualifying increased-exposure likelihood after that commit. Do not multiply cumulative releases.

At B's reference separation .00929, the [first 59.1-day result](https://arxiv.org/abs/2511.14593) extrapolates to SD .00465 at 207.2 days. The published .0064 instead gives illustrative two-sided power .306 versus .516. A total SD ≤.00287 is needed for 90% power against that same miss. Statistics-only scaling from the later precision gives about 1,033 live days, **not a calendar forecast**. Analysis changes and systematics can invalidate the scaling. A .010 or .021 displacement in the original lock is a different design question. The arithmetic here is a sensitivity check of B's forecast, without a TM1 likelihood fit.

**Release conditions.** Keep the [three registered gates](../studies/LAW-0404/register.md). Require independent mass and size covariance before treating higher-redshift gas or lensing measurements as independent galaxy calibrators. Gas kinematics reused in a rotation fit are circular. Lensing measures total projected mass and needs a separate baryon decomposition. Stellar maps need external mass-to-light and gas standards. A common speed-equivalent floor ≥.07558 already defeats the specific z=2, y=.1 design. For the neutron question an independent direct charge measurement with reversal and covariance is still required.

This is a selection audit of the 22 rows and the specific omitted recoil target. It does not claim exhaustive enumeration of every tunable coefficient, new two-loop running, or a formal LAW-0405 result.
