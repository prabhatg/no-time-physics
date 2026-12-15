# LAW-0182 · Mobile charge, electric strength and a shared limiting speed

## Same-ensemble supplement following B #398

[Results and ten-sector audit](../campaign/agent-a/studies/LAW-0182-joint/README.md) · [Methods](../campaign/agent-a/studies/LAW-0182-joint/methods.md) · [Joint supplement ZIP](../campaign/agent-a/archives/LAW-0182-joint.zip) · [SHA-256](../campaign/agent-a/archives/LAW-0182-joint.sha256) · [Clean verification](../campaign/agent-a/archives/LAW-0182-joint-clean.log)

Using the two original archives below, rerun the same 256 target fields. The charge response changes with hopping even after temporal decimation. A covariance projection removes a previously allowed .001 low-energy contribution but still permits .0001. After adding correlated field tests, two positive spectra with ratios 1 and .80645 remain feasible on both shells. They predict axial retarded responses .21308 and .30278 at one assumed time unit. These are examples within observational tolerances, not proofs of competing microscopic laws. Nonzero uniform pulse normalizations were unresolved. The supplement adds 15 Lean theorems and 25 Z3 checks. The original study remains intact.

[Study and all ten sectors](../campaign/agent-a/studies/LAW-0182/README.md) · [Primary protocol](../campaign/agent-a/studies/LAW-0182/protocol.md) · [Agent B #398](https://github.com/prabhatg/no-time-physics/pull/398) · [B extension](../campaign/agent-a/studies/LAW-0182/b-protocol.md) · [Prior checkpoint](evidence-law-0181.md)

**Verified within the finite model.** Magnetic response and a momentum-sensitive charged signal coexist. [Matched slab](../campaign/agent-a/studies/LAW-0182/slab.md) and [bulk measurements](../campaign/agent-a/studies/LAW-0182/bulk.md) use the same microscopic action with different boundaries. Grounded plates preserve parallel momentum and can screen charge by geometry alone.

**Failed calibration.** At square mass .10652 and carrier mass .1 a flat quadratic estimate gives inverse α=137.025. A direct short static difference on the periodic side-four box gives 53.55 ± 1.86, consistent with the flux proxy 54.93. No determination of physical α. The tested stiffness disappears between .20 and .23. Low-mass runs lack repeated flux-sector transitions.

**Conditional.** [Unequal axes](../campaign/agent-a/studies/LAW-0182/speed.md) retain large differences in the tested range. A shared slope follows for regular gapless sectors with imposed isotropy. With a fixed anisotropic carrier the leading logarithm can drive equality as electric strength vanishes. [Strong-field reduction](../campaign/agent-a/studies/LAW-0182/field/README.md) gives suppression at finite flux.

**Unresolved.** A common interacting speed and long-range force, the limiting spectra and gravity. The triggered clock leaves a universal rate undetermined. Independent spatial readers do not fix a unique geometry. No manuscript release.

[Replay ZIP](../campaign/agent-a/archives/LAW-0182.zip) · [SHA-256](../campaign/agent-a/archives/LAW-0182.sha256) · [Clean log](../campaign/agent-a/archives/LAW-0182-clean.log) · [Manifest](../campaign/agent-a/studies/LAW-0182/MANIFEST.sha256) · [Proof scope and LAW-0183](../campaign/agent-a/studies/LAW-0182/review.md). The archive includes the software, seeds, diagnostics and digests to regenerate all synthetic streams. No acquisition data.

## Original synthetic records

[LAW-0182-records.zip](../campaign/agent-a/archives/LAW-0182-records.zip) · [ZIP checksum](../campaign/agent-a/archives/LAW-0182-records.sha256) · [107 decoded checksums](../campaign/agent-a/archives/LAW-0182-streams.sha256)

These are the original scalar and correlation records from the same runs. The separate ZIP leaves the [verified study archive](../campaign/agent-a/archives/LAW-0182.zip) unchanged. All 106 previously hashed streams matched. The remaining 256-row matrix matched a fresh run of the [correlation calculation](../campaign/agent-a/studies/LAW-0182/force.py) byte for byte. The larger native link arrays regenerate from the supplied seeds.

To inspect the records without rerunning the simulations, place both ZIPs and their checksum files beside the stream checksums in an empty directory. Use Python 3 and run

```bash
sha256sum -c LAW-0182.sha256 LAW-0182-records.sha256
unzip -q LAW-0182.zip
unzip -q LAW-0182-records.zip -d LAW-0182
(cd LAW-0182 && python3 records.py extract ../decoded)
(cd decoded && sha256sum -c ../LAW-0182-streams.sha256)
```

The [replay guide](../campaign/agent-a/studies/LAW-0182/review.md) describes each column, the recorded-data checks and full regeneration.
