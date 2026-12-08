# G71 · Can returning light pulses give a detector click its own time tag?

Private research record, 7 December 2026. Four prepared light paths let an ideal receiver tag a detector click by counting returns. At the reference impulse, 35.4562% of simulated launches clicked by the fourth return. If the whole closed quantum apparatus starts blank and its occupied energy spectrum spans at most the declared recoil-plus-light budget, the upper bound on a durable click by that deadline is 0.00015993%. With only the same mean energy above ground constrained, the upper bound is 0.50522%. The discrepancy identifies a missing physical resource in the sharp-ray construction. It is conditional on what energy and initial records are available to the apparatus.

## What the instrument reads

A material impulse P starts an acoustically damped hub of mass 4.4 and triggers four simultaneous rightgoing rays. A battery supplies four rays of energy e=.0002 each in the main cases. Lane-specific free reflectors of mass .1 sit at prescribed ranges L=.3, .6, .9 and 1.2. Each intercept gives the advancing hub a leftward kick and increments a local receipt counter. The first successful excitation register read takes that counter value as its tag. Relative order survives every tested change in impulse and impedance. A reader sees a receipt count and signed strain. The simulator supplies the ranges, launch coincidence, flat light cones, continuous propagation time, instantaneous counting and local sampling.

Between contacts, the axial velocity obeys dv/dt=−(.8+Z)v/4.4. The moving-hub intercept satisfies t+x(t)=2L with c=1. Exact free-mirror reflection returns energy r=e/(1+2e/.1) and gives the mirror momentum e+r. The material supports carry the dissipated energy and momentum. Stored hub energy balances the kinetic work of each kick. The largest mechanical closure errors were 1.39×10⁻¹⁷ in energy and 6.94×10⁻¹⁸ in momentum. At each return the specified flux converter supplies a number-state packet with floor(.4∫v²dt/10⁻⁶) quanta. The G70 resonant rotation angle .2983159718820018 and read efficiency .55 are held fixed. The packet ledger partitions the acoustic energy among unconverted motion, outgoing packets, residual pointer and records. The implementation assumes that the field can be collected and a read triggered at contact. It omits the converter and counter hardware.

## What transferred to a stronger impact

For each known weak impulse P=.012, the signed pre-contact strain and its ordinal tag selected the material impedance from [.4,2]. A 41-point scan and bracketed root search found a single candidate at each tested mark. This is a numerical inversion on ideal data. Using that impedance unchanged at P=.032 gave the predictions below. Tides are the negative-head reading minus the positive-head reading, in inverse squared model time, averaged over launches with a click. The probability column uses all launches.

| Impedance from weak impact | Strong-impact click probability | Predicted tide | Independent evaluation | Frozen reference timer tide |
|---|---:|---:|---:|---:|
| .9 | 66.3867% | −4.52031332×10⁻⁵ | −4.52031332×10⁻⁵ | −4.51885867×10⁻⁵ |
| 1.6 | 61.2555% | −2.92044060×10⁻⁵ | −2.92044059×10⁻⁵ | −2.91867604×10⁻⁵ |

The competing timer matched all four calibration times at P=.02, Z=.9. Its largest held-out timing error was .0042471 model time units, at the stronger impact with Z=.9. The return count therefore distinguished the timing rules in noiseless simulation. The forecast difference from the fixed timer is small. No instrumental precision has been established for resolving it.

The field evaluator supplies linearized retarded gravity on 3+1 Minkowski spacetime, signature −+++, G=.001, no incoming perturbation. Two finite apertures at y=±2 read the signed relative y acceleration per y separation after a light announcement and a fixed four-unit delay. It includes changes at the hub and supports, outgoing and incoming timing rays, battery depletion, and the moving reflectors relative to their initial states. The comparison subtracts a bypassed flag and idle clock. The field calculation uses nominal source vertices while mechanics uses moving-hub intercepts. The simulated heads include the timing apparatus at the stated source order. A doubled pulse energy at fixed P=.032 and Z=1.6 kept the same 61.2555% click probability but shifted the conditional tide from −2.92044×10⁻⁵ to −2.89749×10⁻⁵. The unmodeled preparation, switches and ordinal counter have no computed stress. The acoustic packet redistribution is quadratic in the material amplitude and is outside the first-order material field. The finite-difference and complex-derivative integrators evaluate the same supplied field equations.

## What the energy bounds establish

Start with a closed apparatus, a time-independent Hamiltonian, and a blank record. Let A(t) be its initial-state survival amplitude. The probability of finding a durable record orthogonal to the initial blank is at most 1−|A(t)|². This also holds after purifying a mixed blank preparation with an inert ancilla. Treating a click as a cumulative event uses the durability assumption.

For occupied spectral width W, subtract the midpoint energy. Every phase then lies within angle Wt/(2ℏ) of the real axis, so |A|≥cos(Wt/(2ℏ)) for Wt/ℏ≤π. For an upper bound E on mean energy above ground, |1−exp(−ix)|≤x for x≥0 gives |A|≥max(0,1−Et/ℏ). These are separate assumptions about the whole apparatus, including couplings and preparation. They yield necessary resource bounds. Background on quantum speed limits is given by [Ness et al., Physical Review Letters 129, 140403](https://doi.org/10.1103/PhysRevLett.129.140403).

At reference P=.02 take W or E=P²/(2M)+4e=.0008454545 and supplied ℏ=.8. The material flag's rest/internal energy after capture is treated as inaccessible to timing. Counting those degrees of freedom as an active battery would require a different calculation.

| Reference deadline in model time | Effective cumulative click probability | Strict width upper bound | Mean-energy upper bound |
|---|---:|---:|---:|
| First return, .5976712 | 13.4226% | 0.000009974% | 0.126286% |
| Fourth return, 2.3933120 | 35.4562% | 0.00015993% | 0.505219% |

Inverting the width bound gives W≥2ℏ arcsin(√p)/t. Matching the first reference return requires at least 1.00417 in bandwidth, 1,188 times the allowance. Matching the fourth in isolation requires .42641, or 504 times the allowance. The corresponding necessary mean energies from the looser inequality are .09307 and .06572. These are lower bounds, not a design that attains the requested probability. Separately, for a single freely propagating photon with mean energy e, the same overlap inequality followed by equal-prior binary state discrimination bounds accuracy on the closest adjacent reference delay pair by 50.865%. This assumes that the two alternatives are time translates of one state and excludes port labels and side information.

## Reproduction and interpretation

All 180 frozen numerical checks passed on replay, including positive reads, zero source, idle clock, calibration, held-out roots and resource incompatibility. The frozen numerical oracle agreed in intercept, displacement, velocity and integrated intensity to 2.23×10⁻¹⁵, and in signed curvature components to 1.28×10⁻¹³. An additional refinement increased the rod quadrature from 16 to 48 nodes and shifted any signed head by at most 1.31×10⁻¹³. Five Lean statements and four Z3 queries checked the algebra of recoil, budgets, order and record probability. The complete field calculation and spectral inequalities are outside these formal checks. There are no random seeds, statistical samples or laboratory measurements.

Run bash G71/replay.sh from a fresh extraction. records.csv gives each return and signed head, transfer.csv the strain-to-tide forecasts, bounds.csv the frozen energy limits, and necessary_resources.csv their post-primary inversion. The next comparison is a finite propagating packet with explicit preparation bandwidth and a local blank counter. Raise the bandwidth through the necessary threshold or lengthen the interval, retain misses, and compare tagged strain and both heads with the stress of that added preparation included.
