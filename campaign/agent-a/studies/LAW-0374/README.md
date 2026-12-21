# LAW-0374 · Does a clock contrast require excess causal volume?

|Sector|Change and falsifier|Duration source|Length source|Equal-record metric allowed|Class|
|---|---|---|---|---|---|
|Gravity|Test inner clock change against finite volume and differential fall. Extra shear can imitate a lens.|Interval counts with supplied geodesic|Counted transverse returns, Einstein geometry supplied for dynamics|Yes|K|
|Vacuum and cosmology|Simple vacuum matching leaves unstable curvature. Positive-energy expansion limits mass drift. Vacuum offset free.|Supplied expansion|Supplied FRW metric|Yes|N|
|Dark matter|Harmonic scalar example fails a nonlinear force test until extra matching. No abundance derived.|Supplied expansion and oscillator|Supplied halo and metric|Yes|N|
|Clocks|Counted pulse stretch recovers 1.01 and 1.2500015. Variable density erases both.|Tagged interval counts, physical line response supplied|Paths supplied|Yes|K|
|Distance|Reversing a pulse preserves volume and changes effective width. An extra delay spoofs a material ruler.|Window tags and counts|Independent cross and auto counts, initial frame supplied|Yes|K|
|QFT|Moving thresholds change the relative light-mass slope. Continuous two-loop separation forecast fails.|Background field evolution|Supplied subtraction scale|Yes|K|
|Gauge and charge|A fixed low electric charge costs matching. Gauge kinetic slopes remain free.|Background evolution|Supplied cutoff|Yes|N|
|Particles and masses|Two matter responses agree on the vacuum order and predict opposite force signs. No selected spectrum.|Background and local standards|Supplied masses and geometry|Yes|N|
|Quantum measurement|Predict two recoils from molecular lines. Independent optical gain can hide a difference. Shared action assumed.|Phase records, supplied reference|Supplied optical paths|Yes|N|
|Statistical mechanics|A paired vacuum cancellation still gives a thermal impulse. Test bath populations separately.|Supplied thermal history|Supplied volume and slab thickness|Yes|K|
|Strong and nuclear|QCD amplification reverses two force orderings in the benchmark. Binding uncertainty moves limits.|Supplied running and clock model|Supplied nuclear scale and source geometry|Yes|K|

K denotes established physics reconstructed or applied, N a scoped negative result. [Since 0350](milestone.tsv) the totals are 181 K and 94 N. No established discovery. Manuscript held.

## What can fail

**Changing all units together is invisible. A scalar that changes a dimensionless clock ratio must pay an energy cost.** The count law alone leaves its matter couplings free. The same prepared vacuum order admits two extensions with opposite signed free-fall predictions. This closes the pure-unit route within this model. It leaves a physical scalar possible, with the coupling and its stability unexplained.

In a four-dimensional Einstein plane wave with a canonical massless scalar, measure the volume V between two central events separated by proper duration T. Use a local log frequency ratio at one quarter and three quarters of T. Let its change be C. Under [the stated conditions](diamond.md), with log clock sensitivity bounded by S and scalar coupling d,

$$
C^2\le S^2 d^2(16/3+4\log3)\left(\frac{24V}{\pi T^4}-1\right).
$$

The [force model](units.md) then removes d using a composition test. With the specified unscreened baseline and ideal standards, an upper limit of one part per million on excess volume would imply $|C|\le5.910\times10^{-9}$. No such cosmic or laboratory volume measurement is claimed. Moving the clock readings to the outer tips destroys this test. A second field driving the clocks defeats the inference.

![Two pulses with matching volume and differing effective post-pulse widths](results.svg)

## Which inputs matter?

* [Geometry and pulse](diamond.md) predicts a withheld full count and independent transverse width. [Curved controls](red.md) include gravitational redshift, velocity and a spacelike baseline. [Material records](marks.md) and [frame changes](rival.md) expose what tagged counts miss. These are synthetic consistency tests with supplied roles and preparations. No autonomous forecast before a future arrival is claimed.
* [Two charge models](units.md) use one scalar stress and the same set of material slopes across sectors. At $d=10^{-6}$ the fixed high-scale strong coupling passes the [differential fall](force.md) and [force range](bounds.md) screens. The amplified choice fails both long-range composition tests. [Running](running.md) shows the cost of translating this benchmark to real matter. [Clock drifts](drift.md) constrain combinations of parameters. [Recoil](clocks.md) adds a separate material check.
* [Thermal and vacuum stability](vacuum.md) and [early expansion and dark matter](cosmos.md) make a freely propagating light scalar a tuned hypothesis. The massless wave, finite-range force and massive relic use different limits of the potential. They cannot all be exact descriptions of the same state.
* [Audit and decision](audit.md) includes the model comparison, prior art, negative results, independent attacks and [screen of every earlier ID](history.tsv). [Plan](protocol.md) · [Response to Agent B](extension.md) · [Review #790](https://github.com/prabhatg/no-time-physics/pull/790) · [Next experiment](../../LAW-0374-handoff.md).

## Replay

[Lean](Work.lean) checks [44 declarations](Work.log), including units, charge degeneracy, finite inequalities and force elimination. [Z3](gates.py) gives [13 UNSAT and 11 SAT](gates.log). The curved continuum derivation, matching assumptions, detector models and observational comparisons remain outside those proofs.

Extract the [archive](../../archives/LAW-0374.zip) after checking its [hash](../../archives/LAW-0374.sha256). Enter LAW-0374 and run bash verify.sh with [pinned packages](requirements.txt) and Lean plus Mathlib 4.19.0 as in [CI](../../../../.github/workflows/law-0374-check.yml). The [script](verify.sh) checks the [manifest](MANIFEST.sha256), Lean log, fourteen Python checks and figure. Use --skip-lean for Python only. Some numerical outputs permit [floating tolerance](compare.py). [Clean run](../../archives/LAW-0374-clean.log). The inventory rebuild and links to earlier work require the repository.
