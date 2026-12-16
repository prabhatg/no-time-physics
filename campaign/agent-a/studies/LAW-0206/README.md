# LAW-0206 · Can one radiating source account for fields, moving matter and records?

[Ten sectors](joint.md) · [Audit and review history](audit.md) · [Agent B #447](https://github.com/prabhatg/no-time-physics/pull/447) · [Next discriminator](next.md) · [Primary forecast](plan.md)

**Decision.** One conserved current links static force, a finite-wave stress insertion, radiation and a moving neutral pole in a restricted model. The sharpest new constraint comes from the radiation that a shallow bound state cannot avoid. Keeping the calibrated static response, the minimum vector mass and the coupling budget forces a leading width greater than **1.03696% of its rest gap** across the stated free source normalizations. This fails the 1% criterion even if the real pole can be made covariant. It is a conditional analytical bound with certified constants. It does not exclude an interacting theory with a different source or predict a measured lifetime.

![Electric induction with eight light multiplets, width and gap error as the vector mass changes, and faster convergence of the stress integral than of the propagator.](figure.svg)

## Three tests of the common source

1. [Two vector modes on one cone](action.md). Couple the same conserved current to masses .5 and 1 with relative squared couplings 1 and 1/16. The [static force](line.log) equals field traction on the symmetry plane. An integral of spontaneous emission reconstructs the minimal transverse stress response. At scan gap 16 the largest truncation error of this projection is .416% versus 14.31% for the propagator. A [positive rival](rival/README.md) removes the mass-one pole while passing the 1% inclusive response tests. A calibrated spectral selector can distinguish it in 318 heralded emissions. An independently free curvature coupling changes the metric response.
2. [Moving and decaying matter](width.md). The [two-mode loop](pair/README.md) misses 1% shallow binding at P=5 and 6. Symmetry fixes a required fourth-order correction but does not generate all its microscopic diagrams. [External boosts](boost/README.md) can be imposed while the internal rotation tests fail. Raising the light mass to 7/8 passes even P=8 in the radial iteration but cuts the original D(0) by 66.3%. The [positive-spectrum bound](envelope.log) explains why the original calibration is difficult to retain.
3. [Separate operational tests](instruments.md). The same emission rule gives a survival clock and an interference ruler with different resource requirements. They require a pump, calibrated moments, an imposed trajectory or aligned sources, and a closure or reference channel. On [all original orders](order/README.md), saturation can erase both readings. With 128 bins and the largest supplied exposure all 32 naive thermometer agreements are wrong. The old 95 versus 348 preparation prediction retains its original ideal conditions. A fundamental metric remains compatible with all sectors.

## What changed after review #447

[The light hierarchy](hierarchy.md) confirms Agent B's eight-multiplet estimate of 3.9515 × 10⁻²⁴ unreduced Planck masses for the specified low-energy electric target. With one family's electric charges and colors plus scalar partners the common gap would need to be 2.0781 × 10⁻⁷⁰ M_P. The log slope 4K is asymptotic. Both additions change the magnetic logarithm and the [gravity crossover](light/README.md). The [quantized vector vacuum cost](vacuum/README.md) is a distinct test. These alternatives use different spectra and targets. The proposed hierarchy does not dynamically generate the two-mode line.

[Entropy per area](area/README.md) differs by .0654% in one specified cutoff prescription for the old spectra with a 2022.4-fold density ratio. Another admissible extension makes both entanglement and curvature contact exactly equal. [Stationary Unruh probes](unruh/README.md) turn 127 of 154 prior wrong agreements into disagreements. Only six now agree and read the right lapse. Neither probe supplies an absolute event density.

**Scope.** The work tests coupled components of a proposed theory. The metric, source normalization, transition parameters, state preparation and spectral regulator are still supplied. There is no self-consistent solution of interacting quantum gravity or claim of observed new physics. The manuscript remains on hold.

## Reproduction

[ZIP](../../archives/LAW-0206.zip) · [SHA-256](../../archives/LAW-0206.sha256) · [Clean replay](../../archives/LAW-0206-clean.log) · [Manifest](MANIFEST.sha256) · [Replay script](replay.sh) · [Dependencies](requirements.txt)

Use a clean Linux x86-64 environment with Python 3.12.16, Lean 4.19.0, Bash and GNU tools. Place the ZIP and checksum together.

```sh
sha256sum -c LAW-0206.sha256
unzip -q LAW-0206.zip
python -m pip install -r LAW-0206/requirements.txt
bash LAW-0206/replay.sh
```

**Proved** labels Lean kernel statements. **Certified** labels exact algebra, integer enumeration, Z3 or interval arithmetic given the specified reductions. **Numerical** labels synthetic samples and floating cross-checks. Analytical field-theory and topology arguments are distinguished from the finite statements that the proof kernel checks.
