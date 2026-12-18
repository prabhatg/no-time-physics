# Two records from the same events

[Generator and controls](records.py) · [All 256 paired draws](records.log) · [Mirror script](mirror.py) · [Corner scan and exact witnesses](mirror.log)

Use two equal Minkowski diamonds of height T with offset d. Sample a Poisson process on their union by taking A and only the part of an independent B outside A. Each full mean is 2048. Membership, an event identifier and a loss mask are the readings. Use the fourth root of retained A count relative to unthinned A, and invert common/A as a function of $x=d/T$. At fixed slice let the ball radius be s. The intersection volume is $\pi(4s+d)(2s-d)^2/12$ from two spherical caps when $2s\ge d$. Integrate twice from $d/2$ to $T/2$ and divide by $\pi T^4/24$ to get $1-2x+2x^3-x^4=(1-x)^3(1+x)$. Lean checks the polynomial identity and strict injectivity on the physical domain. The mean overlap is 135/256 for x=.25. Use c=1. A clock that corrects the loss would have a different prediction.

| Readout | Full | Independent 50% | Keep positive x-coordinate only |
|---|---:|---:|---:|
| Clock ratio | 1 | .841032 | .840434 |
| Shared fraction | .526172 | .527225 | .866227 |
| Inferred d/T | .250724 | .250127 | .067185 |

Independent loss shifts d/T by −.000598 ± .000389 (paired standard error). The systematic loss shifts it by −.183540 ± .000372 despite nearly identical clock bias. Both registered independent-loss tests pass. Logs give the seed and, in each mask, count A, shared count, clock, fraction and inferred ratio, then means and standard errors. This is synthetic. An analogue test could encode simulated event addresses as photon tags in a programmable photonic network, time-tag each detection once and apply both masks to the same identifier. Randomly suppress half the recorded tags, then suppress one spatial half instead. Save empty gates and independent efficiency calibration. The hardware bins, light cone assignment and mask alignment are supplied. This tests the readout algorithm. It cannot demonstrate microscopic event loss in nature. The scaling $(T,d,\rho)\mapsto(\lambda T,\lambda d,\rho/\lambda^4)$ preserves the records.

## Mirror sensitivity

Replay the [303 interacting inequalities and auxiliary self-energy calculation](../LAW-0303/slab.md) with the local Spin(10) squares on all strong orbitals. Use the B cut, $g/2=1,\ldots,30$, 64 weak and 64 mirror cells for the extended numerical scan. At exact wrong corners only the Wilson value t=2,4,6 enters, with multiplicities 3,3,1. Use the same helicity since the sine vanishes. Read the adjacent layer, the cap, its nonzero-frequency inverse second moment and its in-window part in that order in each corner row. Exclude numerical zero modes at $10^{-8}$ from inverse moments. At g/2=30 the .05 interface weights are .749997, .937481, .972177 and cap inverse moments about $1.3212\,10^{-6}$, with no resolved nonzero-frequency part in that window. The atomic self-energy approximation has a zero branch. These are not exact interacting weights. The full many-body inequalities still give more than .286 in the .1 interface window at t=2, g=60. They leave the smaller window and lower couplings unresolved. A correlated calculation on the full 128-cell many-body slab was beyond this test.

For the exact two-line ambiguity of 302, place a divider at .05 and use .01-wide channels around .01 and .1. The cap weight below .05 is zero versus .00001297135. The weak interface gives zero versus .51885387 there. Rational witnesses therefore separate even though the old integrated cap readings agree. This answers the detector question only. A qubit or cold-atom emulator would need resolved addition and removal with a compensating charge reference and hopping calibration. No many-body gap, confinement or stable composite is inferred.

## Carried predictions

The signed finite state fixes no new particle, decay law or relic abundance. The [continuum rival](../LAW-0303/records.md) has a massless branch with zero leading energy-dependent delay for Fermi, CTA or IceCube. The signed order does not supply a source-to-detector timing model. Constant Λ remains a reference, with no new likelihood or fitted value. The comparability rival matches flat data and has no independently fixed curved size. Retain the conditional hot Dirac-neutrino prediction ΔN_eff=.14055 for CMB-S4 and the order-four exclusion of ordinary neutrinoless double beta decay. Keep the [inherited X window](../LAW-0300/signals.md).

| Breaking scale GeV | Coupling | Minimum bath start GeV | Decoupling GeV | Critical Gμ |
|---:|---:|---:|---:|---:|
| 10¹¹ | .1 | 1.05 × 10⁹ | 5.11 × 10⁸ | 2.11 × 10⁻¹⁶ |
| 10¹³ | .1 | 3.16 × 10¹¹ | 2.06 × 10¹¹ | 2.11 × 10⁻¹² |
| 10¹⁴ | .1 | 4.35 × 10¹² | 2.86 × 10¹² | 2.11 × 10⁻¹⁰ |
| 10¹⁴ | .03 | 1.62 × 10¹² | 1.02 × 10¹² | 2.11 × 10⁻¹⁰ |

A network and formation history would be needed for pulsar timing and LISA strain predictions. No new absolute frequency, cross-section, nuclear scale or dark matter prediction follows.
