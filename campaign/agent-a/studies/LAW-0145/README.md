# LAW-0145 · Can neutral singlets leave only three light families?

**The Wilson line preserves three net families. The classical singlet directions constructed here leave extra charged matter.** On the smooth diagonal Tian–Yau example we find D- and F-flat directions lifting two lepton-sector pairs. Four vectorlike pairs per sector remain, twelve in total. We find no full lifting solution within that family.

**Open conflict.** Our deformation calculation counts 16 invariant bundle directions. A [published analysis, §1.1](https://arxiv.org/pdf/hep-ph/9406364) reports 20 singlets. The stronger claim that our family exhausts the nearby fixed-geometry bundle vacua is provisional. [Review and literature comparison](review.md)

[Project status](../../../../STATUS.md) · [Frozen design](protocol.md) · [Next independent check](next.md)

## What was tested

Start with the tangent embedding in the large-volume heterotic model, keep the geometry and boundary source classes fixed, and add the order-three flat connection breaking $E_6$ to trinification. Only true gauge singlets condense. A vectorlike pair means a bifundamental and its conjugate. Counts below are copies of representations in the supersymmetric massless spectrum. They do not determine experimental mass scales.

| Sector | Before, copies + conjugates | Rank needed | Rank attained | After, copies + conjugates |
|---|---:|---:|---:|---:|
| Lepton L | 9 + 6 | 6 | 2 | 7 + 4 |
| Quark Q | 7 + 4 | 4 | 0 | 7 + 4 |
| Antiquark $Q^c$ | 7 + 4 | 4 | 0 | 7 + 4 |

1. **Charged spectrum.** A character count and an independent normal-sequence count reproduce the classic projected multiplicities. The relevant mass problem has fourteen pairs. [Projection](spectrum.md) · [Counts](projection.log)
2. **Cubic obstruction.** The singlet coupling is a cohomology map. We derive a coarse rank ceiling (4,2,2) before using the disputed dimension count. A sharper primitive-ring calculation gives (2,0,0). Turning on arbitrary gauge-allowed Yukawas by hand can give (6,4,4), which shows why the geometric derivation matters. [Derivation](deformations.md) · [Exact matrix checks](primitive.log)
3. **Finite directions.** Twelve polynomial directions preserve all pairs. Two independently variable two-component singlet vectors give the two nonzero rows of the candidate lepton mass matrix. We construct simultaneous finite extensions and count their surviving cohomology. [Flatness and exact counts](flatness.md) · [Mixed couplings](flat.log)

## A distinguisher for the leftover matter

In an unbroken four-dimensional supersymmetric interval with only these charged states, the one-loop gauge coefficients for the maximal constructed lift are **(24,24,24)**. With only three families they are **(0,0,0)**. Relative running alone cannot distinguish them. Absolute running could, provided the scale window and other charged thresholds were independently established. [Equations](spectrum.md) · [All rank assignments](ranks.csv)

![Mass ranks, surviving pairs and absolute gauge coefficients](spectrum.png)

## Which results survive changes of vacuum?

| Fixed information | Consequences and limits |
|---|---|
| Geometry and integral boundary classes | The bulk intersection and mixed curvature coefficients, integrated anomaly balance and cohomological source vectors persist. The anomaly fixes the sum. Individual sources require additional class data. The leading topological gauge threshold direction persists at fixed brane data and conventions. |
| Smooth deformations of this bundle with the same Wilson projection | The net equivariant index persists. Rank, individual masses and the amount of extra matter require the bundle and superpotential. Bundles sharing only the second Chern class can even change the net index. |
| Gauge representations and specified light content | Non-Abelian anomaly cancellation and one-loop slopes follow. The anomaly alone does not determine the light content, thresholds or running. |

This narrows the unification problem to **vacuum selection and a physical mass mechanism**. No known selection principle is established here. The older shifted Yukawa norm belongs to the conjugate-sector moduli metric. [Correction and stability wall](../LAW-0144/errata.md)

## Physics scope

Gravity enters through dynamical compactification, the holomorphic geometry and anomaly constraints. The warped metric and quantum corrections to the bundle equations are not solved. The chiral gauge and matter sectors advance together, with no derivation of the Standard Model breaking, weak scale, confinement or nuclear spectrum. Bulk Chern data and leading gauge sources are shared with the previous calculation. No new predictions for mechanical recoil, optics, materials, plasmas, heat, cosmology or an observer are established. Lorentzian evolution, a fixed polarization, compactification scales and $c=\hbar=1$ remain inputs. Renormalization scale is not an emergent clock. The manuscript stays on hold.

## Replay

From the extracted study run **bash verify.sh** with the [pinned environment](environment.txt). A clean run checks the manifest, regenerates all outputs and verifies them again. It includes isolated Agent B replay, two exact matrix bases, [31 Lean statements](Wilson.lean) across [two files](Running.lean), and [49 Z3 cases](solver.log) with 36 exclusions and 13 witnesses. [Wilson axioms](Wilson.log) · [Running axioms](Running.log) · [Standalone queries](queries.smt2). Lean and Z3 cover reduced algebra, character constraints, ranks and running identities. They do not certify the geometric identification, historical singlet count, existence of a physical vacuum or observations.

[Manifest](MANIFEST.sha256) · [Replay ZIP](../../archives/LAW-0145-replay.zip) · [Checksum](../../archives/LAW-0145-replay.sha256) · [Clean run](../../archives/LAW-0145-clean.log) · No T/G allocation.
