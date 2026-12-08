# T06 publication and replay record

The 8 December 2026 continuation audited the previously published T05 and G90 experiments, completed T06 and closed the historical import. The immutable checkpoint is [3e014b7](https://github.com/prabhatg/no-time-physics/commit/3e014b79f1321bf93330f4a2b90778c23c13f7b5). Its Git tree is `1235a1b132665461137cd8c0f0596d6265db171f`.

| Check | Result | Scope |
|---|---|---|
| T05 archive | All 1,152 conditional readings regenerated and the manifest passed | The two unit-gap contrasts for A then B were 90.61% and 59.19%. |
| G90 archive | All seven frozen outcome groups passed. Lean 4.19.0 checked both theorems, and Z3 4.13.3 returned two unsatisfiable results. | Lean covers diagonal event ordering and echo cutoff. Z3 covers the rival moving-shuttle count on route B. |
| T06 archive | All 49 checks passed; a new extraction reproduced all four numeric tables. | The largest discrepancy from conventional external-time propagation in the unnormalized density entries was below 1.28×10⁻¹⁴. |
| Historical import | All 466 logical records passed the byte-length and SHA-256 checks. | The baseline lacked 49. Of the recovered editions, 47 match the previously listed digest. Two rebuilt public handoffs have newly documented digests. |
| Public handoffs | G20 retains 23 original nested ZIP files byte for byte and passes 33 internal hashes. G24 retains 27 original nested ZIP files byte for byte and passes 45 internal hashes. | The only member omitted from either original was the private manuscript. The public editions include an edition note and regenerated checksum list. |
| Navigation | All 365 relative targets in the live evidence index existed in the checkpoint checkout. | The project guide and the T06 report also passed the local-target check. |

## Archive digests

- [T05_local_clock_preparation.zip](../project/T05_local_clock_preparation.zip) · SHA-256 `ea2e7ac7c177a3763bf7c70f5530a3f0bf0984b23a79189811169baadfa47224`
- [G90_reunion_join.zip](../project/G90_reunion_join.zip) · SHA-256 `66c0da405cf5be096224b96a90fa31cf489596afc54eb20604b1a972be3b456b`
- [T06_finite_carrier_reunion.zip](../project/T06_finite_carrier_reunion.zip) · SHA-256 `16234b518b5d6f3379854f2136cb78f76fb5815e721b1471575ffea21de21518`

## Independent checkout

A fresh shallow clone from the public GitHub URL returned the commit and tree above. In that clone the historical verifier passed all 466 records. Separate temporary extractions of T05, G90 and T06 agreed file for file with their experiment directories. All three archived replays succeeded, including the formal option for G90. The clone had a clean working tree after replay. T06's tests are numerical. The proof statements in the table pertain to G90 alone.
