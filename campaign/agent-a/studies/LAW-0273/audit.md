# Provenance, challenges and replay

The parent [#584](https://github.com/prabhatg/no-time-physics/pull/584) at 955536d23b759ecc78d761fd72986baabf543e9e passed its archive hash, evidence comparison and bash verify.sh including Lean. Checked B before beginning. [#583](https://github.com/prabhatg/no-time-physics/pull/583) was latest at entry. [B #585](https://github.com/prabhatg/no-time-physics/pull/585) arrived during work and confirmed the parent calculations. It prompted the explicit gauge-current test, hidden-sector and gravitino comparisons, torsion and density checks, and neutralino control. B had not reviewed this new checkpoint at publication.

[Design](plan.md) · [B extension](extension.md) · [Manifest](MANIFEST.sha256) · [Replay archive](../../archives/LAW-0273.zip) · [SHA-256](../../archives/LAW-0273.sha256) · [Clean log](../../archives/LAW-0273-clean.log)

The parent values were known. The held-out large-box forecast was recorded locally before generation. Each reviewer shared parent assumptions and inputs. They independently tested restricted aspects, with no blind review of the finished theory. Protocols and post-score extensions are distinguished in the folders. The mass-product bound, tuned escape spectra, sensitivity scores and hidden contacts are exploratory. No new observational data were taken.

| Reviewer challenge | Disposition |
|---|---|
| Physical gauge audit | [Common and split thresholds](gauge/README.md). Exact meeting possible with extreme splitting. Added the [variable-mass bound](bridge.md) after the audit. Full split two-loop calculation open. |
| Mathematical geometry audit | [Extra mode](geometry/README.md). A consistent classical trajectory is unstable to omitted perturbations. Supersymmetry breaking changes the rate. |
| Instrument and current audit | [Second source](sources/README.md). Two neutral projections distinguish selected rivals, while fixed Φ leaves a radial twist invisible. |
| Independent wave audit | [Aperture and phase](waves/README.md). Higher bands restore near-resonances, but populations cannot determine flux. |
| Independent relic audit | [Neutralino populations](relic/README.md). A tuned gap does not identify a relic. The bath and late stability are conditional. |
| Author tests | [Force](force.md), [bath](bath.md), [contact terms](local.md) and held-out field. An unknown matter offset, entropy release and threshold matching can change the claims. |

## What was proved

Lean 4.19 with Mathlib checks 16 [local and projection statements](Local.lean) and six [gauge statements](sources/Gauge.lean). See [local axioms](Local.log) and [gauge axioms](sources/Gauge.log). No placeholder axioms are used. The proofs cover algebra and inequalities under the stated premises. Quantum field theory, diagram factors, renormalization equations, thermal mechanisms and instrument calibration are not derived by Lean.

Z3 gives 40 UNSAT and 13 SAT across [local](exact.log), [bridge](bridge.log), [gauge](gauge/bounds.log), [geometry](geometry/proofs.log), [waves](waves/algebra.log), [sources](sources/tests.log) and [relic](relic/yields.log). Arb encloses arithmetic and specified reduced models including two-loop common-threshold flow, periodic growth, a thermal comparison and force interpolation. Truncation, input uncertainty, continuum dynamics, the late abundance and the physical interpretation of the currents remain separate issues. Numerical tests include the classical fields, coupled yields, split spectra and general wave transfer.

## Replay

Use x86-64-v3 Linux, GNU tools, Bash, C++17 g++, Python 3.12 and [requirements](requirements.txt). Put Lean 4.19.0 on PATH and set MATHLIB_ROOT to the built Mathlib 4.19.0 checkout including its Lake packages. From the archives directory verify sha256sum -c LAW-0273.sha256, extract and enter LAW-0273.

    bash verify.sh
    bash replay.sh

The first command checks the protocols, manifest, formal statements, analytic and interval records, numerical calculations and stored trajectories. Pass --skip-lean for the non-Lean path only. The second additionally regenerates the new held-out field and compares its bytes. The inherited field, Lee knots and two spectra are frozen inputs. The publication replay uses the extracted archive plus two separately compiled and run copies of the new field calculation, comparing all solver sources, initial generator files and new data. Byte equality depends on the numerical environment.
