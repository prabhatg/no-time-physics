# LAW-0195 · Can a moving atom and light share one limiting speed?

**Decision.** In a finite model with two mobile charges, a Coulomb force and a transverse Maxwell field, the measured speed slopes agree within 0.413% in two large boxes. The binding energy in motion still exceeds the localized relativistic prediction by **at least 3.98% and 3.23%**. The 1% test fails. This is a certified comparison under explicit Hamiltonian assumptions. The effects of electromagnetic images and the imposed wire have yet to be separated.

[Review and failures](audit.md) · [Ten sectors](joint.md) · [Previous](../LAW-0194/README.md) · [Next](next.md) · [Replay archive](../../archives/LAW-0195.zip) · [Hash](../../archives/LAW-0195.sha256) · [Clean log](../../archives/LAW-0195-clean.log)

![The periodic scalar control and the two large electromagnetic comparisons](figure.svg)

## Correction to LAW-0194

**Proved finite implications and certified scalar bounds.** [Agent B #425](https://github.com/prabhatg/no-time-physics/pull/425) identified the wrong weak target. LAW-0194 used a unit gap ratio at all sizes. A weak scalar pair that fills a periodic ring sees a second volume factor. At total momentum two the [relativistic contact](volume/README.md) tends to 1/√2. The target tends to one as the pair localizes. We withdraw the earlier interpretation of the fourth-root weight as the covariant weak normalization. The previous five apparent passes all fail. All [96 inherited comparisons](volume/rescore.csv) miss the revised test. Six even and odd winding checks reproduce the predicted sign and magnitude to 0.1%.

**Certified finite spectrum.** [Inverse-square-root legs](legs/README.md) pass 8/8 periodic comparisons at h=1/16, 1/8 at 1/4 and 0/8 at 1/2. In two localized h=1 boxes the gap is about 40% too large. Fewer than 6.8% of the pair probability lies beyond a quarter circumference in the twelve strong readings. These failures concern the X=1,3 scalar exchange truncation. They leave charged antiparticle creation and higher occupation effects open.

## A stronger same-state test

For two dressed charges let T(P) be the independent cluster edge including escaping photons and E(P) the lowest neutral energy. Compare T(2)−E(2) with √(T(0)²+4)−√(E(0)²+4). Also test the finite slopes from the cluster, the neutral energy and the photon separately. Reserve the unit-ratio comparison for κℓ≥10, with κ=√(T(0)²−E(0)²)/2 and ℓ the circumference. This is a size diagnostic. The short-range contact's finite-volume correction is not assumed for the long-range interaction.

* **Certified with unrestricted photon number.** In the [Maxwell model](pole/README.md), two static work readings, the charged edge, photon pole and neutral pair come from one Hamiltonian. All eight smaller boxes have a simple lowest level with positive coincident-source residue at both momenta. At W=8,L=16 the rest gap is [.00507232,.00508589] and the moving gap [.00294956,.00301935]. The force is measured at finite separation. The photon kinetic term is supplied.
* **Certified under the form comparison.** [Growth to 384 and 512](pole/growth.md) gives κℓ above 13 and 17. A common translated dressed source has spectral weight above .0002 below the moving edge by at least .00149. These bounds resolve a 1% excess but leave a 10% excess undecided. They establish spectral weight and energy bounds, without identifying a unique large-box pole.
* **Proved algebra and certified rival.** [Gauging the face action](vertex/README.md) gives a momentum numerator, crossed branch and second variation. The axial transverse diagonal vanishes for collinear motion. A local scalar residue is a different insertion. A four-copy rival preserves the full quadratic response and every axial transfer but changes a tagged planar amplitude by 12.47%. The weak gap alone cannot fix the current.

## The remaining connections

* **Certified under transfer assumptions.** The [compact face disk](force/README.md) has bounded static potential and zero asymptotic string tension for the screened unit probes. Both plaquette calibrations extend through N=256. The force bounds allow a Coulomb tail and exponential screening. The charged lower bound exceeds half the neutral exclusion endpoint, leaving a shallow window.
* **Proved and certified.** On the [eight causal orders](order/README.md) a retarded response with separate symmetric noise removes the six previous acausal signals. The 20-mode Ward test fails in all 24 cases. A conserved circulation carries zero net charge. **Numerical** high-order port tests are retained separately.
* **Certified conditional tests.** The weak scalar energy ruler passes all seven small inverse-root cases. Count clocks and radar separately pass six of eight orders each, with five joint passes. Supplied endpoints, cone, generator or pitch remain necessary. A metric giving the same records remains allowed in every sector.

The three physical realizations still lack a common dynamical state. No evidence here establishes an observed new law, a shared continuum cone or emergent absolute units. The manuscript remains on hold. The next falsifier is excess binding in a model with independently fixed current, volume corrections and a persistent local neutral residue.

## Replay

Run `bash replay.sh` after extraction using Lean 4.19.0, Python 3.12, [packages](requirements.txt) and g++ 14 with C++17 on an IEEE binary64 host. The scripts regenerate proposals where specified and verify the frozen witnesses, checksums, theorem logs, solver decisions, analytic reduction margins, numerical tolerances and negative controls. See [verification scope](audit.md).
