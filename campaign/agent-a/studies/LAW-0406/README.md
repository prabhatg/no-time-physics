|Sector|Movement and failure test|Duration input|Length input|
|---|---|---|---|
|Gravity|Moved. The subgroup map extends to the stated spin backgrounds. A center obstruction would defeat it.|Frame supplied|Background bundle|
|Vacuum and cosmology|Control. Survival conditioning changes physical odds but preserves an equal-law tie.|FLRW clock|BAO calibration|
|Dark matter|Moved design. A .04 shared log-speed floor with .10 dex mass errors misses 90% at z=2 in the example.|Redshift model|Independent mass and radius|
|Clocks|Moved. Rank at most n−2 leaves a nonuniform conserved weight. Test a further independent exchange.|Phase standard|Contact labels|
|Distance|Control. Doubling a trajectory length and halving its gain preserves the reading. Require an independent baseline.|Flight time|Surveyed ruler|
|QFT|Moved. Primitive embeddings have the same central kernel and no extra center intersection. Test the anomaly pullback.|Chiral dynamics supplied|Spin lift supplied|
|Gauge and charge|Moved. The quartet adds no new rank. A compulsory B−L-breaking vertex would remove the freedom.|No duration needed|Internal weights only|
|Particles and masses|Moved. Two-flavor four-singlet control forces neutrality. The exact order-four action forbids a Majorana shortcut.|No rate derived|No mass scale derived|
|Quantum measurement|Control. .20 ppb powers the recoil mean but misses the 1 ppb interaction target. Check shared species bias.|Pulse clock|Independent photon path|
|Statistical mechanics|Moved design. Doubling JUNO exposure with a .003 fixed component gives .457 power at B’s reference miss.|Live time supplied|Reactor baseline|
|Strong and nuclear|Moved. Both neutron-charge signs can approach zero while beta decay conserves charge. Test field reversal.|Neutron flight time|Beam geometry|

# LAW-0406 · Can the existing action force neutron neutrality?

**No.** Remove the continuous hypercharge table while keeping the stated interactions, order-four symmetry and global gauge group. The theory permits neutral hydrogen with a neutron charge of either sign, arbitrarily close to zero. It also permits the ordinary neutral neutron. This is a result about what the assumptions imply. It is not a measurement of a charged neutron.

[Decision before the calculation](../../direction-0405/README.md) · [Scope](freeze.md) · [Proofs](theorems.md) · [Experimental register](register.md) · [Emergence audit](emergence.md) · [Ledger](parameters.md) · [Agent B brief](../../LAW-0406-handoff.md)

[Line operators, exact discrete anomalies and existing charge bounds](revision.md)

## What the pilot left open

The [pilot](https://github.com/prabhatg/no-time-physics/pull/861) had already found that the 240 terms of the LAW-0298 quartet supply seven species rows but no additional independent constraint. Rank stays five on seven field weights. The resulting freedom to mix hypercharge with baryon minus lepton number was known in the charge-quantization literature. Repeating the anomaly calculation alone cannot settle global consistency.

The new check constructs the subgroup map into Spin(10), including the center and the fermion sign. The alternative embeddings admit the same conventional diagonal quotient and discrete transformations, and pull back the same anomaly-free matter representation. The argument applies to the specified backgrounds using an external bordism result. [Global challenge](global.md) · [Exact matrices and center scan](charge.log).

Let the primitive integer Higgs weight be 3d. For nonzero neutron charge the exact bound is

$$
\left|q_n/q_e\right|\ge\frac{1}{d+1}.
$$

It is **sharp**. For every nonnegative integer t the assignment with quark weight 6t+7 and d=6t+5 attains it. Another family approaches zero from below. A hypothetical nonzero magnitude below one part in 10²¹ would require d at least 10²¹. Those large weights are choices of embedding, with no independently justified upper bound in this model. They need not produce enormous measured forces because the generator normalization also changes.

![Sharp lattice bound and the power of a future neutron charge experiment](results.svg)

**What could remove the freedom?** One mandatory interaction neutral under ordinary hypercharge but violating B−L would do it. An explicit four-singlet control passes the discrete symmetry and forces zero. The existing quartet is not that interaction. A shifted photon generator forbids the four-singlet term. Its presence would be an extra premise. The [physical challenge](physical.md) also shows why requiring the electron and W charges to be equal in magnitude would insert the desired answer on the near-standard branch. The electron, neutrino, neutron and W cannot all be treated as independent calibrations.

**Existing laboratory check.** In this branch the neutrino has the opposite charge to the neutron and an atom with N neutrons has charge N times the neutron charge. The published conditional combination of free-neutron and gas data is (−0.4 ± 1.0) × 10⁻²¹ e. It is historical and consistent with zero. [Sources and convention check](revision.md).

## What was verified

* [Lean](Work.lean) proves the general exchange criterion for an arbitrary set of zero-sum integer vectors on any nonempty finite collection of ports. If the real rank is at most n−2, a nonuniform conserved weight exists. It also checks the neutron/electron magnitude ratio, integer bound, sharp family and attained d=1 minimum of 3/4. The charge-vertex matrix uses ordinary kernel rank since its rows need not sum to zero.
* [Z3](gates.log) checks 23 finite or algebraic cases. [SymPy and integer enumeration](charge.py) check the full quartet, polynomial anomalies and 404 primitive embeddings. These do not replace the analytic bundle argument.
* [Design](design.log) gives a 90% target of 1.080 × 10⁻²² e for the registered primary neutron alternative. With electron units held fixed the predicted antineutrino carries the neutron charge in beta decay. A direct field reversal has to control field-odd biases. No qualifying release was found and no new data likelihood was scored.
* [Audit](audit.log) covers all 405 earlier identifiers through the indexed claims and recent sector reports. Physical model odds are distinct from the equal-evidence result for copies sharing an observable law. No emergence-only likelihood advantage was found.

## Challenge record

|Attack|Disposition|
|---|---|
|Agent B's [0405 review](https://github.com/prabhatg/no-time-physics/pull/860) asked for a general proof and a release correction.|General theorem proved. The 207.2-day JUNO likelihood predates the lock. No retrospective score.|
|Does the group map fail for nonliftable gauge bundles or the discrete generator?|Independent mathematical review produced an extension of structure group. Requiring the literal original charge table instead fixes the generator as input.|
|Does changing the embedding silently change other readings?|Independent physical review found correlated W and isotope shifts. Only the stated calibration is matched. No assertion of a fit to every electroweak observable.|
|Could a large-representation prior decide the result?|A prospective zero-reading sensitivity changes substantially with a cap on the integer weights. Do not substitute this prior for the registered one.|

Both independent reviewers had the pilot. The sharp families and design sensitivities are exploratory. No new pre-data credit. A required additional global condition excluding these embeddings, established from the original dynamics, is the strongest theoretical falsifier.

## Reproduction and decision

[Archive](../../archives/LAW-0406.zip) · [Digest](../../archives/LAW-0406.sha256) · [Manifest](MANIFEST.sha256) · [Clean replay](../../archives/LAW-0406-clean.log) · [Workflow](../../../../.github/workflows/law-0406-check.yml)

Verify the zip with `sha256sum -c LAW-0406.sha256`, unpack, enter LAW-0406 and use Python 3.12 with [pinned dependencies](requirements.txt) in an external environment. With Lean and Mathlib 4.19.0 configured, run `bash verify.sh`. The optional `--skip-lean` flag replays the rest. The script checks hashes, axiom lists, four deterministic logs and the SVG. The archived claim index and 55 subsequent rows are inputs, not new experimental data.

**Pause here.** Preserve the [release register](register.md). Portfolio unchanged at 15 supplied, 20 inclusive, one earlier conditional, zero unconditional. No scheduled work or manuscript change.
