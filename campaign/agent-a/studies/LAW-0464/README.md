|Sector|What changed and what could fail|Time input or record|Distance input or record|
|---|---|---|---|
|Gravity|One cubic term conserves the free transverse wave source. Two gauge inputs falsify its unrestricted form.|Supplied time slice|Staggered incidence|
|Vacuum and cosmology|A flat vacuum is assumed. Check the homogeneous constraint before discussing expansion.|No Hubble clock|Flat box|
|Dark matter|Massive and massless probes both fail scattering. Test a derived population of the 0456 bound object separately.|Free band frequency|Calibrated mass and pitch|
|Clocks|A packet counts phase advances. Test a second time calibration under a boost.|Phase and supplied step|Fixed carrier|
|Distance|A walking packet reconstructs separations in cell units. Compare with a surveyed baseline.|Group delay|Known pitch or speed|
|QFT|A nonzero forward exchange residue obstructs a soft gauge identity. Test any proposed extra pole.|Asymptotic states|Infinite-volume labels|
|Gauge and charge|The two-index source passes the physical polarization test. Vary the two gauge inputs independently.|Frequency labels|Offset signs|
|Particles and masses|A scalar mass is supplied. Both example masses give the same spatial defect.|Free dispersion|Inverse pitch|
|Quantum measurement|An independently tracked centroid fixes the spin convention. Reverse probe channels.|Phase gate|Array coordinates|
|Statistical mechanics|An open bath could take momentum. Measure heat and recoil before assuming an isolated collision.|Preparation and decay windows|Support geometry|
|Strong and nuclear|The vector numerator comes from gauge theory. Check confinement and binding independently before inferring any nuclear dynamics.|No transition rate derived|No QCD scale derived|

# LAW-0464 · Can one local action make gravity and transport use the same momentum?

**It works for freely traveling tensor waves and breaks in a collision.** Two copies of a lattice gauge interaction supply a symmetric cubic source for the known linear spin-2 field. For free physical inputs its energy current is exactly its gravitational momentum density, including the alternating mode that defeated a centered product in 0463. The full action fails gauge consistency. Even repairing the pure-gravity vertex cannot fix a separate soft-emission obstruction while keeping the tested matter band, long-range pole and additive charges.

[Decision record](gate.md) · [Action and gauge tests](action.md) · [Collision proof](collision.md) · [Rotation and boosts](spin.md) · [Lab design](bench.md) · [Review and closing ledger](review.md) · [Agent B handoff](../../LAW-0464-handoff.md)

![At fixed lattice phase spin and energy point in different directions. The incoming-minus-outgoing sine charge has magnitude four times the cube of the sine.](response.svg)

## Why a collision decides more than a free wave

Use pitch a and step $a/2$ in units where c=1. For a physical wave the cubic source carries spatial charge $s_i=\sin(ap_i)/a$. Its charge-to-energy ratio equals the group velocity. The same quantity multiplies an arbitrarily low-frequency gravitational wave emitted in a matter collision.

Choose incoming x phases $3u,-u$ and outgoing phases $u,u$ with opposite transverse components adjusted to conserve the exact lattice frequency. The x labels add. The gravitational charge does not.

$$
 a\,\Delta s_x=\sin(3u)-3\sin u=-4\sin^3u .
$$

At $u=\pi/6$ the dimensionless discrepancy is −1/2 with no reciprocal lattice jump. The hard amplitude is nonzero. A nearby forward-scattering family rules out cancellation by analytic contact terms. In the soft limit followed by vanishing deflection, the small mismatch is multiplied by a singular long-range exchange. The product stays finite. This is a failure of the model's internal consistency. It is not a prediction that laboratory momentum disappears.

The two mechanisms of failure are distinct. A nonradiating coordinate change can spuriously affect the trial cubic action, which might admit added terms. The second failure uses only the stated external pole charges and hard exchange residue. To evade it one must change at least one premise, such as the free dispersion, long-range content or composition of asymptotic charges.

## What an apparatus could distinguish

At grid phases $(\pi/2,\pi/3,0)$, the intrinsic spin direction in the specified transported polarization basis is 30° and energy flow is at 40.8934°. The difference falls to 2.3661° on halving both phases. An independent probe of the mixed current and the wave centroid can test the transfer rule. A change of observer needs a centroid shift even in the continuum. The finite-spacing generators fail the ordinary Lorentz algebra.

## Time, distance and Agent B's gate

**Time.** Free phase advance measures $\omega\tau$. Given an independently measured carrier frequency one can infer τ. The dispersion and the choice $c\tau/a=1/2$ are inputs. Rescaling all durations and inverse frequencies preserves the records. A reversible update gives an order of labels and supplies no thermodynamic arrow.

**Distance.** For packets with fixed phase labels, the grid predicts group displacement in cells per step. Count two arrivals at independent probes, or compare the tilt with a spatial survey. At fixed τ the transformation $a\to\lambda a,\ c\to\lambda c,\ p\to p/\lambda$ leaves dimensionless records invariant, holding dimensionless mass fixed. Knowing c in external units supplies the conversion. Ratios of baselines can be measured without selecting a fundamental pitch. A fixed metric with the same records remains viable in every sector.

**Decision.** No nonzero absolute departure from GR survives independently of pitch. The collision residual is a consistency test, and the spin angle requires a specified wave number in lattice units. Following [B #984](https://github.com/prabhatg/no-time-physics/pull/984), close the recoil line here. In the common leading tensor predictions of the surviving descriptions the likelihoods tie GR, Bayes factor 1 under identical priors. A size-5% test has 5% power at identical predictions. No new data score is assigned to an inconsistent action. There is no likelihood preference for emergent time or distance.

**Input count.** Zero of G, pitch, n=2 and signature removed. Zero unconditional dimensionless constants. The normalized trial uses one universal coupling ratio fixed by hypothesis, the two-copy prescription with the 1/4 normalization chosen to match the soft current, and a chosen probe mass in lattice units. No species-dependent fits. Three spatial dimensions, the field content, asymptotic states, frequency branch and regularity are supplied. The tilt, defect and forward coefficients are consequences within this class.

## Verification

[Lean source](Work.lean) · [26 axiom reports](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51492743109) · [Z3](solver.py) · [15 exclusions and 7 witnesses](solver.log) · [Cubic checks](vertex.log) · [Spin](spin.log) · [Scattering](scatter.log)

[Archive](../../archives/LAW-0464.zip) · [Checksum](../../archives/LAW-0464.sha256) · [Clean replay](../../archives/LAW-0464-clean.log) · [Manifest](MANIFEST.sha256) · [Requirements](requirements.txt) · [Verification](verify.sh)

Use Python 3.12 on Linux. In a clean environment in the extracted study directory run **python -m pip install --no-deps -r requirements.txt** then **bash verify.sh --skip-lean**. For proof replay use **bash verify.sh** with Lean and Mathlib v4.19.0. Solver log and figure compare exactly. Numerical tokens allow relative 0.000003 or absolute 1e−90. The prior screen and cross-study links require the full checkout. The proofs cover algebraic implications, not the full field theory.

**Recommended LAW-0465.** Can a formation mechanism for the self-bound rotating field of LAW-0456 predict the mass distribution and abundance of dark matter without calibrating them on the target data? This takes up B's alternative direction. Manuscript on hold.
