# Which readings come from records?

The same local potential determines a transverse force, a mixed cold pole and a field history. It uses the Einstein metric, canonical fields, a matter metric A²g, calibrated mass scales and prepared initial conditions. No order dynamics or event density has been derived here. The final column asks whether a fundamental metric with identical record statistics remains possible.

| Sector | Change or limit | Duration source | Length source | Metric allowed |
|---|---|---|---|---|
| Gravity | Light pole at 52.92 μm in the lighter example, saddle at the original linear point | Torsion cycles recorded, period calibrated | Plate gap and mass conversion supplied | Yes |
| Vacuum and cosmology | Origin vacuum and cold stability now constrain one function | Expansion ratios recorded, H supplied | Horizon from metric | Yes |
| Clocks | Local phase is frame invariant. No absolute tick derived | Cycle count, frequency supplied | Light path calibrated | Yes |
| Distance | Fixed-time rescaling leaves the fringe record unchanged | Gate supplied | Fringe count, wavelength supplied | Yes |
| QFT | Endpoint identity, paired matrices and a mixed-mass rival | Proper-time propagators supplied | Renormalization and source scales supplied | Yes |
| Gauge and charge | Minimum attainable gap depends on the force bound | Detector exposure supplied | Momentum scale and magnet surveyed | Yes |
| Particles and masses | Same masses give different radial derivatives | Decay counts, widths and timing calibrated | Tracks and mass conversion supplied | Yes |
| Quantum measurement | Conditional squeezed and entropy response. No Born-rule change | Arrival records on supplied slices | Fourier windows and wavelengths supplied | Yes |
| Statistical mechanics | Prompt free fermions fall short of six central histories | Collision rates and expansion supplied | Momentum band and volume supplied | Yes |
| Strong and nuclear | Mixed CP allowance and changed proton benchmark. Parent Dashen boundary unchanged at fixed masses | Proton exposure supplied | Lattice and nuclear scales supplied | Yes |
| Dark matter | Singlet crossing and conditional relic survive, no portal prediction | Freeze-out uses background H | Recoil geometry and halo supplied | Yes |

## Two distinct identifiability tests

**Duration.** In local units dτ_M=A dτ_E, ω_E=Aω_M, so every infinitesimal cycle count agrees, even for variable A when integrated along the same world line. An 11-cycle record can use frequency 1 and duration 11 or frequency 1/2 and duration 22. An independently calibrated transition can break the rescaling. That adds a standard. The order of cycles alone cannot.

**Distance.** On the same local spatial slice dℓ_M=A dℓ_E and k_E=A k_M. The fringe phase is unchanged. At the same fixed duration a 13-cycle path of length 1 with 13 cycles per unit length has the same record as length 3 with 13/3 cycles per unit length. The test does not rely on converting a flight time into a distance. It holds fixed only the indicated records. A calibrated second wavelength or measured dispersion can distinguish the alternatives. Global extended rods in a varying field require integration and dynamics.

[Lean](Trace.lean) proves both local identities. [Z3](tests.log) supplies the two independent scale rivals and checks the extra frequency calibration. A frame transformation including apparatus and gravitational couplings preserves dimensionless records. A physical change in A relative to a separately fixed gravitational scale, or a species-dependent coupling, can change frequency ratios, free fall or torsion harmonics. [Changing the split of vacuum terms](frame/README.md) is such a change of action. Background spacetime, a model with fundamental evolution and an emergent spatial scale, and a local order model reproducing the same records are observationally tied on these statistics. Only the first has been implemented here. Neither thermal relaxation nor removal of a coordinate label supplies a clock.
