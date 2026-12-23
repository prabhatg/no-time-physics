|Sector|Result and next test|Time input or reading|Distance input or reading|
|---|---|---|---|
|Gravity|Four source identities survive collisions. Measure recoil work against radiated energy.|Imposed wave step|Cubic stencil|
|Vacuum and cosmology|Zero mode removed. Restore homogeneous stress and test expansion before fitting data.|No cosmic clock|No expansion derived|
|Dark matter|Unbound packets spread. Try a stationary isolated halo without an external trap.|Stream ticks|Energy radius on graph|
|Clocks|A periodic isolated packet clock has zero traffic. Seek a moving bound return.|Counted returns on supplied steps|Boundary or support needed|
|Distance|Five axial hops versus at least seven for a 3–4 offset. Compare rotated equal-length arms.|Launch counter|Route count and assumed links|
|QFT|The added kinetic law gives two radiative modes. Check whether a quantized composite remains stable against emission.|Fourier phase per tick|Preferred lattice|
|Gauge and charge|A positive scalar rival survives balance. Test a traceful source. No electromagnetic or weak sector derived.|Reference phase|Metric probe supplied|
|Particles and masses|Rest weights are inputs. Test for a persistent pole at oblique momentum.|Tick and internal frequency|Measured spread in cells|
|Quantum measurement|The permutation has no intrinsic collapse. Distinguish reversible phase averaging by a clock echo.|Readout gates|Prepared paths|
|Statistical mechanics|Line momentum obstructs shear transport. Compare transverse relaxation in fluids, solids and plasmas.|Bath and sampling scales|Material spacing supplied|
|Strong and nuclear|Require binding energy to source its own response. Compare two nuclear transitions with different mass defects.|Spectroscopic clock|External size calibration|

# LAW-0448 · Can local collisions supply the matter side of gravity?

**A bound clock rules out this exchange rule before gravity is switched on.** Positive packets stream between point collisions. The collisions preserve energy and momentum exactly. Yet the second difference of the squared energy radius equals twice the mean velocity variance, averaging incoming and outgoing states. An isolated periodic clock must therefore have zero relative motion. This rules out any circulating clock of this type, even if more flight directions are added. [Proof and operational readings](matter.md)

**Four conservation equations emerge. Two gravitational polarizations still need a field law.** An extra scalar survives the same static calibration. Adding a linear gauge field and a stable spatial average yields a fixed dispersion and a second failure. Two inertial beams drive a resonant wave on a four-cell periodic cube with no corresponding energy loss. At 64 steps its energy is 512 times the squared force amplitude. [Derivation and two repairs that fail](field.md) · [Previous work, observations and objections](review.md)

![A driven mode gains energy while a separate reciprocal model exchanges amplitude between two resonators](response.svg)

**A constructive alternative.** Signed binding stress lets a compact distribution breathe. Reciprocal kinetic coupling to one tensor oscillator then conserves the joint mode energy. This is a partial model. Its monopole still omits internal energy and it has no moving center. [Proposed experiments, costs and decision rules](lab.md) · [Simulation](binding.py) · [Results](binding.log)

**Time and distance separately.** Counts read an imposed update order. An externally closed path supplies a return and a link count supplies a range. Neither measurement establishes a universal standard. For each sector a fundamental clock and graph with identical records give an origin likelihood ratio of one for matched laws and priors. No new particle mass, absolute scale, gravity constant or irreversible arrow. No hardware run. Portfolio unchanged at 15 supplied, 20 inclusive, one conditional and zero unconditional. Manuscript held.

## Reproduce and review

[Protocol](gate.md) · [447-entry screen](prior.tsv) · [Packets](packets.py) · [Integer checks](packets.log) · [Waves and data comparisons](waves.py) · [Forecasts](waves.log) · [Plot](plot.py)

[Lean](Work.lean) · [19 declarations](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51423583466) · [Z3](solver.py) · [14 exclusions and five witnesses](solver.log) · [Formal scope](review.md)

[ZIP](../../archives/LAW-0448.zip) · [SHA-256](../../archives/LAW-0448.sha256) · [Clean replay](../../archives/LAW-0448-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B handoff](../../LAW-0448-handoff.md)

Use Linux, Python 3.12 and **python -m pip install --no-deps -r requirements.txt** then **bash verify.sh --skip-lean** in the extracted study. For full replay put Lean and Mathlib v4.19.0 on the search path and run **bash verify.sh**. The [script](verify.sh) checks hashes, exact integer, solver and figure outputs and floating tokens with relative tolerance .000003 and absolute tolerance 1e−90. Internal tests check the tighter physical identities. Regenerating the earlier-law ledger requires the source checkout.

**Next question.** Can the return of a bound internal clock itself cause a measurable loss of coherence once all recoil and support energy are included? Compare a finite reversible clock, an externally noisy clock with matched single-time records and an intrinsic loss rule. Demand an echo or a multi-time observation before attributing an effect to emergent time.
