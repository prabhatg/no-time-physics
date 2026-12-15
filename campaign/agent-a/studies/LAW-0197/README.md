# LAW-0197 · Can charged-pair creation repair moving binding?

**It repairs the continuum contact benchmark at matched rest mass. It falls far short in the tested electromagnetic projection.** A stable unrestricted theory remains open. Simply extending the linear boson current to arbitrary charged occupation has no ground state. A common gauged face action changes the scattering vertex as well. Both facts limit what can be inferred from a switch between forward and backward terms.

[All ten sectors](joint.md) · [Challenges](audit.md) · [Next](next.md) · [Previous](../LAW-0196/README.md) · [Agent B review](https://github.com/prabhatg/no-time-physics/pull/429)

![The projected gap as the electric strength changes](figure.svg)

## What was tested

Ask whether one current predicts static work, transverse recoil, pair creation and a moving neutral clock. Compare the binding deficit B=T−E below independently dressed charges to its common-speed prediction. At momentum P the denominator is √(T₀²+P²)−√(E₀²+P²). A score of one is the target. Work and pitch fix the electromagnetic comparison. No moving energy is used to fit either sheet.

| Cubic sites per side | Fixed charges, unrestricted photons S ≥ | Including static and order-e² line corrections S ≥ | Projected face forward S | Projected face with crossing S |
|---:|---:|---:|---:|---:|
|384|1.10805|1.09650|1.138841|1.138834|
|512|1.10480|1.09626|1.135546|1.135539|
|768|1.10071|1.09512|1.132283|1.132277|

**Certified** under the stated operator reductions. The first two columns are lower limits. The final two are separate projected scores rounded within .000002. Only compare the backward switch **within** that projection.

- **Proved algebra, certified controls.** The [continuum contact bubble](bubble/README.md) depends only on invariant mass with both orderings under the stated substitution. Exact equality fails on a finite ring. At fixed bare coupling even a real rest pole can be lost.
- **Certified.** The [two-photon comparison](recoil/README.md) excludes 10% at all three original cube sizes and 1% at both matched massive regulators. The [lattice recoil integral](images/README.md) resolves the bare charged-line term. Higher-order and neutral finite-volume remainders remain open.
- **Certified.** The [face action](vertex/README.md) changes the original 0→2 scattering current by 8.14%. The [pair projection](pair/README.md) tests both choices, three momenta and a 3.25-fold or larger span in κ. Neither a single linear nor inverse-κ law fits even the two localized strengths within .01. The collective shift fitted at two worsens the zone-edge reading.
- **Certified.** With all photon occupations the [scalar](scalar/README.md) strong score exceeds 1.469. The moving deficit exceeds the rest deficit by over 1%, excluding every positive common speed and common additive mass recalibration in that test. [A finite charged extension](scalar/crossing/README.md) improves the weak case and worsens the strong one on eight sites. Its large-box behavior remains open.
- **Certified.** On the [eight causal orders](order/README.md) antiparticle-only repair fails 24/24 at inherited gain. Using both frequency halves leaves the composite noise defect. [Fixed counts and radar](joint.md) pass 6/8 separately and 5/8 jointly. None of twenty projected drives passes jointly. A fundamental metric remains possible.
- **Certified conditional exclusion.** In the [compact disk](compact/README.md) a sparse positive string dressing loses all bounded-energy overlap as the wall recedes first. An isolated electric upper edge is still missing.

No universal microscopic state or experimental discovery follows. The next falsifier is whether the **same stable nonlinear action** fixes both the normal and crossed currents while keeping the measured work and predicting the moving gap. The manuscript remains on hold.

## Reproduction

Use Lean 4.19.0, g++ 14 and [Python dependencies](requirements.txt). Run `bash replay.sh` here. Allow several minutes, several GB of memory and temporary disk space for the independent matrix checks. The replay archive is standalone. Historical links point to the repository. Formal labels cover the stated mathematical reductions or finite checks. Floating point proposals do not determine acceptance.
