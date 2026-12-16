# LAW-0234 · Does curvature blow up when the kinetic sign changes?

[Design](plan.md) · [Dynamics](dynamics.md) · [Empty-sector limit](envelope.md) · [Eleven sectors](joint.md) · [Audit and replay](audit.md) · [Next experiment](next.md)

**The local signals remain finite through both long-wavelength crossings tested.** A visible density perturbation decreases slightly between the selected endpoints. A directional difference in how light focuses grows from zero and passes smoothly through the kinetic sign change. An Einstein perfect fluid predicts zero for that difference at linear order. The price of the prediction is a specified preparation across the two sectors and a calibrated local curvature measurement. We have no evidence that nature realizes this theory.

![Directional Ricci and electric Weyl response for both radiation splits](figure.svg)

## What evolved

The two outer metrics of the [common action](../LAW-0230/gravity.md) carry separate timelike radiation fields. Their stress changes both the homogeneous expansion and the constrained gravitational response. We solved the full eight-dimensional canonical transfer forward and backward and derived another first-order system directly from the energy, momentum, link, shear and charge equations. The two approaches reproduce the same observables across the apparent pole. Its regularity is local in time. The later negative-gradient regime remains a separate failure.

The preparation below has vanishing strains, scalar velocity potentials and electric Weyl differences, with only the L comoving density contrast initially perturbed. Numbers are transfer coefficients per unit infinitesimal contrast. Ricci and Weyl differences use m² where m is the lighter massive graviton mass. The hub scale increases by √2 over each run. A factor of four in radiation loading places the crossing midway in log scale. Values are numerical.

| Conserved e_L/e_R | k/m at midpoint | Final L density contrast ratio | Directional Ricci at crossing → end | Electric Weyl at end | Mean d ln Ricci / d ln B in second half |
|---|---:|---:|---:|---:|---:|
| .00867774 | .0852090 | .991068 | .018541 → .035982 | −.016102 | 3.826 |
| 5/27 | .0321572 | .974041 | .102941 → .185209 | −.083439 | 3.389 |

A rate of 3.826 here means finite logarithmic growth measured against hub expansion over the stated interval. It is not an asymptotic instability exponent. Pressure divided by background pressure follows the same contrast as density. Over arbitrary inputs the chosen weighted state norm can grow by factors 5.25 and 5.11. This leaves transient amplification and hidden initial data important. See [scores](score.log), [traces](traces.csv) and [step and precision checks](audit.md).

**A selective wavelength.** For this preparation the initial change in directional Ricci focusing on L has exactly one positive wave number where the influence of initial R density cancels. The L response stays nonzero in all three tested backgrounds. In a lower-density history this occurs at k/m≈2.14248. A unit hidden seed alone gives a later L response of −.19193. A two-time measurement could expose a hidden initial condition even if the initial slope misses it. [Derivation and restrictions](dynamics.md) · [Scale test](curvature.log)

## What the challenges changed

* **Whose curvature?** [Agent B #502](https://github.com/prabhatg/no-time-physics/pull/502) correctly identified the lighter-loaded sector as the one seeing the large positive transient in the comparisons. The other sector's radiation drives it through the links. In the limit of vanishing L load the connected positive-sign envelope approaches C_L=R_L/(3H_L²)≈1.9917723. The first gradient zero approaches H_hub/m≈.499909. The principal helicity kinetic matrix remains positive there. [Arb certificate and Higuchi comparison](envelope.md)
* **Who can prepare it?** [The wavelength audit](auditflow/README.md) confines the first kinetic sign failure to wavelengths above 17 Hubble radii on the tested branches before gradient loss. A central L preparation and collection spans only .523% of half a wavelength at the reference crossing. A pre-existing cosmological perturbation is a different experiment. The higher-k control has large amplification but lacks a demonstrated cutoff and requires [high precision](taylor.log).
* **Can matter share a rule?** [Two-current tests](matter/README.md) select independent X² phases on both leaves within a symmetric analytic class if every timelike counterflow must be healthy. This stronger domain excludes the prior unstable matter rival. The principle does not determine particle count, gauge group or a quantum completion.
* **Can ordinary gravity imitate it?** [Einstein inverse analysis](rival/README.md) excludes positive-enthalpy stable barotropic mixtures at the reference peak. An evolving scalar can reproduce the background, and free anisotropic stress can even imitate the directional response. The [thermal test](stats/README.md) requires 60 synthetic attempts at a .03 shared calibration floor for 3σ and 90% power against the enlarged positive-pressure class. A .10 floor defeats that test.
* **Can one observer read it?** [Radiation phase and a flux ruler](records/README.md) provide separate dimensionless readings. [Equal volume ratios](records/volume.md) permit opposite curvature signs even within the same action. Absolute calibration and cross-sector transfer remain unsolved.
* **Is the model viable?** [Epoch and local-force checks](epochs/README.md) find that at the reference peak m≈9.48 H_L. An early nucleosynthesis choice conflicts strongly with a simple dispersive-wave interpretation. For later choices the unscreened short-distance model predicts γ≈.50325 and fails the solar benchmark. Nonlinear screening and physical detector calibration are unresolved.

The [next target](next.md) is a regular screened source solution joined to this same cosmological branch. The manuscript remains held.
