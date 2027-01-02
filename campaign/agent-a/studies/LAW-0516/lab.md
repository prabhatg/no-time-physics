# Laboratory test card · prospective

**Purpose.** Test a specified nonlinear exchange against loss, misplaced gain and an ordinary resonant donor. This is a proposed experiment. No physical run or hardware readiness is claimed. All probabilities below are design predictions. An apparatus that intentionally programs a transfer demonstrates controlled channel physics. It cannot establish a cosmic donor.

## 1. Frozen splitter comparison

Prepare a single photon in a known mode and register the preparation independently of any output. Couple one excited two-state donor to that mode for a calibrated pulse θ=asin√.06=.2474671 rad. In the other configuration apply identical vacuum-dark pulses separately in both output arms of a balanced splitter. Apply an idle delay in the unused position. Use freshly reset donors, log excitation before and after each pulse, and record the drive energy. Calibrate the splitter, losses, delays and no-pulse baseline with detectors interchanged. Verify that changing the coupling location does not change transfer probabilities on known number inputs. Use independent validation preparations, not positive outcomes selected by monitoring the donor.

* Use 5,000 accepted launches per configuration in randomized interleaved order. Define eligibility by herald and detector readiness before launch. Log all excluded preparations, both-zero, single and double clicks, invalid records and resets. Lost events after launch remain in the denominator. Missing outcomes that could reverse the decision suspend the test. Do not condition on a successful birth.
* Collect for 10 ns centered on release with ≥10 μs trial spacing and longer than measured recovery. Include all mode conversion and time-window losses in the efficiency. The interaction may take longer than the release window. For microwave cavities, controlled release, low-noise microwave counting or conversion to suitable optical counters would be a separate engineering problem. If a 10 ns, 40% in-gate readout cannot be demonstrated, redesign and refreeze. No assumed detector specification certifies this.
* Separately bound per-photon efficiency ≥.40 in each arm, splitting ratio in [.49,.51], one-photon transfer ≥.059 and correct singleton preparation ≥.999. Verify independent routing and detection on two-photon test pulses, including saturation. A marginal efficiency alone is insufficient. Interleave blocked, off-time, empty-input, pump-off, deliberately delayed and dark runs, and test drift by run order. Independently bound the conditional false two-click probability at .0012 including multiphoton input, cross talk, dead time effects and afterpulses. With zero false outcomes, 4,413 independent control trials give a one-sided 99.5% upper bound ≤.0012 for that one configuration. Multiple calibration claims require their own simultaneous error budget. The power below conditions on those bounds holding.

**Decision rule.** Let K be the pre-split coincidences. For the passive null use Binomial(5000,p), p≤.0012. The smallest k with upper tail ≤.005 is 14 (tail .003607, versus .008787 for 13). Require K≥14 and post-split K′<14 and all controls passed. Independent trials or valid conditional bounds are essential. Treat systematic correlations as a failed calibration.

For m photons entering the balanced splitter, independent dark probability d and efficiency η, the pre-split two-click probability is

    Cₘ=1−2(1−d)(1−η/2)^m+(1−d)²(1−η)^m.

Average C₁ and C₂ with weights .94 and .06. After splitting, the seeded arm contains one or two photons and the other needs a false click. At d=.0001 and η=.4, expect **24.20 versus .207 coincidences**. Ideal photon number means agree. Threshold-detector singles need not agree because two arrivals in one arm can register as one. Nominal joint design power is .99045. Even taking p_pre ≥ .999 × .059 × 2 × .49 × .51 × .4² and p_post ≤ .0012, a union bound gives .98329. This comparison locates the added pair relative to the splitter. A device that randomly substitutes two identical photons with probability .06 gives the same number outcomes. The single-seed comparison cannot identify the Hamiltonian.

## 2. Stronger control from the independent physical challenge

The ordinary resonance rival in [donor.md](donor.md) passes both primary single-seed configurations. Probe the donor **before splitting** using randomly interleaved vacuum, one-photon and three-photon number states, with no input-dependent change to the donor. Measure the joint event of donor de-excitation and the number rising from three to four. Use number-selective readout and retain all preparations. Calibrate against intentional two-, three- and four-photon tests. A direct cavity number measurement here does not need the 10 ns release hardware.

![One-pulse predictions](test.svg)

The principal-branch nonlinear pulse predicts sin²(√3 θ)=.1727409. The ordinary model with the same pulse-area distribution for every input has p₃≤4p₀. Independently certify a **true** vacuum transition probability p₀≤.001, correcting for incomplete readout. Allow ≤.001 additional false joint probability from all preparation and readout errors. Then the ordinary null gives measured probability ≤.005. With ≥80% net efficiency for the true joint event (including preparation), 200 independent three-photon trials and a threshold of five positive records give null upper tail .003545 and power >.99999 at the nominal nonlinear prediction. These are exploratory design choices after review. Freeze separately before a real experiment. If number-dependent pulse errors, extra donor levels or pulse-area dependence on preparation cannot be excluded, the ordinary bound does not apply. A positive result alone does not distinguish other engineered nonlinearities.

## 3. Optional check for many weak pulses

One .06-probability pulse is **not** a geometric process. For the separate many-pulse geometric channel with exactly one input, q=1+k, per-photon routing probabilities a,b, threshold singles A=qa/(1+ka), B=qb/(1+kb), union S=q(a+b)/[1+k(a+b)] and both C=A+B−S,

    C/(AB)=2r−Sr²,       r=1−1/q.
    r=[C/(AB)]/[1+√(1−SC/(AB))].

This recovers gain without a separately known efficiency for that specific law when both signals are positive and dark events and vacuum preparations are corrected. Divide each measured no-click probability by the corresponding independent blank no-click probability first. Independently known preparation probability is required. At a=b=.2, q=1.06, C=.00490983 and the inverse returns 1.06. A classical single fluctuating intensity with monotone independent detector responses has nonnegative click covariance, whereas here C<AB. Real multiphoton contamination, multiple modes, anticorrelated classical inputs or detector conditioning require extra controls.

[Decision record](gate.md) · [Binomial and click calculations](lab.py) · [Results](lab.log) · [Independent exact arithmetic](packet_review.py)
