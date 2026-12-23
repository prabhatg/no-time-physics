|Sector|Result and discriminating test|Time input or record|Distance input or record|
|---|---|---|---|
|Gravity|Bright energy sources scalar attraction. Compare the dark partner and test deflection of light.|Supplied generator and phase|Static graph kernel|
|Vacuum and cosmology|A free finite network loses mean bond energy. Track homogeneous momentum or introduce a measured compensator.|Average over evolution parameter|Boundary and volume supplied|
|Dark matter|The lower branch has inertia and no leading scalar weight. Test lensing before any dark matter assignment.|Prepared orbital motion|No halo geometry derived|
|Clocks|An observable beat needs both ports. Moving beats fail dilation. Compare opposite velocities.|Counted phase with external gate|Common path preparation|
|Distance|Two-site emission gives 5/6 at one link. Rotate equal-length arms to test anisotropy.|Relative rates or mode strengths|Inferred graph offset, supplied topology|
|QFT|An upper state can decay with recoil. Test soft dressing and a stable pole.|Field vacuum and frequency|Cubic momentum shell|
|Gauge and charge|Recoil and cyclotron masses can cancel. Close the comparison with an independent energy measurement.|Optical frequency|Calibrated wavelengths and traps|
|Particles and masses|One matched bright gap. Test other masses with the same hopping and cell size.|Port return period|Band curvature and link scale|
|Quantum measurement|A swap changes wave, motion and interaction energy. Reverse the transfer and check the whole budget.|Phase-controlled inversion|Mode pickup and supports|
|Statistical mechanics|Vacuum echo need not restore contrast. Change temperature and measure loss in solids, fluids or plasma analogues.|Sampled dwell|Mode density and enclosure|
|Strong and nuclear|Omitting binding inertia fails neutron capture and free fall. Test the energy of a second isotope pair.|Gamma spectroscopy|Known material composition|

# LAW-0450 · Can a single quantum bond produce a mass, a clock, a ruler and gravity?

**It can connect the four readings, but the proposed law fails as a universal theory.** Two internal ports exchange an excitation. The strength of that exchange responds to a field coordinate, while the conjugate momentum of the same field changes the exchange phase. The upper state has a rest gap, the pair gives a clock beat, and held sources attract. A change of the bond can emit a wave and make the excitation recoil. [Hamiltonian, boundary obstruction and mass test](model.md)

**A sharp prediction.** Match the bright rest energy to its inertia using the same hopping inside and between cells. At leading order a free bright excitation at rest releases **73.205% to the wave and 26.795% to recoil**. In a two-emitter experiment with the emitters held still the supports instead take the momentum. The nearest-neighbor emission contrast is then **5/6**. Neither prediction has been measured here. [Rates, coherence and independent range test](waves.md) · [Proposed experiments](lab.md)

![Energy conservation selects the recoil partition, and the fixed-source emission contrast probes graph separation](response.svg)

**Why it fails.** In a closed finite network without pinning, the mean bond energy cannot stay positive forever. The two levels have equal inertia and different gravitational weight. Their moving clock lacks time dilation. A scalar potential has no tensor gravity sector. Including atomic binding in the rest energy while leaving it out of inertia conflicts with direct mass-defect and fall data. Using the same inertial standard for recoil and mass gives no explanation of the Cs/Rb discrepancy. [Measurements and statistical conclusions](data.md) · [Earlier laws and literature](review.md)

**Emergence.** Relative phase gives a readout of duration. Emission and static response give readings of separation. An evolution law and graph with calibrated scales are still inputs. For every row a fundamental background implementing the same record laws matches the predictions. Origin likelihood ratios are one separately for time and distance under matched priors. No absolute particle mass, gravitational constant or universal geometry derived. Portfolio stays at 15 supplied, 20 inclusive, one conditional and zero unconditional. No hardware run. Manuscript held.

## Reproduce and challenge

[Pre-score protocol](gate.md) · [449-entry screen](prior.tsv) · [Wave and recoil code](bond.py) · [Numerical checks](bond.log) · [Atom and fall tests](recoil.py) · [Comparisons](recoil.log) · [Plot](plot.py)

[Lean](Work.lean) · [16 declarations](Work.log) · [Kernel run](https://github.com/prabhatg/no-time-physics/actions/runs/51432164071) · [Z3](solver.py) · [15 exclusions and 4 witnesses](solver.log) · [Formal scope](review.md)

[ZIP](../../archives/LAW-0450.zip) · [SHA-256](../../archives/LAW-0450.sha256) · [Clean replay](../../archives/LAW-0450-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B handoff](../../LAW-0450-handoff.md)

On Linux with Python 3.12 run **python -m pip install --no-deps -r requirements.txt** in the extracted study, then **bash verify.sh --skip-lean**. For the full check run **bash verify.sh** with Lean and Mathlib v4.19.0 on the search path. The [script](verify.sh) checks hashes and compares proof, solver and figure outputs exactly. Floating tokens allow relative tolerance .000003 or absolute tolerance 1e−90. Internal assertions include the tighter analytic checks. Cross-study links and regeneration of the ledger require a source checkout.

**Next test.** Can a *constraint* on the bond field replace a freely accelerating uniform coordinate while giving every moving energy eigenstate the correct inertial curvature? Demand a stable localized ground mass and a reversible internal transition, a conserved stress for both and one recoil prediction. Check the zero mode before adding an external reservoir.
